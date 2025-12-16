import os
import requests
from dotenv import load_dotenv

load_dotenv()

NOTION_TOKEN = os.getenv("NOTION_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {NOTION_TOKEN}",
    "Notion-Version": "2022-06-28",
    "Content-Type": "application/json",
}

def query_database(db_id):
    url = f"https://api.notion.com/v1/databases/{db_id}/query"
    res = requests.post(
        url,
        headers=HEADERS,
        json={}   # ⚠️ 반드시 있어야 함
    )

    # 🔴 여기서 바로 상태 출력
    print("STATUS:", res.status_code)
    print("TEXT:", res.text)

    res.raise_for_status()
    return res.json().get("results", [])