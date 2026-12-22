
import requests
from bs4 import BeautifulSoup
import json
import os

CHANNEL = "mohemadsader"
URL = f"https://t.me/s/{CHANNEL}"
STATE_FILE = "state.json"


def get_posts():
    response = requests.get(URL, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    messages = soup.select(".tgme_widget_message")

    posts = []

    for message in messages:
        post_id = message.get("data-post", "").split("/")[-1]
        text_element = message.select_one(".tgme_widget_message_text")

        if post_id.isdigit() and text_element:
            posts.append({
                "id": int(post_id),
                "text": text_element.get_text("\n", strip=True)
            })

    return sorted(posts, key=lambda post: post["id"])


def main():
    posts = get_posts()

    if not posts:
        print("ماكو منشورات جديدة.")
        return

    last_id = 0

    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as file:
            last_id = json.load(file).get("last_id", 0)

    if last_id == 0:
        print("تم تسجيل آخر منشور كبداية.")
    else:
        new_posts = [post for post in posts if post["id"] > last_id]

        for post in new_posts:
            print("=" * 35)
            print(post["text"])

        print(f"عدد المنشورات الجديدة: {len(new_posts)}")

    with open(STATE_FILE, "w") as file:
        json.dump({"last_id": max(post["id"] for post in posts)}, file)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("حدث خطأ:", error)
