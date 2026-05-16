import requests
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")
USERNAME = os.getenv("GITHUB_USERNAME")

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

query = """
query($username:String!) {
  user(login:$username) {
    name
    login
    bio
    repositories(first:100, ownerAffiliations: OWNER) {
      nodes {
        name
        description
        stargazerCount
        forkCount
        primaryLanguage {
          name
        }
      }
    }

    contributionsCollection {
      contributionCalendar {
        totalContributions
      }

      commitContributionsByRepository(maxRepositories: 20) {
        repository {
          name
        }
        contributions(first:100) {
          totalCount
        }
      }
    }
  }
}
"""

response = requests.post(
    "https://api.github.com/graphql",
    json={
        "query": query,
        "variables": {"username": USERNAME}
    },
    headers=headers
)

data = response.json()

with open("data/graphql_data.json", "w") as f:
    import json
    json.dump(data, f, indent=2)

print("Saved GraphQL data")