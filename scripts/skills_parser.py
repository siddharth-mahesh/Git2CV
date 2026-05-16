import json
from collections import Counter

with open("data/languages.json") as f:
    langs = json.load(f)

skills = {
    "languages": [],
    "tools": [],
    "domains": []
}

sorted_langs = sorted(
    langs.items(),
    key=lambda x: x[1],
    reverse=True
)

skills["languages"] = [x[0] for x in sorted_langs[:10]]

with open("data/skills.json", "w") as f:
    json.dump(skills, f, indent=2)

print(skills)