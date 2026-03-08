# 🅿️ Atlanta Event Parking & Ticket Price Tracker

A Python-based web scraping project that collects and compares **parking prices** and **ticket prices** across multiple platforms for Atlanta United FC and USMNT events at Mercedes-Benz Stadium.

---

## 📊 Platforms Covered

| Platform                             | Data Type      | Method                     |
| ------------------------------------ | -------------- | -------------------------- |
| [ParkWhiz](https://www.parkwhiz.com) | Parking prices | Selenium + smart wait      |
| [SpotHero](https://www.spothero.com) | Parking prices | Selenium + dynamic scroll  |
| [StubHub](https://www.stubhub.com)   | Ticket prices  | Selenium + anti-bot bypass |

---

## 🗓️ Events Tracked

- Real Salt Lake at Atlanta United FC — Mar 7, 2026
- Philadelphia Union at Atlanta United FC — Mar 14, 2026
- D.C. United at Atlanta United FC — Mar 21, 2026
- United States vs Belgium (Friendly) — Mar 28, 2026
- United States vs Portugal (Friendly) — Mar 31, 2026

---

## 📁 Project Structure

```
atlanta-parking-tracker/
│
├── scrapers/
│   ├── parkwhiz_scraper.py      # Scrapes parking prices from ParkWhiz
│   ├── spothero_scraper.py      # Scrapes parking prices from SpotHero
│   └── stubhub_scraper.py       # Scrapes ticket prices from StubHub
│
├── reports/
│   └── generate_report.py       # Compares all platforms & generates Excel report
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/atlanta-parking-tracker.git
cd atlanta-parking-tracker
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> **Note:** ChromeDriver is managed automatically via `webdriver-manager`. No manual download needed.

---

## 🚀 Usage

### Run individual scrapers

```bash
# Scrape ParkWhiz parking prices
python scrapers/parkwhiz_scraper.py

# Scrape SpotHero parking prices
python scrapers/spothero_scraper.py

# Scrape StubHub ticket prices
python scrapers/stubhub_scraper.py
```

Each scraper saves a `.csv` file to the project root.

### Generate the comparison report

```bash
python reports/generate_report.py
```

This reads the three CSV outputs and produces a formatted Excel workbook:  
**`Atlanta_Prices_Side_By_Side.xlsx`** — with per-event sheets and an all-events summary.

---

## 📈 Sample Report Output

The generated Excel report includes:

- **All Events Summary** — side-by-side price listings across all platforms with Min / Max / Avg stats
- **Per-Event Sheets** — individual breakdowns for each game/match
- **Parking Comparison** — SpotHero vs ParkWhiz with price difference highlights
- **Cheapest Platform** — quick-reference table showing which platform saves the most per event

---

## 🛡️ Anti-Bot Techniques Used

StubHub and other platforms actively detect and block automated browsers. This project uses several techniques to improve reliability:

- `--disable-blink-features=AutomationControlled` Chrome flag
- Spoofed `navigator.webdriver` via Chrome DevTools Protocol (CDP)
- Realistic User-Agent string
- Runs in **visible (non-headless)** mode to avoid fingerprint detection
- Smart scrolling with dynamic height detection
- Multi-selector fallback with regex price extraction
- Debug HTML saved on scrape failure for inspection

---

## ⚠️ Disclaimer

This project is intended for **personal research and educational purposes only**.  
Please review the Terms of Service of each platform before scraping. Be respectful of rate limits and avoid excessive automated requests.

---

## 🧰 Tech Stack

- **Python 3.9+**
- **Selenium** — browser automation
- **webdriver-manager** — automatic ChromeDriver management
- **pandas** — data manipulation
- **openpyxl** — Excel report generation
- **re** — regex price extraction

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
