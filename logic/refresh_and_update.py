from datetime import datetime
from notion.fetch import get_url, get_select, get_checkbox
from notion.client import update_page
from crawler.naver_cafe import check_page_access

def process_page(page, cfg, force=False):
    if not force:
        status = get_select(page, cfg["status"])
        if status != "대기":
            return

    url = get_url(page, cfg["url"])
    if not url:
        return

    prev_new = get_checkbox(page, cfg["new"])
    accessible = check_page_access(url)

    updates = {
        cfg["last_run"]: {
            "date": {"start": datetime.now().date().isoformat()}
        }
    }

    # 🔥 NEW 댓글은 False → True일 때만
    if not prev_new and accessible:
        updates[cfg["new"]] = {"checkbox": True}

    update_page(page["id"], updates)