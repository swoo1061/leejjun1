from notion.client import query_database

pages = query_database("2cb286f326ff81c3a617000c2c6aa5ba")
print(len(pages))