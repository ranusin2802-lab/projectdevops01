# Quotes Microservices Project

A simple microservices-based application built using Python, Flask, Docker, and Docker Compose.

The application consists of two independent services: a Quotes API that provides random quotes and a Web application that fetches and displays quotes from the API.

## Architecture

```text
             User / Browser
                   |
                   v
             Web Service
             Flask :8000
                   |
                   | HTTP Request
                   | QUOTES_URL
                   v
             Quotes API
             Flask :5000
                   |
                   v
             JSON Response
                   |
                   v
             Web Service
                   |
                   v
          Random Quote Display
```

Both services communicate through a custom Docker bridge network named `infraguard`.

## Technologies Used

- Python
- Flask
- Docker
- Docker Compose
- Docker Bridge Networking
- Git and GitHub

## Project Structure

```text
projectdevops01/
│
├── quotes-api/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── web/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker-compose.yml
└── README.md
```

## Services

### 1. Quotes API

- Runs on port `5000`.
- `GET /quote` returns a quote and author in JSON format.
- `GET /health` checks the API health.

### 2. Web Application

- Runs on port `8000`.
- Fetches quotes from the Quotes API.
- Reads the API endpoint from the `QUOTES_URL` environment variable.
- Displays quotes in a browser.

## Run the Project Using Docker Compose

### Step 1: Clone the repository

```bash
git clone https://github.com/ranusin2802-lab/projectdevops01.git
cd projectdevops01
```

### Step 2: Build and start containers

```bash
docker compose up --build -d
```

### Step 3: Check running containers

```bash
docker compose ps
```

### Step 4: Check Docker network

```bash
docker network ls
docker network inspect infraguard
```

Both containers should be connected to the `infraguard` network.

### Step 5: Access the application

- Web application: http://localhost:8000
- Quotes API: http://localhost:5000/quote
- API health check: http://localhost:5000/health

## Useful Docker Commands

```bash
# View running containers
docker compose ps

# View logs
docker compose logs

# View logs of web service
docker compose logs web

# View logs of API service
docker compose logs quotes-api

# Stop and remove containers
docker compose down

# Rebuild and start services
docker compose up --build -d

# List Docker networks
docker network ls

# Inspect custom network
docker network inspect infraguard
```

## Configuration

The web service uses the following environment variable:

```text
QUOTES_URL=http://quotes-api:5000/quote
```

The hostname `quotes-api` is resolved through Docker's internal DNS because both services share the same Docker network.

## Key Concepts Demonstrated

- Microservices architecture
- Containerization using Docker
- Dockerfiles and image building
- Docker Compose
- Custom bridge networking
- Container-to-container communication
- Environment variables
- Health checks
- Error handling
- Service dependencies

## Author

**Ranu Singh**

GitHub: https://github.com/ranusin2802-lab