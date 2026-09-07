import httpx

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
        "public_repos": data["public_repos"],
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