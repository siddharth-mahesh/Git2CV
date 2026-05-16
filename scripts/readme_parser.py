from github import Github
import os
import re
import json
from dotenv import load_dotenv

load_dotenv()

g = Github(os.getenv("GITHUB_TOKEN"))
user = g.get_user(os.getenv("GITHUB_USERNAME"))

keywords = [
    "PyTorch",
    "TensorFlow",
    "CUDA",
    "MPI",
    "OpenMP",
    "GSL",
    "NumPy",
    "SciPy",
    "Docker",
    "Kubernetes",
    "CMake"
]

found = set()

for repo in user.get_repos():
    try:
        readme = repo.get_readme()
        content = readme.decoded_content.decode()

        for kw in keywords:
            if re.search(kw, content, re.IGNORECASE):
                found.add(kw)

    except:
        pass

with open("data/readme_skills.json", "w") as f:
    json.dump(list(found), f, indent=2)

print(found)