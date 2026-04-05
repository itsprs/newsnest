import requests
import re
from urllib.parse import unquote, urlparse, parse_qs
from datetime import datetime, timedelta
import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

start_date = datetime(2017, 6, 21)
end_date = datetime(2017, 7, 3)

base_url = "https://epaper.prabhatkhabar.com/ranchi/ranchi-city/{date}/{page}"

MAX_WORKERS = 5
RETRIES = 3
SLEEP_BETWEEN = 0.4

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0"
})

IMG_REGEX = re.compile(r'id="main-image-page".+?src="([^"]+)"')

def extract_real_image_url(html):
    match = IMG_REGEX.search(html)
    if not match:
        return None

    src = match.group(1)

    if "url=" in src:
        parsed = urlparse(src)
        return unquote(parse_qs(parsed.query)["url"][0])

    return None


def get_image_url(page_url):
    try:
        res = session.get(page_url, timeout=5)
        if res.status_code != 200:
            return None

        return extract_real_image_url(res.text)

    except:
        return None


def download_image(url, filepath):
    for attempt in range(RETRIES):
        try:
            res = session.get(url, timeout=10)
            if res.status_code == 200:
                with open(filepath, "wb") as f:
                    f.write(res.content)
                print(f"✅ {filepath}")
                return True
        except:
            pass

        time.sleep(1)

    print(f"❌ Failed: {url}")
    return False


def make_folder(date):
    folder = date.strftime("%Y/%m/%d")
    os.makedirs(folder, exist_ok=True)
    return folder

current_date = start_date

while current_date <= end_date:
    formatted_date = current_date.strftime("%Y-%m-%d")
    print(f"\n📅 Processing {formatted_date}")

    folder = make_folder(current_date)

    tasks = []
    consecutive_failures = 0

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:

        for page_num in range(1, 51):
            page_url = base_url.format(date=formatted_date, page=page_num)

            img_url = get_image_url(page_url)

            if img_url:
                consecutive_failures = 0

                filepath = os.path.join(folder, f"page_{page_num}.jpg")

                if os.path.exists(filepath):
                    print(f"⏩ Skipped: {filepath}")
                    continue

                tasks.append(
                    executor.submit(download_image, img_url, filepath)
                )

            else:
                consecutive_failures += 1

                if consecutive_failures >= 3:
                    print(f"🛑 No more pages after {page_num}")
                    break

            time.sleep(SLEEP_BETWEEN)

        for future in as_completed(tasks):
            future.result()

    current_date += timedelta(days=1)

print("\n🎉 Done!")