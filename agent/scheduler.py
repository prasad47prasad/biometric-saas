import time
from sync import sync_data

while True:
    print("⏳ Sync started...")
    sync_data()
    print("✅ Waiting 5 minutes...\n")
    time.sleep(300)