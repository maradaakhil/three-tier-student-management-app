# Three-Tier Student Management Application

## Project Overview

Developed a three-tier web application using Docker Compose, Python Flask, Nginx, and MySQL.

The application allows users to add and view student records through a web interface.

## Architecture

The application consists of three layers:

1. **Presentation Layer:** HTML and Nginx provide the user interface.
2. **Application Layer:** Python Flask processes requests and communicates with the database.
3. **Database Layer:** MySQL stores student information.

## Technologies Used

- Python
- Flask
- HTML
- Nginx
- MySQL
- Docker
- Docker Compose
- Ubuntu
- Git and GitHub

## Features

- Add student records.
- Retrieve student records.
- REST API integration.
- Containerized frontend, backend, and database.
- Persistent database storage using Docker volumes.

## Run the Application

```bash
docker compose up --build -d
```

Open:

http://localhost:8080

## Verify Containers

```bash
docker compose ps
```

## Stop the Application

```bash
docker compose down
```

## Learning Outcomes

- Understanding three-tier architecture.
- Connecting frontend, backend, and database.
- Building and running multiple Docker containers.
- Using Docker Compose.
- Configuring Nginx as a reverse proxy.
- Managing persistent database storage.
