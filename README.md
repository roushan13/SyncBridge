# 🐱🐶 SyncBridge

A simple FastAPI project that fetches data concurrently from **The Cat API** and **The Dog API**, combines the responses into a single dataset, and exposes the result through a REST API.

This project was built as a learning exercise to understand:

- Asynchronous programming with `asyncio`
- Concurrent API requests using `aiohttp`
- Data processing with `pandas`
- REST API development using `FastAPI`

---

## Features

- Fetches data from two different public APIs
- Uses `asyncio.gather()` for concurrent requests
- Converts API responses into Pandas DataFrames
- Merges the datasets into one
- Returns clean JSON through a FastAPI endpoint

---

## Technologies Used

- Python 3
- FastAPI
- aiohttp
- asyncio
- pandas
- uvicorn

---

## Project Structure

```
SyncBridge/
│
├── api.py
├── main.py
├── services/
├── models/
├── config/
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/SyncBridge.git
```

Move into the project directory:

```bash
cd SyncBridge
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the API

Start the FastAPI server:

```bash
uvicorn api:app --reload
```

The server will start at:

```
http://127.0.0.1:8000
```

---

## API Endpoint

### GET `/`

Fetches data from both APIs, merges the responses, and returns a unified JSON response.

Example response:

```json
[
  {
    "id": "ar0",
    "url": "https://cdn2.thecatapi.com/images/ar0.jpg",
    "width": 687,
    "height": 1024
  },
  {
    "id": "B35dV8-1_",
    "url": "https://images.dog.ceo/example.jpg",
    "width": 1280,
    "height": 672
  }
]
```

---

## APIs Used

- The Cat API
- The Dog API

---

## Future Improvements

- Better project structure using service layers
- Error handling and retries
- API configuration using environment variables
- Response models using Pydantic
- Logging
- Unit tests
- Docker support
- Pagination
- Image filtering by resolution

---

## Learning Outcomes

Through this project I learned how to:

- Work with asynchronous Python
- Fetch multiple APIs concurrently
- Process JSON data
- Use Pandas DataFrames
- Build REST APIs using FastAPI
- Return JSON responses from a backend service

---

## License

This project is open-source and intended for learning purposes.