import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


urls = [
"https://spothero.com/search?kind=event&id=1235113&hide_event_modal=true&view=dl",
"https://spothero.com/search?kind=event&id=1235117&hide_event_modal=true&view=dl",
"https://spothero.com/search?kind=event&id=1235086&hide_event_modal=true&view=dl",
"https://spothero.com/search?kind=event&id=1240458&hide_event_modal=true&view=dl",
"https://spothero.com/search?kind=event&id=1240477&hide_event_modal=true&view=dl"
]


def start_browser():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    return driver


def scrape_spothero():

    driver = start_browser()

    results = []

    for url in urls:

        print("Opening:", url)

        driver.get(url)

        time.sleep(8)

        # Scroll to load parking prices
        for i in range(5):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
            time.sleep(2)

        title = driver.title

        prices = []

        elements = driver.find_elements(By.XPATH, "//*[contains(text(),'$')]")

        for e in elements:

            text = e.text

            if "$" in text and len(text) < 10:

                prices.append(text)

        prices = list(set(prices))

        print("Prices found:", prices)

        results.append({
            "Event Title": title,
            "Parking Prices": prices
        })

    driver.quit()

    df = pd.DataFrame(results)

    df.to_csv("spothero_prices.csv", index=False)

    print("CSV CREATED SUCCESSFULLY")


scrape_spothero()