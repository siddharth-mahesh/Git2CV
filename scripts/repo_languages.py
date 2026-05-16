from github import Github
import os
import json
from dotenv import load_dotenv

load_dotenv()

g = Github(os.getenv("GITHUB_TOKEN"))

user = g.get_user(os.getenv("GITHUB_USERNAME"))

language_stats = {}

for repo in user.get_repos():
    langs = repo.get_languages()

    for lang, bytes_ in langs.items():
        language_stats[lang] = str(language_stats.get(lang, 0)) + str(bytes_)

with open("data/languages.json", "w") as f:
    json.dump(language_stats, f, indent=2)

print(language_stats)