import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Setup Selenium WebDriver
def create_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # Run in headless mode (no browser window)
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver

# Scrape ticket prices from StubHub
def scrape_stubhub(url):
    driver = create_driver()
    driver.get(url)
    time.sleep(5)  # Wait for the page to load

    # Assuming the ticket price is inside an element with class 'price'
    ticket_prices = driver.find_elements(By.CLASS_NAME, 'price')
    prices = [float(price.text.replace('$', '').replace(',', '').strip()) for price in ticket_prices if price.text]
    
    driver.quit()
    return prices

# Scrape parking prices from SpotHero
def scrape_spothero(url):
    driver = create_driver()
    driver.get(url)
    time.sleep(5)  # Wait for the page to load

    # Assuming SpotHero parking price is within the 'price' class
    price_elements = driver.find_elements(By.CLASS_NAME, 'price')
    prices = [float(price.text.replace('$', '').replace(',', '').strip()) for price in price_elements if price.text]

    driver.quit()
    return prices

# Scrape parking prices from ParkWhiz
def scrape_parkwhiz(url):
    driver = create_driver()
    driver.get(url)
    time.sleep(5)  # Wait for the page to load

    # Assuming ParkWhiz parking prices are in elements with 'price' class
    price_elements = driver.find_elements(By.CLASS_NAME, 'price')
    prices = [float(price.text.replace('$', '').replace(',', '').strip()) for price in price_elements if price.text]

    driver.quit()
    return prices