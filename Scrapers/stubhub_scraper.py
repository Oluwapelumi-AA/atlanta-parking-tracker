import time
import re
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

urls = [
    ("Real Salt Lake at Atlanta United FC", "https://www.stubhub.com/atlanta-united-fc-atlanta-tickets-3-7-2026/event/159918650/"),
    ("Philadelphia Union at Atlanta United FC", "https://www.stubhub.com/atlanta-united-fc-atlanta-tickets-3-14-2026/event/159919649/"),
    ("D.C. United at Atlanta United FC", "https://www.stubhub.com/atlanta-united-fc-atlanta-tickets-3-21-2026/event/159918709/"),
    ("United States vs Belgium - Friendly", "https://www.stubhub.com/united-states-men-s-national-soccer-team-atlanta-tickets-3-28-2026/event/159995320/"),
    ("United States vs Portugal - Friendly", "https://www.stubhub.com/united-states-men-s-national-soccer-team-atlanta-tickets-3-31-2026/event/159995390/"),
]

# --- Anti-bot Chrome options ---
options = Options()
options.add_argument("--start-maximized")
options.add_argument("--window-size=1920,1080")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-blink-features=AutomationControlled")  # KEY: hides Selenium
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)
options.add_argument(
    "--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
)
# Run WITHOUT headless — StubHub aggressively blocks headless browsers
# options.add_argument("--headless=new")  # Leave commented out

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Hide webdriver flag via JS (extra anti-detection)
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
    "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
})

wait = WebDriverWait(driver, 20)
results = []

# Price selectors to try (StubHub uses dynamic class names, so we cast a wide net)
PRICE_SELECTORS = [
    "[data-testid='ticket-price']",
    "[class*='TicketPrice']",
    "[class*='ticket-price']",
    "[class*='price']",
    "span[class*='Price']",
    "div[class*='Price']",
]

for title, url in urls:
    print(f"\n🔍 Scraping: {title}")
    driver.get(url)

    # Wait for page to load
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    time.sleep(8)  # Let JS render

    # Scroll to load all ticket listings
    print("  Scrolling to load listings...")
    last_height = driver.execute_script("return document.body.scrollHeight")
    for i in range(20):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break  # Stop if no more content loads
        last_height = new_height

    ticket_prices = []

    # Try specific selectors first
    for selector in PRICE_SELECTORS:
        elements = driver.find_elements(By.CSS_SELECTOR, selector)
        found = [el.text.strip() for el in elements if "$" in el.text]
        if found:
            ticket_prices = found
            print(f"  ✅ Found {len(ticket_prices)} prices via selector: {selector}")
            break

    # Fallback: regex scan full page source
    if not ticket_prices:
        page_source = driver.page_source
        ticket_prices = list(set(re.findall(r'\$[\d,]+(?:\.\d{2})?', page_source)))
        if ticket_prices:
            print(f"  ⚠️  Regex fallback found: {ticket_prices}")
        else:
            print(f"  ❌ No prices found — saving debug HTML")
            with open(f"debug_{title[:25].replace(' ', '_')}.html", "w", encoding="utf-8") as f:
                f.write(page_source)

    results.append({
        "Event Title": title,
        "Total Tickets Found": len(ticket_prices),
        "Min Price": min(ticket_prices, key=lambda x: float(x.replace("$","").replace(",",""))) if ticket_prices else "",
        "Max Price": max(ticket_prices, key=lambda x: float(x.replace("$","").replace(",",""))) if ticket_prices else "",
        "All Ticket Prices": "; ".join(ticket_prices),
    })

    time.sleep(3)  # Polite delay between requests

driver.quit()

df = pd.DataFrame(results)
df.to_csv("stubhub_ticket_prices.csv", index=False)
print("\n✅ StubHub ticket data saved to stubhub_ticket_prices.csv!")