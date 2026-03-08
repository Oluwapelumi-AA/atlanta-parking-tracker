import csv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

parkwhiz_urls = [
    ("Real Salt Lake at Atlanta United FC - Mar 7", "https://www.parkwhiz.com/mercedes-benz-stadium-parking/real-salt-lake-at-atlanta-united-fc-1708793/?view=list"),
    ("Philadelphia Union at Atlanta United FC - Mar 14", "https://www.parkwhiz.com/mercedes-benz-stadium-parking/philadelphia-union-at-atlanta-united-fc-1708794/?view=list"),
    ("D.C. United at Atlanta United FC - Mar 21", "https://www.parkwhiz.com/mercedes-benz-stadium-parking/d-c-united-at-atlanta-united-fc-1708795/?view=list"),
    ("United States vs Belgium - Mar 28", "https://www.parkwhiz.com/mercedes-benz-stadium-parking/united-states-vs-belgium-friendly-1712687/?view=list"),
    ("United States vs Portugal - Mar 31", "https://www.parkwhiz.com/mercedes-benz-stadium-parking/united-states-vs-portugal-friendly-1712688/?view=list"),
]

options = Options()
options.add_argument("--start-maximized")
options.add_argument("--headless=new")  # Use newer headless mode
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--window-size=1920,1080")
# Mimic a real browser to avoid bot detection
options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
wait = WebDriverWait(driver, 20)

results = []

# Selectors to try in order (ParkWhiz may use any of these)
PRICE_SELECTORS = [
    "[class*='price']",
    "[class*='Price']",
    "[data-price]",
    ".listing-price",
    ".pw-price",
    "span[class*='price']",
    "div[class*='price']",
]

for title, url in parkwhiz_urls:
    print(f"\nScraping: {title}")
    driver.get(url)

    prices = []
    try:
        # Wait for the page body to load first
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        time.sleep(6)  # Extra wait for JS-rendered content

        # Dump page source to inspect what's actually there
        page_source = driver.page_source

        # Try each selector
        for selector in PRICE_SELECTORS:
            elements = driver.find_elements(By.CSS_SELECTOR, selector)
            found = [el.text.strip() for el in elements if el.text.strip() and "$" in el.text]
            if found:
                prices = found
                print(f"  ✅ Found {len(prices)} prices with selector: {selector}")
                break

        # Fallback: search full page text for price patterns
        if not prices:
            import re
            price_matches = re.findall(r'\$\d+(?:\.\d{2})?', page_source)
            prices = list(set(price_matches))  # deduplicate
            if prices:
                print(f"  ⚠️  Used regex fallback, found: {prices}")
            else:
                print(f"  ❌ No prices found at all for {title}")

                # Save page source for debugging
                with open(f"debug_{title[:20].replace(' ', '_')}.html", "w", encoding="utf-8") as f:
                    f.write(page_source)
                print(f"  💾 Saved debug HTML for inspection")

    except Exception as e:
        print(f"  ❌ Error: {e}")

    results.append({
        "Event Title": title,
        "Total Parking Listings": len(prices),
        "Parking Prices": "; ".join(prices)  # CSV-friendly string instead of list
    })

csv_file = "parkwhiz_parking_prices.csv"
with open(csv_file, mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["Event Title", "Total Parking Listings", "Parking Prices"])
    writer.writeheader()
    writer.writerows(results)

print(f"\n✅ Done! Results saved to {csv_file}")
driver.quit()