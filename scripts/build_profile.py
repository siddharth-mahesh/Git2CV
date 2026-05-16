import json

with open("data/graphql_data.json") as f:
    graphql = json.load(f)

with open("data/skills.json") as f:
    skills = json.load(f)

with open("data/readme_skills.json") as f:
    readme_skills = json.load(f)

user = graphql["data"]["user"]

profile = {
    "name": user["name"],
    "github": user["login"],
    "bio": user["bio"],
    "total_contributions":
        user["contributionsCollection"]
            ["contributionCalendar"]
            ["totalContributions"],

    "skills": {
        "languages": skills["languages"],
        "tools": readme_skills
    },

    "repositories": []
}

for repo in user["repositories"]["nodes"]:
    profile["repositories"].append({
        "name": repo["name"],
        "description": repo["description"],
        "stars": repo["stargazerCount"],
        "language":
            repo["primaryLanguage"]["name"]
            if repo["primaryLanguage"]
            else None
    })

with open("data/final_profile.json", "w") as f:
    json.dump(profile, f, indent=2)

print("Created final profile")