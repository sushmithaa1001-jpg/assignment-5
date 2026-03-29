import json

data = {"name":"A","age":20}
with open("output.json","w") as f:
    json.dump(data,f)