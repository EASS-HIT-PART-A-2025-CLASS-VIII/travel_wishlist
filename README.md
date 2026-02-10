# Travel Wishlist 🌍✈️

A backend microservice for tracking travel destinations and trip ideas, built with FastAPI.

## 🚀 Features

- **CRUD Operations**: Create, Read, Update (PUT/PATCH), and Delete destinations in your wishlist.
- **Data Validation**: Robust validation using Pydantic v2 (year, cost, priority, etc.).
- **Architecture**: Clean separation of concerns (Schemas, Repository, Endpoints).
- **Testing**: Comprehensive test suite using pytest and FastAPI TestClient.
- **Containerization**: Fully Dockerized for easy deployment (optional).
- **Developer Experience**: Includes a `.http` file for quick API testing in VS Code.

## 🛠️ Prerequisites

- Python 3.12+
- uv (optional, for easier dev commands)
- Docker (Optional)

## 📥 Installation

1.  Clone the repository:

    ```bash
    git clone https://github.com/EASS-HIT-PART-A-2025-CLASS-VIII/travel_wishlist
    cd travel_wishlist
    ```

2.  Initialize the environment and install dependencies:

    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # macOS/Linux
    source .venv/bin/activate

    pip install -r requirements.txt
    ```

## 🏃‍♂️ Running Locally

Start the development server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

-   **Swagger UI (Interactive Docs)**: http://127.0.0.1:8000/docs

## 🐳 Running with Docker

You can also run the application inside a Docker container:

1.  Build the image:

    ```bash
    docker build -t travel-wishlist .
    ```

2.  Run the container:

    ```bash
    docker run -p 8000:8000 travel-wishlist
    ```

    Access the docs at: http://localhost:8000/docs

## 🧪 Running Tests

Execute the automated test suite to verify functionality:

```bash
pytest -q
```

## 📂 Project Structure

| File | Description |
| :--- | :--- |
| `app/main.py` | Entry point of the application, registers API routes. |
| `app/api.py` | REST API endpoints. |
| `app/schemas.py` | Pydantic data schemas for validation. |
| `app/deps.py` | Dependency injection layer (repository wiring). |
| `app/repositories/` | In-memory data persistence layer. |
| `tests/` | Automated tests using TestClient + pytest. |
| `Dockerfile` | Configuration for building the Docker image. |
| `requirements.txt` | Python dependencies. |
| `rest_client.http` | VS Code REST client file for manual API testing. |
