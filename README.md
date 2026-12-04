# 📢 Riot Games News Bot (TFT • LoL • VALORANT • Wild Rift)

<div align="center">

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-Automation-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Discord](https://img.shields.io/badge/Discord-Webhook-5865F2?style=for-the-badge&logo=discord&logoColor=white)
![Micup](https://img.shields.io/badge/Micup-Webhook-7C3AED?style=for-the-badge)
![BeautifulSoup](https://img.shields.io/badge/Scraping-BeautifulSoup4-388E3C?style=for-the-badge)

**[English](#-english)** | **[Türkçe](#-türkçe)**

</div>

---

<a name="-english"></a>
## 🇬🇧 English

A serverless automation bot that automatically tracks the latest official **Teamfight Tactics (TFT)**, **League of Legends (LoL)**, and **VALORANT** news, patch notes, and game updates, posting instant notifications with role mentions to your **Discord** and/or **Micup** channels via Webhook.

### ✨ Features

- 🎮 **Multi-Game Support:** Tracks **TFT**, **League of Legends**, and **VALORANT** news portals from a single repository.
- ⚡ **24/7 Serverless Execution:** Runs on **GitHub Actions** hourly without requiring any VPS or dedicated server.
- 📢 **Multi-Platform Webhook Support:** Sends updates to **Discord** and/or **Micup** (`micup.gg`) with separate channels & role pings per game.
- 🛡️ **2-Article Duplicate Prevention:** Tracks the last 2 posted articles per game (`last_news.txt`, `last_news_lol.txt`, `last_news_valorant.txt`) to prevent duplicate spam even if the newest article is removed or reordered.
- 🔄 **Sequential Delivery:** Multiple new articles are posted chronologically (oldest to newest). On a game's very first run, only the latest 1 article is posted to avoid spamming older posts.

### 🛠️ Architecture & Workflow

```mermaid
graph TD
    A["GitHub Actions Cron / Dispatch"] -->|Triggers| B["tft_news.py"]
    B -->|Scrape TR News| C["TFT • LoL • VALORANT Sites"]
    C -->|Latest Articles| B
    B -->|Compare Links| D{"Matches last 2 saved links?"}
    D -->|New News Available| E["Send Discord & Micup Webhooks"]
    E --> F["Update last_news*.txt & Commit/Push"]
    D -->|No New Updates| G["Skip Game"]
```

### ⚙️ Setup & Configuration

#### 1. Clone or Fork the Repository
```bash
git clone https://github.com/sefepolat/TFT-News-Bot.git
cd TFT-News-Bot
```

#### 2. Configure GitHub Secrets (`Settings > Secrets and variables > Actions`)
Only games with at least one webhook configured will run — unconfigured games are safely skipped.

| Game | Discord Webhook Secret | Discord Role ID *(Optional)* | Micup Webhook Secret | Micup Role ID *(Optional)* |
| :--- | :--- | :--- | :--- | :--- |
| **TFT** | `TFT_DISCORD_WEBHOOK` *(or `DISCORD_WEBHOOK`)* | `TFT_DISCORD_ROLE_ID` *(or `DISCORD_ROLE_ID`)* | `TFT_MICUP_WEBHOOK` *(or `MICUP_WEBHOOK`)* | `TFT_MICUP_ROLE_ID` *(or `MICUP_ROLE_ID`)* |
| **LoL** | `LOL_DISCORD_WEBHOOK` | `LOL_DISCORD_ROLE_ID` | `LOL_MICUP_WEBHOOK` | `LOL_MICUP_ROLE_ID` |
| **VALORANT** | `VALORANT_DISCORD_WEBHOOK` | `VALORANT_DISCORD_ROLE_ID` | `VALORANT_MICUP_WEBHOOK` | `VALORANT_MICUP_ROLE_ID` |
| **Wild Rift** | `WILDRIFT_DISCORD_WEBHOOK` | `WILDRIFT_DISCORD_ROLE_ID` | `WILDRIFT_MICUP_WEBHOOK` | `WILDRIFT_MICUP_ROLE_ID` |

- **Discord Webhook:** `Channel Settings > Integrations > Webhooks > New Webhook`
- **Micup Webhook:** `Edit Channel > Integrations > Webhooks > New Webhook`

#### 3. Enable GitHub Actions Write Permissions
To allow GitHub Actions to commit `last_news*.txt` back to the repository:
1. Navigate to `Settings > Actions > General`.
2. Under **Workflow permissions**, select **"Read and write permissions"** and click Save.

### 💻 Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Windows (PowerShell)
$env:DISCORD_WEBHOOK="YOUR_TFT_DISCORD_WEBHOOK"
$env:LOL_DISCORD_WEBHOOK="YOUR_LOL_DISCORD_WEBHOOK"
$env:VALORANT_DISCORD_WEBHOOK="YOUR_VALORANT_DISCORD_WEBHOOK"
python tft_news.py
```

---

<a name="-türkçe"></a>
## 🇹🇷 Türkçe

Resmi **Teamfight Tactics (TFT)**, **League of Legends (LoL)** ve **VALORANT** web sitelerindeki en son haberleri, güncellemeleri ve yama notlarını tek repodan otomatik olarak takip eden; yeni içerik yayınlandığında **Discord** ve/veya **Micup** kanallarınıza webhook aracılığıyla anında bildirim gönderen sunucusuz (serverless) otomasyon botudur.

### ✨ Özellikler

- 🎮 **3 Oyun Tek Repoda:** **TFT**, **LoL** ve **VALORANT** resmi TR haber sayfalarını tek bir iş akışından tarar.
- ⚡ **7/24 Sunucusuz Çalışma:** Herhangi bir VPS veya sunucuya ihtiyaç duymadan **GitHub Actions** üzerinde saatlik olarak çalışır.
- 📢 **Çoklu Platform Desteği (Discord & Micup):** Her oyun için ayrı (veya aynı) **Discord** ve **Micup** (`micup.gg`) kanallarına, oyuna özel rol etiketleriyle bildirim gönderir.
- 🛡️ **Son 2 Haber Koruması:** Her oyun için son 2 haber linkini ayrı dosyada (`last_news.txt`, `last_news_lol.txt`, `last_news_valorant.txt`) saklar; en üstteki haber silinse veya sırası değişse bile eski haberlerin tekrar atılmasını engeller.
- 🔄 **Sıralı İletim & İlk Çalışma Koruması:** Birden fazla yeni haber varsa eskiden yeniye sıralı paylaşır. Yeni aktif edilen bir oyunun ilk çalışmasında eski haberleri spam'lemek yerine sadece en son 1 haberi paylaşır.

### 🛠️ Çalışma Mantığı

```mermaid
graph TD
    A["GitHub Actions Cron / Dispatch"] -->|Tetiklenir| B["tft_news.py"]
    B -->|HTTP GET & Parse| C["TFT • LoL • VALORANT Siteleri"]
    C -->|Son Haberler| B
    B -->|Karşılaştırma| D{"Son 2 Kayıtla Eşleşiyor mu?"}
    D -->|Yeni Haber Var| E["Discord & Micup Webhook Gönder"]
    E --> F["last_news*.txt Güncelle & Commit / Push"]
    D -->|Yeni Haber Yok| G["Sonraki Oyuna Geç"]
```

### ⚙️ Kurulum ve Yapılandırma

#### 1. Repoyu Klonlayın veya Fork'layın
```bash
git clone https://github.com/sefepolat/TFT-News-Bot.git
cd TFT-News-Bot
```

#### 2. GitHub Secrets Ayarları (`Settings > Secrets and variables > Actions`)
Sadece webhook tanımladığınız oyunlar çalışır; webhook eklemediğiniz oyunlar güvenle atlanır.

| Oyun | Discord Webhook Secret | Discord Rol ID *(Opsiyonel)* | Micup Webhook Secret | Micup Rol ID *(Opsiyonel)* |
| :--- | :--- | :--- | :--- | :--- |
| **TFT** | `TFT_DISCORD_WEBHOOK` *(veya `DISCORD_WEBHOOK`)* | `TFT_DISCORD_ROLE_ID` *(veya `DISCORD_ROLE_ID`)* | `TFT_MICUP_WEBHOOK` *(veya `MICUP_WEBHOOK`)* | `TFT_MICUP_ROLE_ID` *(veya `MICUP_ROLE_ID`)* |
| **LoL** | `LOL_DISCORD_WEBHOOK` | `LOL_DISCORD_ROLE_ID` | `LOL_MICUP_WEBHOOK` | `LOL_MICUP_ROLE_ID` |
| **VALORANT** | `VALORANT_DISCORD_WEBHOOK` | `VALORANT_DISCORD_ROLE_ID` | `VALORANT_MICUP_WEBHOOK` | `VALORANT_MICUP_ROLE_ID` |
| **Wild Rift** | `WILDRIFT_DISCORD_WEBHOOK` | `WILDRIFT_DISCORD_ROLE_ID` | `WILDRIFT_MICUP_WEBHOOK` | `WILDRIFT_MICUP_ROLE_ID` |

- **Discord Webhook:** `Kanal Ayarları > Entegrasyonlar > Webhook'lar > Yeni Webhook`
- **Micup Webhook:** `Kanalı Düzenle > Entegrasyonlar > Webhook'lar > Yeni Webhook`

#### 3. GitHub Actions Workflow İzinleri
Workflow'un `last_news*.txt` dosyalarını otomatik güncelleyip repoya commit edebilmesi için:
1. Reponuzda `Settings > Actions > General` sayfasına gidin.
2. **Workflow permissions** bölümünde **"Read and write permissions"** seçeneğini işaretleyin ve kaydedin.

### 💻 Yerel Geliştirme (Local Setup)

```bash
# Bağımlılıkları yükleyin
pip install -r requirements.txt

# Windows (PowerShell)
$env:DISCORD_WEBHOOK="TFT_DISCORD_WEBHOOK_URL"
$env:LOL_DISCORD_WEBHOOK="LOL_DISCORD_WEBHOOK_URL"
$env:VALORANT_DISCORD_WEBHOOK="VALORANT_DISCORD_WEBHOOK_URL"
python tft_news.py
```

---

## ⏰ Zamanlama Ayarı / Cron Schedule

Varsayılan olarak `.github/workflows/check_news.yml` dosyası her saat başının 17. dakikasında çalışır:
```yaml
on:
  schedule:
    - cron: '17 * * * *'
  workflow_dispatch: # Manuel tetiklemeye izin verir
```

---

## 📦 Bağımlılıklar / Dependencies

- [Python 3.12+](https://www.python.org/)
- [requests](https://requests.readthedocs.io/) - HTTP Requests & Discord/Micup Webhooks
- [beautifulsoup4](https://www.crummy.com/software/BeautifulSoup/) - HTML Parsing & Web Scraping

---

## 📄 Lisans / License

This project is open-source and free to use under the MIT standards. / Bu proje açık kaynaklıdır ve serbestçe kullanılabilir / geliştirilebilir.
