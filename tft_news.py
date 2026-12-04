import requests
from bs4 import BeautifulSoup
import os

# Ayarlar
TARGET_URL = "https://teamfighttactics.leagueoflegends.com/tr-tr/news/"
LAST_NEWS_FILE = "last_news.txt"
MAX_SAVED_NEWS = 2

# Discord Ayarları
DISCORD_WEBHOOK = (os.getenv("DISCORD_WEBHOOK") or "").strip()
DISCORD_ROLE_ID = (os.getenv("DISCORD_ROLE_ID") or "1483254703818276976").strip()

# Micup Ayarları
MICUP_WEBHOOK = (os.getenv("MICUP_WEBHOOK") or "").strip()
MICUP_ROLE_ID = (os.getenv("MICUP_ROLE_ID") or "").strip()

def get_news_list():
    headers = {"User-Agent": "Mozilla/5.0"}
    news_items = []
    try:
        response = requests.get(TARGET_URL, headers=headers, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Sayfadaki haber kartlarını bul (Son 5 tanesi)
        cards = soup.find_all('a', href=True, limit=5)
        seen_links = set()
        
        for card in cards:
            title_element = card.find('h2') or card.select_one('[class*="title"]')
            if title_element:
                title = title_element.get_text().strip()
            else:
                title = card.get_text(separator='|').split('|')[0].strip()

            link = card['href']
            if not link.startswith('http'):
                link = "https://teamfighttactics.leagueoflegends.com" + link
            
            if ("/news/" in link or "/game-updates/" in link) and link not in seen_links:
                seen_links.add(link)
                news_items.append({"title": title, "link": link})
        
        return news_items
    except Exception as e:
        print(f"Hata: {e}")
        return []

def format_message(news, role_id):
    role_mention = f" <@&{role_id}>" if role_id else ""
    return f"📢 **TFT Sayfasında Yeni Bir Güncelleme Var!**{role_mention}\n\n**{news['title']}**\n{news['link']}"

def send_webhook(platform_name, webhook_url, role_id, news):
    # Sade dizayn: Sadece content ve username var, Embed yok (Discord ve Micup uyumlu)
    payload = {
        "username": "TFT Haber Botu",
        "content": format_message(news, role_id)
    }
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (compatible; TFT-News-Bot/1.0)"
    }

    try:
        response = requests.post(webhook_url, json=payload, headers=headers, timeout=15)
        response.raise_for_status()
        print(f"[{platform_name}] Gönderildi: {news['title']}")
        return True
    except Exception as e:
        print(f"[{platform_name}] Gönderim hatası ({news['title']}): {e}")
        return False

def load_saved_links():
    if not os.path.exists(LAST_NEWS_FILE):
        return []
    with open(LAST_NEWS_FILE, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def save_last_news(all_news, previous_links):
    updated_links = [item['link'] for item in all_news[:MAX_SAVED_NEWS]]
    for old_link in previous_links:
        if len(updated_links) >= MAX_SAVED_NEWS:
            break
        if old_link not in updated_links:
            updated_links.append(old_link)

    with open(LAST_NEWS_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(updated_links[:MAX_SAVED_NEWS]) + "\n")

def main():
    all_news = get_news_list()
    if not all_news:
        return

    saved_links = load_saved_links()

    new_items_to_post = []
    for item in all_news:
        if item['link'] in saved_links:
            break
        new_items_to_post.append(item)

    if new_items_to_post:
        targets = []
        if DISCORD_WEBHOOK:
            targets.append(("Discord", DISCORD_WEBHOOK, DISCORD_ROLE_ID))
        if MICUP_WEBHOOK:
            targets.append(("Micup", MICUP_WEBHOOK, MICUP_ROLE_ID))

        if not targets:
            print("Uyarı: DISCORD_WEBHOOK veya MICUP_WEBHOOK tanımlanmamış. Bildirim gönderilemedi.")
            return

        any_sent = False
        # En eskiden yeniye doğru gönder (Ters sıralama)
        for news in reversed(new_items_to_post):
            for platform_name, webhook_url, role_id in targets:
                if send_webhook(platform_name, webhook_url, role_id, news):
                    any_sent = True

        # En az bir platforma başarıyla gönderildiyse son 2 haberin linkini dosyaya kaydet
        if any_sent:
            save_last_news(all_news, saved_links)
    else:
        # Dosyada henüz 1 link varsa ve güncel haberle eşleşiyorsa 2. linki de tamamla
        if saved_links and len(saved_links) < MAX_SAVED_NEWS and len(all_news) > 1 and all_news[0]['link'] == saved_links[0]:
            save_last_news(all_news, saved_links)
        print("Yeni haber yok.")

if __name__ == "__main__":
    main()
