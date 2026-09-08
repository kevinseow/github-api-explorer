import httpx
from config import github_token
from pprint import pprint

def get_user(username: str) -> dict:
    r = httpx.get(
        f"https://api.github.com/users/{username}",
        headers={"Accept": "application/vnd.github.v3+json"}
        )
    print("status_code", r.status_code)
    if r.status_code == 200:
        data = r.json()
        info = {
            "login": data["login"],
            "email": data["email"],
            "bio": data["bio"],
            "followers": data["followers"],
            "following": data["following"],
        }
    elif r.status_code == 404:
        info = {"error": "404: GitHub user not found"}
    elif r.status_code == 403:
        info = {"error": "403: GitHub API request failed"}
    else:
        info = {"error": "GitHub API request failed"}
    return info


def get_user_repos(username: str) -> dict:
    r = httpx.get(
            f"https://api.github.com/users/{username}/repos",
            headers={
                "Accept": "application/vnd.github.v3+json",
                "Authorization": f"Bearer {github_token}"
            }
            )
    print("status_code", r.status_code)
    if r.status_code == 200:
        data = r.json()
        info = {}
        info["username"] = username
        info["repos"] = []
        for i in data:
            info["repos"].append({
                "name": i["name"],
                "description": i["description"],
                "url": i["url"],
                "language": i["language"],
            })
    elif r.status_code == 404:
        info = {"error": "404: GitHub user not found"}
    elif r.status_code == 403:
        info = {"error": "403: GitHub API request failed"}
    else:
        info = {"error": "GitHub API request failed"}
    return info