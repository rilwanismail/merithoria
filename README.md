Merithoria – Online Tutoring Platform

1. Application Overview

Merithoria is a simple Flask-based online tutoring platform that allows students to register for tutoring classes.

Students can provide their full name, email address, phone number, preferred subject, and educational level.

The application uses Python Flask for its backend and SQLite for database storage.

2. Technologies Used

Python 3.12

Flask

SQLite

Docker

Docker Compose

HTML and CSS

3. Project Structure

merithoria/
├── app.py
├── requirements.txt
├── Dockerfile
├── compose.yml
├── README.md
├── templates/
├── static/
└── screenshots/

4. Building the Docker Image

Build the application image using:

docker build -t merithoria:v1 .

5. Running the Application with Docker Compose

Start the application:

docker compose up -d

Check the running containers:

docker compose ps

Access the application through:

http://localhost:8080

Stop and remove the application container and network:

docker compose down

6. Docker Volume and Persistent Storage

Merithoria uses a named Docker volume called merithoria_data to persist its SQLite database.

The volume is mounted inside the container at:

/app/data

The database file is stored at:

/app/data/students.db

The DATABASE_PATH environment variable tells the Flask application where to store the database.

This ensures that student registration data remains available even when the application container is removed and recreated.

The volume can be inspected using:

docker volume inspect merithoria_merithoria_data

7. Docker Networking

Docker Compose automatically creates a bridge network called:

merithoria_default

The Flask container is connected to this network.

The network allows containers belonging to the same Compose project to communicate with one another.

The application currently uses SQLite, so it does not require a separate database container.

Inspect the network using:

docker network inspect merithoria_default

8. Docker Hub Repository

Docker Hub Repository URL: https://hub.docker.com/repository/docker/rilwanabiodun/tsassignment/general
