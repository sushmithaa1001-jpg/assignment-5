import json

with open("json_create.json") as f:
    data = json.load(f)
    print(data)