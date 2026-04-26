import time

import requests


def fetch_app1_message(retries=10, delay=1):
    url = "http://app1:5000/"
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            print("Response from App 1:", response.text)
            return
        except requests.RequestException as exc:
            print(f"Attempt {attempt}/{retries} failed: {exc}")
            if attempt < retries:
                time.sleep(delay)

    raise SystemExit("Could not reach app1 after multiple attempts.")


if __name__ == "__main__":
    fetch_app1_message()
