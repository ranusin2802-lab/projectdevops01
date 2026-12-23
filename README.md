# InfraGuard – Microservices Orchestration with Docker Compose

A containerized microservices application built using Python, Flask, Docker, Docker Compose, and PostgreSQL.

This project demonstrates how multiple services communicate, how an application connects to a database, and how persistent storage maintains data even after containers are restarted.

## Architecture

```text
              User / Browser
                    |
                    v
               Web Service
                Flask :8000
                    |
                    | HTTP Request
                    v
                Quotes API
                Flask :5000
                    |
                    v
               PostgreSQL
                Database
                    |
                    v
             Persistent Volume
```

All three services communicate through a custom Docker bridge network named `infraguard`.

## Technologies Used

- Python
- Flask
- Docker
- Docker Compose
- PostgreSQL 16
- Docker Bridge Networking
- Docker Volumes
- Environment Variables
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
├── .env
├── .gitignore
├── docker-compose.yml
└── README.md
```

## Services

### 1. Web Application

- Runs on port `8000`.
- Fetches quotes from the Quotes API.
- Uses the `QUOTES_URL` environment variable.
- Displays quotes in a browser.

### 2. Quotes API

- Runs on port `5000`.
- Built using Python and Flask.
- Connects to PostgreSQL using environment variables.
- Provides endpoints to retrieve and add quotes.
- Includes a health check that verifies database connectivity.

### 3. PostgreSQL Database

- Uses the official PostgreSQL 16 Alpine image.
- Stores quotes in a database table.
- Uses a named Docker volume for persistent storage.
- Includes a health check using `pg_isready`.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check API and database connectivity |
| GET | `/quote` | Retrieve a random quote |
| GET | `/quotes` | Retrieve all stored quotes |
| POST | `/quotes` | Add a new quote |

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

Verify that the `web`, `quotes-api`, and `db` services are running and that the database becomes healthy.

### Step 5: Access the application

- Web application: http://localhost:8000
- Random quote: http://localhost:5000/quote
- All quotes: http://localhost:5000/quotes
- API health check: http://localhost:5000/health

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

# View API logs
docker compose logs quotes-api

# View database logs
docker compose logs db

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
- PostgreSQL database integration
- Docker bridge networking
- Container-to-container communication
- Environment variable configuration
- Health checks and service dependencies
- Persistent storage using Docker volumes
- REST API operations (GET and POST)
- Data persistence across container restarts

## Author

**Ranu Singh**

GitHub: https://github.com/ranusin2802-lab
Week 2 task completed at SkillMe (@SkillMe)! 🚀

My submission for "Week 2 Task" was just approved for the DevOps / CI-CD Virtual Internship.

At SkillMe, interns complete real-world projects week by week and build tamper-proof Proof of Work.

📊 Milestone Highlights:
• Milestone: Week 2 — Week 2 Task
• Status: Submission Approved & Verified ✅
• Total Submissions Approved: 2
• Current Score: 50 pts

🔗 Verified LinkedIn Milestone Post:
👉 https://www.linkedin.com/feed/update/urn:li:activity:7541480303228248064/

🌐 View my live Proof of Work portfolio:
👉 https://www.skill-me-intern.in/portfolio.html?student_id=2671

💼 Want to do the remote DevOps internship too? Apply at SkillMe:
👉 https://www.skill-me-intern.in/internships/devops?utm_source=linkedin&utm_medium=student_post&utm_campaign=milestone

Follow SkillMe on LinkedIn: https://www.linkedin.com/company/skill-me-intern/

#SkillMe #ProofOfWork #DevOps #SoftwareEngineering #TechInternship
