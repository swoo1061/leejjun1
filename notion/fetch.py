def get_checkbox(page, field):
    return page["properties"].get(field, {}).get("checkbox", False)

def get_url(page, field):
    return page["properties"].get(field, {}).get("url")

def get_select(page, field):
    sel = page["properties"].get(field, {}).get("select")
    return sel["name"] if sel else None