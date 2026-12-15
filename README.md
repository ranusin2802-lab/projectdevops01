Quotes Microservices App

A simple two-service Docker project built with Python and Flask:
• quotes-api: Backend API that serves random quotes (GET /quote) and a health check (GET /health).
• web: Frontend web page that fetches quotes from quotes-api using the QUOTES_URL environment variable.

Project Structure

Show Code
Download diagram SVG

How to Build and Run


1. Create a Docker Network

Create a shared network so the containers can find each other by name:
bash
docker network create infraguard
Use code with caution.

2. Build Both Images

bash
docker build -t quotes-api ./quotes-api
docker build -t web ./web
Use code with caution.

3. Run Both Containers

Start the backend API container:
bash
docker run -d --name quotes-api --network infraguard -p 5000:5000 quotes-api
Use code with caution.
Start the frontend web container and pass the API URL via an environment variable:
bash
docker run -d --name web --network infraguard -p 8000:8000 -e QUOTES_URL=http://quotes-api:5000/quote web
Use code with caution.

Test in Your Browser

• Web App: http://127.0.0.1:8000
• API Health Check: http://127.0.0.1:5000/health
• API Random Quote: http://127.0.0.1:5000/quote

Stop and Clean Up

bash
docker rm -f web quotes-api
docker network rm infraguard
Use code with caution.