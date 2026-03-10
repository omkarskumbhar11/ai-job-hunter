import schedule
import time
from main import run

schedule.every().day.at("10:00").do(run)
schedule.every().day.at("13:00").do(run)
schedule.every().day.at("16:00").do(run)

while True:
    schedule.run_pending()
    time.sleep(60)
