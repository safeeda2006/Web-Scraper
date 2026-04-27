import schedule
import time
from scraper import init_db, scrape

INTERVAL_MINUTES = 10

init_db()
scrape()  # run immediately on start

schedule.every(INTERVAL_MINUTES).minutes.do(scrape)
print(f"Scheduler running — scraping every {INTERVAL_MINUTES} minutes. Press Ctrl+C to stop.")

while True:
    schedule.run_pending()
    time.sleep(1)
