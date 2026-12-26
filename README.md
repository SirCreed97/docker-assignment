# Love Calculator Docker Assignment

Flask app that calculates love percentage and saves history.
Runs with Docker Compose: web service + redis service.

## How to Run
docker compose up --build
Open http://localhost:5000

## Docker Used
- Dockerfile builds web image
- Volume love-data:/app/data for history
- Network love-network between web and redis
- Port 5000:5000

## Screenshots
![App](screenshots/app-running.png)
![Compose](screenshots/docker-compose.png)
![Images](screenshots/docker-images.png)
![Volume](screenshots/volume-network.png)

## Docker Hub
https://hub.docker.com/r/realcreed/love-calculator
