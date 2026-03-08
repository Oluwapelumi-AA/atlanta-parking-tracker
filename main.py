import csv
from scraper import scrape_stubhub, scrape_spothero, scrape_parkwhiz

# URLs for the events
stubhub_urls = [
    "https://www.stubhub.com/atlanta-united-fc-atlanta-tickets-3-7-2026/event/159918650/?backUrl=%2Fmercedes-benz-stadium-tickets%2Fvenue%2F448258%2F",
    "https://www.stubhub.com/atlanta-united-fc-atlanta-tickets-3-14-2026/event/159919649/?backUrl=%2Fmercedes-benz-stadium-tickets%2Fvenue%2F448258%2F",
    "https://www.stubhub.com/atlanta-united-fc-atlanta-tickets-3-21-2026/event/159918709/?backUrl=%2Fmercedes-benz-stadium-tickets%2Fvenue%2F448258%2F",
    "https://www.stubhub.com/united-states-men-s-national-soccer-team-atlanta-tickets-3-28-2026/event/159995320/?backUrl=%2Fmercedes-benz-stadium-tickets%2Fvenue%2F448258%2F",
    "https://www.stubhub.com/united-states-men-s-national-soccer-team-atlanta-tickets-3-31-2026/event/159995390/?backUrl=%2Fmercedes-benz-stadium-tickets%2Fvenue%2F448258%2F"
]

spothero_urls = [
    "https://spothero.com/search?kind=event&id=1235113&hide_event_modal=true&view=dl",
    "https://spothero.com/search?kind=event&id=1235117&hide_event_modal=true&view=dl",
    "https://spothero.com/search?kind=event&id=1235086&hide_event_modal=true&view=dl",
    "https://spothero.com/search?kind=event&id=1240458&hide_event_modal=true&view=dl",
    "https://spothero.com/search?kind=event&id=1240477&hide_event_modal=true&view=dl"
]

parkwhiz_urls = [
    "https://www.parkwhiz.com/mercedes-benz-stadium-parking/real-salt-lake-at-atlanta-united-fc-1708793/?view=list",
    "https://www.parkwhiz.com/mercedes-benz-stadium-parking/philadelphia-union-at-atlanta-united-fc-1708794/?view=list",
    "https://www.parkwhiz.com/mercedes-benz-stadium-parking/d-c-united-at-atlanta-united-fc-1708795/?view=list",
    "https://www.parkwhiz.com/mercedes-benz-stadium-parking/united-states-vs-belgium-friendly-1712687/?view=list",
    "https://www.parkwhiz.com/mercedes-benz-stadium-parking/united-states-vs-portugal-friendly-1712688/?view=list"
]

def save_to_csv(results):
    with open("event_prices_comparison.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Event Title", "StubHub Ticket Prices", "Parking Prices (SpotHero + ParkWhiz)", "Price Difference (Ticket - Parking)"])
        for row in results:
            writer.writerow(row)

def main():
    all_results = []
    for i in range(len(stubhub_urls)):
        stub_prices = scrape_stubhub(stubhub_urls[i])
        sp_prices = scrape_spothero(spothero_urls[i])
        pw_prices = scrape_parkwhiz(parkwhiz_urls[i])
        comparison = zip(stub_prices, sp_prices, pw_prices)
        for stub_price, sp_price, pw_price in comparison:
            total_parking = sp_price + pw_price
            diff = stub_price - total_parking
            all_results.append([f"Event {i+1}", stub_price, total_parking, diff])
    save_to_csv(all_results)
    print("CSV file created successfully!")

if __name__ == "__main__":
    main()