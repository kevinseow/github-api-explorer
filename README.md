# GitHub API Explorer

[LEARNING PROJECT - IN DEVELOPMENT]
A lightweight REST service built with **FastAPI** and **HTTPX** that interfaces with GitHub's public API to fetch, transform, and serve profile and repository data.

---

## 🚀 Features

- **Profile Explorer**: Fetch curated details for any public GitHub profile (`/api/users/{username}`).
- **Health Check**: Service monitoring endpoint (`/health`).
- **Interactive Documentation**: Auto-generated OpenAPI & Swagger UI available out of the box.
- **Fast Modern Tooling**: Managed with [`uv`](https://docs.astral.sh/uv/) for lightning-fast dependency resolution and virtual environments.

---

## 🛠️ Tech Stack

- **Language:** Python 3.12+
- **Web Framework:** [FastAPI](https://fastapi.tiangolo.com/)
- **HTTP Client:** [HTTPX](https://www.python-httpx.org/)
- **Data Validation:** [Pydantic](https://docs.pydantic.dev/)
- **Package Manager:** [uv](https://github.com/astral-sh/uv)

---

## 📁 Project Structure

```text
github-api-explorer/
├── src/
│   └── github_api_explorer/
│       ├── __init__.py
│       └── github_client.py     # GitHub API client using HTTPX
├── main.py                      # FastAPI application and route handlers
├── pyproject.toml               # Project metadata & dependencies
├── uv.lock                      # Deterministic dependency lockfile
└── README.md
```

---

## 🏁 Getting Started

### Prerequisites

Ensure you have [`uv`](https://docs.astral.sh/uv/) installed.

```powershell
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/kevinseow/github-api-explorer.git
   cd github-api-explorer
   ```

2. **Install dependencies and sync the virtual environment:**
   ```bash
   uv sync
   ```

### Running the Application

Start the development server with live reload:

```bash
uv run fastapi dev
```

The API will be running at `http://127.0.0.1:8000`.

---

## 📖 API Documentation & Endpoints

FastAPI automatically generates interactive Swagger documentation:
- **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

### Available Endpoints

#### 1. Health Check
```http
GET /health/ok
```
**Response:**
```json
{
  "status": "ok"
}
```

#### 2. Get User Profile
```http
GET /api/users/{username}
```
**Example Request:**
```bash
curl http://127.0.0.1:8000/api/users/kevinseow
```
**Example Response (`200 OK`):**
```json
{
  "login": "kevinseow",
  "email": null,
  "bio": null,
  "public_repos": 5,
  "followers": 1,
  "following": 3
}
```

---

## 🗺️ Roadmap

- [ ] Add `/api/users/{username}/repos` endpoint to list repositories and stars.
- [ ] Add rate-limit and error response schemas with Pydantic models.
- [ ] Add automated unit and integration tests using `pytest` and `httpx.AsyncClient`.
- [ ] Dockerize the application.