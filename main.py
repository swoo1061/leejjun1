from config.notion_mapping import NOTION_DBS
from notion.client import query_database, update_page
from notion.fetch import get_checkbox
from logic.refresh_and_update import process_page

for name, cfg in NOTION_DBS.items():
    pages = query_database(cfg["database_id"])

    # DB 전체 새로고침 여부
    force = False
    for p in pages:
        if get_checkbox(p, cfg["db_refresh_flag"]):
            force = True
            break

    for page in pages:
        process_page(page, cfg, force=force)

    # 전체 새로고침 플래그 해제
    if force:
        for p in pages:
            update_page(p["id"], {
                cfg["db_refresh_flag"]: {"checkbox": False}
            })