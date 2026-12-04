import json
import os
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

# Genel Ayarlar
MAX_SAVED_NEWS = 2
MAX_NEWS_TO_CHECK = 5


def get_env(*names, default=""):
    for name in names:
        val = (os.getenv(name) or "").strip()
        if val:
            return val
    return default


# Takip Edilecek Oyunlar (Discord & Micup)
GAMES = [
    {
        "key": "tft",
        "name": "TFT",
        "bot_username": "TFT Haber Botu",
        "url": "https://teamfighttactics.leagueoflegends.com/tr-tr/news/",
        "state_file": "last_news.txt",
        "discord_webhook": get_env("TFT_DISCORD_WEBHOOK", "DISCORD_WEBHOOK"),
        "discord_role_id": get_env("TFT_DISCORD_ROLE_ID", "DISCORD_ROLE_ID", default="1483254703818276976"),
        "micup_webhook": get_env("TFT_MICUP_WEBHOOK", "MICUP_WEBHOOK"),
        "micup_role_id": get_env("TFT_MICUP_ROLE_ID", "MICUP_ROLE_ID"),
    },
    {
        "key": "lol",
        "name": "LoL",
        "bot_username": "LoL Haber Botu",
        "url": "https://www.leagueoflegends.com/tr-tr/news/",
        "state_file": "last_news_lol.txt",
        "discord_webhook": get_env("LOL_DISCORD_WEBHOOK"),
        "discord_role_id": get_env("LOL_DISCORD_ROLE_ID"),
        "micup_webhook": get_env("LOL_MICUP_WEBHOOK"),
        "micup_role_id": get_env("LOL_MICUP_ROLE_ID"),
    },
    {
        "key": "valorant",
        "name": "VALORANT",
        "bot_username": "VALORANT Haber Botu",
        "url": "https://playvalorant.com/tr-tr/news/",
        "state_file": "last_news_valorant.txt",
        "discord_webhook": get_env("VALORANT_DISCORD_WEBHOOK"),
        "discord_role_id": get_env("VALORANT_DISCORD_ROLE_ID"),
        "micup_webhook": get_env("VALORANT_MICUP_WEBHOOK"),
        "micup_role_id": get_env("VALORANT_MICUP_ROLE_ID"),
    },
    {
        "key": "wildrift",
        "name": "Wild Rift",
        "bot_username": "Wild Rift Haber Botu",
        "url": "https://wildrift.leagueoflegends.com/tr-tr/news/",
        "state_file": "last_news_wildrift.txt",
        "discord_webhook": get_env("WILDRIFT_DISCORD_WEBHOOK"),
        "discord_role_id": get_env("WILDRIFT_DISCORD_ROLE_ID"),
        "micup_webhook": get_env("WILDRIFT_MICUP_WEBHOOK"),
        "micup_role_id": get_env("WILDRIFT_MICUP_ROLE_ID"),
    },
]


def _extract_from_next_data(soup, target_url):
    script = soup.find("script", id="__NEXT_DATA__")
    if not script or not script.string:
        return []

    try:
        data = json.loads(script.string)
    except json.JSONDecodeError:
        return []

    blades = data.get("props", {}).get("pageProps", {}).get("page", {}).get("blades", [])
    news_items = []
    seen_links = set()

    for blade in blades:
        items = blade.get("items") or []
        if not items:
            continue

        for item in items:
            raw_url = ((item.get("action") or {}).get("payload") or {}).get("url") or ""
            raw_url = raw_url.strip()
            if not raw_url:
                continue

            link = urljoin(target_url, raw_url).rstrip("/")
            if link in seen_links:
                continue

            title = (item.get("title") or "").strip() or "Yeni Güncelleme"
            seen_links.add(link)
            news_items.append({"title": title, "link": link})

            if len(news_items) >= MAX_NEWS_TO_CHECK:
                return news_items

    return news_items


def _extract_from_html_cards(soup, target_url):
    news_items = []
    seen_links = set()

    cards = soup.select('a[data-testid*="article"][href], a[data-testid*="card"][href]')
    for card in cards:
        raw_href = card["href"].strip()
        if not raw_href:
            continue

        link = urljoin(target_url, raw_href).rstrip("/")
        if link in seen_links:
            continue

        title = (card.get("aria-label") or "").strip()
        if not title:
            title_element = (
                card.find(["h2", "h3"])
                or card.select_one('[data-testid*="card-title"], [class*="title"]')
            )
            if title_element:
                title = title_element.get_text(" ", strip=True)
            else:
                title = card.get_text(separator="|").split("|")[0].strip()

        if not title:
            title = "Yeni Güncelleme"

        seen_links.add(link)
        news_items.append({"title": title, "link": link})

        if len(news_items) >= MAX_NEWS_TO_CHECK:
            break

    return news_items


def get_news_list(target_url):
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(target_url, headers=headers, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # Önce Next.js JSON verisinden çek (YouTube, LoLEsports, ValorantEsports dahil tüm kartları eksiksiz verir)
        news_items = _extract_from_next_data(soup, target_url)
        if news_items:
            return news_items

        # Yedek yöntem: HTML kart bileşenlerinden çek
        return _extract_from_html_cards(soup, target_url)
    except Exception as e:
        print(f"Hata ({target_url}): {e}")
        return []


def format_message(game_name, news, role_id):
    role_mention = f" <@&{role_id}>" if role_id else ""
    return f"📢 **{game_name} Sayfasında Yeni Bir Güncelleme Var!**{role_mention}\n\n**{news['title']}**\n{news['link']}"


def send_webhook(platform_name, game, webhook_url, role_id, news):
    # Sade dizayn: Sadece content ve username var, Embed yok (Discord ve Micup uyumlu)
    payload = {
        "username": game["bot_username"],
        "content": format_message(game["name"], news, role_id),
    }
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (compatible; Riot-News-Bot/1.0)",
    }

    try:
        response = requests.post(webhook_url, json=payload, headers=headers, timeout=15)
        response.raise_for_status()
        print(f"[{game['name']} -> {platform_name}] Gönderildi: {news['title']}")
        return True
    except Exception as e:
        print(f"[{game['name']} -> {platform_name}] Gönderim hatası ({news['title']}): {e}")
        return False


def load_saved_links(state_file):
    if not os.path.exists(state_file):
        return []
    with open(state_file, "r", encoding="utf-8") as f:
        return [line.strip().rstrip("/") for line in f if line.strip()]


def save_last_news(state_file, all_news, previous_links):
    updated_links = [item["link"] for item in all_news[:MAX_SAVED_NEWS]]
    for old_link in previous_links:
        if len(updated_links) >= MAX_SAVED_NEWS:
            break
        if old_link not in updated_links:
            updated_links.append(old_link)

    with open(state_file, "w", encoding="utf-8") as f:
        f.write("\n".join(updated_links[:MAX_SAVED_NEWS]) + "\n")


def process_game(game):
    targets = []
    if game["discord_webhook"]:
        targets.append(("Discord", game["discord_webhook"], game["discord_role_id"]))
    if game["micup_webhook"]:
        targets.append(("Micup", game["micup_webhook"], game["micup_role_id"]))

    if not targets:
        print(f"[{game['name']}] Webhook tanımlanmamış, atlanıyor.")
        return

    all_news = get_news_list(game["url"])
    if not all_news:
        print(f"[{game['name']}] Haber listesi alınamadı.")
        return

    saved_links = load_saved_links(game["state_file"])

    # İlk kez çalışan bir oyun için tüm eski haberleri spam'lemek yerine sadece en son 1 haberi gönder
    if not saved_links:
        new_items_to_post = [all_news[0]]
    else:
        new_items_to_post = []
        for item in all_news:
            if item["link"] in saved_links:
                break
            new_items_to_post.append(item)

    if new_items_to_post:
        any_sent = False
        # En eskiden yeniye doğru gönder (Ters sıralama)
        for news in reversed(new_items_to_post):
            for platform_name, webhook_url, role_id in targets:
                if send_webhook(platform_name, game, webhook_url, role_id, news):
                    any_sent = True

        # En az bir platforma başarıyla gönderildiyse son 2 haberin linkini dosyaya kaydet
        if any_sent:
            save_last_news(game["state_file"], all_news, saved_links)
    else:
        # Dosyada henüz 1 link varsa ve güncel haberle eşleşiyorsa 2. linki de tamamla
        if (
            saved_links
            and len(saved_links) < MAX_SAVED_NEWS
            and len(all_news) > 1
            and all_news[0]["link"] == saved_links[0]
        ):
            save_last_news(game["state_file"], all_news, saved_links)
        print(f"[{game['name']}] Yeni haber yok.")


def main():
    for game in GAMES:
        process_game(game)


if __name__ == "__main__":
    main()
