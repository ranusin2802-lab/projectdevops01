# InfraGuard – Microservices Orchestration with Docker Compose

A containerized microservices application built using Python, Flask, Docker, Docker Compose, Nginx, and PostgreSQL.

This project demonstrates microservices communication, database integration, persistent storage, reverse proxy routing, and service failure handling.

## Architecture

```text
                  User / Browser
                        |
                        v
                  Nginx Gateway
                    Port 8080
                        |
              ---------------------
              |                   |
              v                   v
         Web Service          Quotes API
         Flask :8000          Flask :5000
                                  |
                                  v
                             PostgreSQL
                              Database
                                  |
                                  v
                           Persistent Volume
```

Nginx acts as the single public entry point for the application. It routes incoming requests to the appropriate service through the custom Docker bridge network named `infraguard`.

## Technologies Used

- Python
- Flask
- Docker
- Docker Compose
- Nginx (Reverse Proxy)
- PostgreSQL 16
- Docker Bridge Networking
- Docker Volumes
- Environment Variables
- Health Checks
- Git and GitHub

## Project Structure

```text
projectdevops01/
│
├── nginx/
│   └── nginx.conf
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
├── .env
├── .gitignore
├── docker-compose.yml
└── README.md
```

## Services

### 1. Nginx Gateway

- Uses the official Nginx Alpine image.
- Runs on container port `80`, exposed through host port `8080`.
- Acts as a reverse proxy for the frontend and backend.
- Routes `/` requests to the Web service.
- Routes `/api/` requests to the Quotes API.
- Handles upstream errors (502, 503, and 504) with a friendly service-unavailable response.

### 2. Web Application

- Built using Python and Flask.
- Runs internally on port `8000`.
- Fetches quotes from the Quotes API.
- Uses the `QUOTES_URL` environment variable.
- Displays quotes in a browser.

### 3. Quotes API

- Built using Python and Flask.
- Runs internally on port `5000`.
- Connects to PostgreSQL using environment variables.
- Provides endpoints to retrieve and add quotes.
- Includes a health check that verifies database connectivity.

### 4. PostgreSQL Database

- Uses the official PostgreSQL 16 Alpine image.
- Stores quotes in a database table.
- Uses a named Docker volume for persistent storage.
- Includes a health check using `pg_isready`.

## Nginx Routing

| Incoming URL | Destination |
|---|---|
| `/` | Web service (`web:8000`) |
| `/api/` | Quotes API (`quotes-api:5000/quote`) |

Users access the application through a single address:

**http://localhost:8080**

The frontend and backend do not expose individual host ports.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check API and database connectivity |
| GET | `/quote` | Retrieve a random quote |
| GET | `/quotes` | Retrieve all stored quotes |
| POST | `/quotes` | Add a new quote |

The API endpoints are available internally to other Docker services. The public Nginx route `/api/` forwards to the `/quote` endpoint.

### Example POST Request

```json
{
  "quote": "Learning never stops.",
  "author": "Ranu"
}
```

## Run the Project Using Docker Compose

### Step 1: Clone the repository

```bash
git clone https://github.com/ranusin2802-lab/projectdevops01.git
cd projectdevops01
```

### Step 2: Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=db
DB_NAME=quotesdb
DB_USER=quotesuser
DB_PASSWORD=quotespass
```

Use your own local development credentials if you change these values.

**Important:** Never commit your actual `.env` file or production credentials to GitHub.

### Step 3: Build and start containers

```bash
docker compose up --build -d
```

### Step 4: Check running services

```bash
docker compose ps
```

Verify that all four services are running:

- nginx
- web
- quotes-api
- db

The Quotes API and PostgreSQL should report healthy status.

### Step 5: Access the application

- Frontend: http://localhost:8080/
- Backend API through Nginx: http://localhost:8080/api/

## Service Failure Handling and Recovery

Nginx provides graceful error handling when an upstream service becomes unavailable.

### Failure Testing

Stop the Quotes API:

```bash
docker compose stop quotes-api
```

Test the API through Nginx:

```bash
curl -i http://localhost:8080/api/
```

Expected result: HTTP 503 Service Unavailable with a friendly error message.

The frontend remains accessible because it is running independently.

### Service Recovery

Restart the Quotes API:

```bash
docker compose start quotes-api
```

Check service status:

```bash
docker compose ps
```

Test the API again:

```bash
curl -i http://localhost:8080/api/
```

Expected result: HTTP 200 with a JSON quote response.

This demonstrates service recovery without restarting the entire application.

## Database Persistence

PostgreSQL uses a named Docker volume called `postgres-data`.

This ensures that database records remain available even after containers are stopped and recreated.

To stop the containers:

```bash
docker compose down
```

To start them again:

```bash
docker compose up -d --build
```

The database records remain stored in the volume.

**Note:** Avoid `docker compose down -v` when you want to preserve database data, because it removes the named volume.

## Useful Docker Commands

```bash
# Check running services
docker compose ps

# View all service logs
docker compose logs

# View Nginx logs
docker compose logs nginx

# View API logs
docker compose logs quotes-api

# View database logs
docker compose logs db

# Test Nginx configuration
docker compose run --rm --no-deps nginx nginx -t

# Stop a particular service
docker compose stop quotes-api

# Restart a particular service
docker compose start quotes-api

# Stop containers
docker compose down

# Rebuild and start services
docker compose up --build -d

# List Docker networks
docker network ls

# Inspect custom network
docker network inspect infraguard

# List Docker volumes
docker volume ls
```

## Key Concepts Demonstrated

- Microservices architecture
- Containerization using Docker
- Docker Compose orchestration
- Nginx reverse proxy and gateway routing
- Single entry point for multiple services
- PostgreSQL database integration
- Docker bridge networking
- Container-to-container communication
- Environment variable configuration
- Health checks and service dependencies
- Persistent storage using Docker volumes
- REST API operations (GET and POST)
- Graceful error handling
- Service failure testing
- Service recovery and availability

## Author

**Ranu Singh**
GitHub: https://github.com/ranusin2802-lab