import json

data = {"menu": "Es Teh – Jumbo"}
print("tanpa ensure_ascii=False :", json.dumps(data))
print("dengan ensure_ascii=False:", json.dumps(data, ensure_ascii=False))
