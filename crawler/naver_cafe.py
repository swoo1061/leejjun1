import requests

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def to_mobile(url):
    return url.replace("cafe.naver.com", "m.cafe.naver.com")

def check_page_access(url):
    try:
        r = requests.get(to_mobile(url), headers=HEADERS, timeout=10)
        return r.status_code == 200
    except:
        return False