# Travel Wishlist 🌍✈️

A backend microservice for tracking travel destinations and trip ideas, built with FastAPI.

---

## 🚀 Features

* **CRUD Operations**: Create, Read, Update (PUT/PATCH), and Delete destinations in your wishlist.
* **Data Validation**: Robust validation using Pydantic v2 (year, cost, priority, etc.).
* **Architecture**: Clean separation of concerns (Schemas, Repository, Endpoints).
* **Testing**: Comprehensive test suite using pytest and FastAPI TestClient.
* **Containerization**: Fully Dockerized for easy deployment (optional).
* **Developer Experience**: Includes a `.http` file for quick API testing in VS Code.

---

## 🛠️ Prerequisites

* Python 3.12+
* uv (optional, for easier dev commands)
* Docker (Optional)

---

## 📥 Installation

Clone the repository:

```bash
git clone https://github.com/EASS-HIT-PART-A-2025-CLASS-VIII/travel_wishlist
cd travel-wishlist
```

Initialize the environment and install dependencies:

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

## 🏃‍♂️ Running Locally

Start the development server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:
* **Swagger UI (Interactive Docs)**: http://127.0.0.1:8000/docs

---

## 🐳 Running with Docker

You can also run the application inside a Docker container:

Build the image:

```bash
docker build -t travel-wishlist .
```

Run the container:

```bash
docker run -p 8000:8000 travel-wishlist
```

Access the docs at: http://localhost:8000/docs

---

## 🧪 Running Tests

Execute the automated test suite to verify functionality:

```bash
pytest -q
```

---

## 📂 Project Structure

| File | Description |
|------|-------------|
| `main.py` | Entry point of the application, registers API routes. |
| `api.py`  | REST API endpoints. |
| `schemas.py` | Pydantic data schemas for validation. |
| `deps.py` | Dependency injection layer (repository wiring). |
| `repositories/destinations_repo.py` | In-memory data persistence layer. |
| `api.py` | API endpoints for CRUD operations. |
| `tests/test_destinations.py` | Automated tests using TestClient + pytest. |
| `Dockerfile` | Configuration for building the Docker image. |
| `requirements.txt` | Python dependencies. |
| `rest_client.http` | VS Code REST client file for manual API testing. |
