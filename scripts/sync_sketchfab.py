
import json
import urllib.request
from datetime import datetime, timezone

url = "https://api.sketchfab.com/v3/models?user=fatihekinyilmaz&count=24"
models = []

while url:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Portfolio-Sync/1.0"}
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)

    for model in data.get("results", []):
        models.append({
            "uid": model["uid"],
            "name": model["name"],
            "publishedAt": model.get("publishedAt") or model.get("createdAt") or "",
            "url": model.get("viewerUrl", "")
        })

    url = data.get("next")

if not models:
    raise RuntimeError("Sketchfab models could not be loaded")

models.sort(key=lambda x: x["publishedAt"], reverse=True)

with open("models.json", "w", encoding="utf-8") as f:
    json.dump({
        "updatedAt": datetime.now(timezone.utc).isoformat(),
        "models": models
    }, f, ensure_ascii=False, indent=2)
