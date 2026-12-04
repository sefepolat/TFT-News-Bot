# 📢 TFT News Bot (Teamfight Tactics News & Patch Updates)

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

A serverless automation bot that automatically tracks the latest official **Teamfight Tactics (TFT)** news, patch notes, and game updates, posting instant notifications with role mentions to your **Discord** and/or **Micup** channels via Webhook.

### ✨ Features

- 🔍 **Automated Web Scraping:** Regularly scrapes the official TFT news portal (`https://teamfighttactics.leagueoflegends.com/tr-tr/news/`).
- ⚡ **24/7 Serverless Execution:** Runs on **GitHub Actions** hourly without requiring any VPS or dedicated server.
- 📢 **Multi-Platform Webhook Support:** Sends updates simultaneously to **Discord** and **Micup** (`micup.gg`), or whichever platform you configure.
- 🏷️ **Optional Role Pings:** Supports independent role mention IDs (`DISCORD_ROLE_ID` and `MICUP_ROLE_ID`) per platform.
- 🛡️ **Duplicate Prevention:** Tracks the last 2 posted articles in `last_news.txt` to prevent duplicate notifications even if the latest article is removed or reordered.
- 🔄 **Sequential Delivery:** When multiple new articles are found, they are posted in chronological order (oldest to newest).

### 🛠️ Architecture & Workflow

```mermaid
graph TD
    A["GitHub Actions Cron / Dispatch"] -->|Triggers| B["tft_news.py"]
    B -->|HTTP GET & Parse| C["Official TFT Website"]
    C -->|Latest News List| B
    B -->|Compare Link| D{"Matches last_news.txt?"}
    D -->|New News Available| E["Send Discord & Micup Webhooks"]
    E --> F["Update last_news.txt & Commit/Push to Repo"]
    D -->|No New Updates| G["Terminate Run"]
```

### ⚙️ Setup & Configuration

#### 1. Clone or Fork the Repository
```bash
git clone https://github.com/sefepolat/TFT-News-Bot.git
cd TFT-News-Bot
```

#### 2. Configure Webhook Secrets (Discord & Micup)
You can configure **Discord**, **Micup**, or **both at the same time**:

1. **Create Channel Webhooks:**
   - **Discord:** `Channel Settings > Integrations > Webhooks > New Webhook` -> Copy Webhook URL.
   - **Micup:** `Edit Channel > Integrations > Webhooks > New Webhook` -> Copy Webhook URL.
2. **Add Secrets in GitHub:**
   Go to `Settings > Secrets and variables > Actions > New repository secret`:
   - `DISCORD_WEBHOOK`: *(Optional if using Micup only)* Your Discord Webhook URL.
   - `MICUP_WEBHOOK`: *(Optional if using Discord only)* Your Micup Webhook URL.
   - `DISCORD_ROLE_ID`: *(Optional)* Discord Role ID to mention.
   - `MICUP_ROLE_ID`: *(Optional)* Micup Role ID to mention.

#### 3. Customize Defaults in Code (Optional)
You can also edit default URLs or role IDs directly in `tft_news.py`:
```python
# tft_news.py
TARGET_URL = "https://teamfighttactics.leagueoflegends.com/tr-tr/news/"
DISCORD_ROLE_ID = (os.getenv("DISCORD_ROLE_ID") or "YOUR_DISCORD_ROLE_ID").strip()
MICUP_ROLE_ID = (os.getenv("MICUP_ROLE_ID") or "YOUR_MICUP_ROLE_ID").strip()
```

#### 4. Enable GitHub Actions Write Permissions
To allow GitHub Actions to commit `last_news.txt` back to the repository:
1. Navigate to `Settings > Actions > General`.
2. Under **Workflow permissions**, select **"Read and write permissions"** and click Save.

### 💻 Local Development

To test the bot locally on your machine:

```bash
# Install dependencies
pip install -r requirements.txt

# Run with environment variables (PowerShell)
$env:DISCORD_WEBHOOK="YOUR_DISCORD_WEBHOOK_URL"
$env:MICUP_WEBHOOK="YOUR_MICUP_WEBHOOK_URL"
$env:MICUP_ROLE_ID="YOUR_MICUP_ROLE_ID"
python tft_news.py

# Run with environment variables (Linux / macOS Bash)
DISCORD_WEBHOOK="YOUR_URL" MICUP_WEBHOOK="YOUR_MICUP_URL" python tft_news.py
```

### ⏰ Scheduling (Cron Expression)

By default, `.github/workflows/check_news.yml` runs every hour at minute 17:
```yaml
on:
  schedule:
    - cron: '17 * * * *'
  workflow_dispatch: # Allows manual trigger from Actions tab
```

---

<a name="-türkçe"></a>
## 🇹🇷 Türkçe

Resmi **Teamfight Tactics (TFT)** web sitesindeki en son haberleri, güncellemeleri ve yama notlarını otomatik olarak takip eden, yeni içerik yayınlandığında **Discord** ve/veya **Micup** sunucunuza webhook aracılığıyla anında bildirim gönderen sunucusuz (serverless) bir otomasyon botudur.

### ✨ Özellikler

- 🔍 **Otomatik Web Scraping:** Resmi TFT haber sayfasını (`https://teamfighttactics.leagueoflegends.com/tr-tr/news/`) düzenli aralıklarla tarar.
- ⚡ **7/24 Sunucusuz Çalışma:** Herhangi bir VPS veya sunucuya ihtiyaç duymadan **GitHub Actions** üzerinde saatlik olarak çalışır.
- 📢 **Çoklu Platform Desteği (Discord & Micup):** Yeni haber veya yama notu düştüğünde hem **Discord** hem **Micup** (`micup.gg`) kanallarına (veya sadece tanımladığınız platforma) aynı anda bildirim gönderir.
- 🏷️ **Bağımsız Rol Etiketleme:** Discord ve Micup için ayrı ayrı rol ID'si (`DISCORD_ROLE_ID` ve `MICUP_ROLE_ID`) tanımlanabilir.
- 🛡️ **Mükerrer Bildirim Koruması:** Gönderilen son 2 haber linkini `last_news.txt` dosyasında depolar; böylece en üstteki haber silinse veya sırası değişse bile eski haberlerin tekrar gönderilmesini engeller.
- 🔄 **Sıralı İletim:** Birden fazla yeni haber tespit edildiğinde eski olandan yeni olana doğru kronolojik sırayla paylaşım yapar.

### 🛠️ Çalışma Mantığı

```mermaid
graph TD
    A["GitHub Actions Cron / Dispatch"] -->|Tetiklenir| B["tft_news.py"]
    B -->|HTTP GET & Parse| C["TFT Resmi Web Sitesi"]
    C -->|Son Haberler| B
    B -->|Karşılaştırma| D{"last_news.txt ile Eşleşiyor mu?"}
    D -->|Yeni Haber Var| E["Discord & Micup Webhook Bildirimi Gönder"]
    E --> F["last_news.txt Güncelle & Git Commit / Push"]
    D -->|Yeni Haber Yok| G["İşlemi Sonlandır"]
```

### ⚙️ Kurulum ve Yapılandırma

#### 1. Repoyu Klonlayın veya Fork'layın
```bash
git clone https://github.com/sefepolat/TFT-News-Bot.git
cd TFT-News-Bot
```

#### 2. Discord ve Micup Webhook Secret'larını Ekleyin
Botu sadece Discord, sadece Micup veya **ikisi birden aynı anda** çalışacak şekilde ayarlayabilirsiniz:

1. **Kanal Webhook'larını Oluşturun:**
   - **Discord:** `Kanal Ayarları > Entegrasyonlar > Webhook'lar > Yeni Webhook` -> URL'yi kopyalayın.
   - **Micup:** `Kanalı Düzenle > Entegrasyonlar > Webhook'lar > Yeni Webhook` -> URL'yi kopyalayın.
2. **GitHub Secrets Ekleyin:**
   GitHub reponuzda `Settings > Secrets and variables > Actions > New repository secret` adımlarını izleyin:
   - `DISCORD_WEBHOOK`: Discord Webhook URL'niz *(Sadece Micup kullanacaksanız boş bırakabilirsiniz)*.
   - `MICUP_WEBHOOK`: Micup Webhook URL'niz *(Sadece Discord kullanacaksanız boş bırakabilirsiniz)*.
   - `DISCORD_ROLE_ID`: *(Opsiyonel)* Discord'da etiketlenecek rolün ID'si.
   - `MICUP_ROLE_ID`: *(Opsiyonel)* Micup'ta etiketlenecek rolün ID'si.

#### 3. Kod İçinden Varsayılan Ayarlar (Opsiyonel)
Dilerseniz `tft_news.py` içerisinden varsayılan değerleri doğrudan da düzenleyebilirsiniz:
```python
# tft_news.py
TARGET_URL = "https://teamfighttactics.leagueoflegends.com/tr-tr/news/"
DISCORD_ROLE_ID = (os.getenv("DISCORD_ROLE_ID") or "DISCORD_ROL_ID").strip()
MICUP_ROLE_ID = (os.getenv("MICUP_ROLE_ID") or "MICUP_ROL_ID").strip()
```

#### 4. GitHub Actions Workflow İzinleri
Workflow'un `last_news.txt` dosyasını otomatik güncelleyip repoya commit edebilmesi için:
1. Reponuzda `Settings > Actions > General` sayfasına gidin.
2. **Workflow permissions** bölümünde **"Read and write permissions"** seçeneğini işaretleyin ve kaydedin.

### 💻 Yerel Geliştirme (Local Setup)

Projeyi kendi bilgisayarınızda test etmek için:

```bash
# Bağımlılıkları yükleyin
pip install -r requirements.txt

# Windows (PowerShell)
$env:DISCORD_WEBHOOK="DISCORD_WEBHOOK_URL"
$env:MICUP_WEBHOOK="MICUP_WEBHOOK_URL"
$env:MICUP_ROLE_ID="MICUP_ROL_ID"
python tft_news.py

# Linux / macOS (Bash)
DISCORD_WEBHOOK="URL" MICUP_WEBHOOK="URL" python tft_news.py
```

### ⏰ Zamanlama Ayarı (Cron Schedule)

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
