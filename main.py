

import requests
from bs4 import BeautifulSoup

CHANNEL = "mohemadsader"
URL = f"https://t.me/s/{CHANNEL}"

def get_posts():
    try:
        response = requests.get(URL, timeout=20)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        messages = soup.select(".tgme_widget_message")

        if not messages:
            print("ما لكينا منشورات.")
            return

        for message in messages[-10:]:
            text = message.select_one(".tgme_widget_message_text")

            if text:
                print("=" * 35)
                print(text.get_text("\n", strip=True))

    except Exception as error:
        print("حدث خطأ:", error)


if __name__ == "__main__":
    get_posts()
