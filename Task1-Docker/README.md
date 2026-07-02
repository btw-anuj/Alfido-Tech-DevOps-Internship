# Dockerized Flask Web Application

## 📌 Project Overview

This project was completed as **Task 1** of the **Alfido Tech DevOps Internship**.

The objective of this task is to containerize a Python Flask web application using Docker and Docker Compose. The application also includes a health check endpoint to verify that the service is running correctly.

---

## 🎯 Objective

- Create a Python Flask web application.
- Containerize the application using Docker.
- Manage the application using Docker Compose.
- Implement a health check endpoint.
- Run the application inside a Docker container.

---

## 🛠️ Technologies Used

- Ubuntu (WSL)
- Python 3
- Flask
- Docker
- Docker Compose
- Git
- GitHub

---

## 📁 Project Structure

```
Task1-Docker/
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── screenshots/
└── README.md
```

---

## 🚀 How to Run

### Clone the repository

```bash
git clone https://github.com/btw-anuj/Alfido-Tech-DevOps-Internship.git
```

### Go to the project folder

```bash
cd Alfido-Tech-DevOps-Internship/Task1-Docker
```

### Build and start the container

```bash
docker compose up --build -d
```

### Verify the container

```bash
docker compose ps
```

---

## 🌐 Application URLs

Home Page

```
http://localhost:5000
```

Health Endpoint

```
http://localhost:5000/health
```

---

## 📷 Screenshots

Screenshots are available in the `screenshots` folder.

- Project Structure
- Docker Build
- Docker Compose
- Running Container
- Docker Logs
- Application Output
- Health Endpoint

---

## 📦 Docker Commands Used

```bash
docker build -t task1-flask-app .

docker compose up -d

docker compose ps

docker ps

docker compose logs
```

---

## ✅ Outcome

- Successfully containerized a Flask web application.
- Built and deployed the application using Docker.
- Verified container health using a health endpoint.
- Managed the application using Docker Compose.

---

## 👨‍💻 Author

**Anuj Singh**

B.Tech Computer Science & Engineering

Graphic Era Hill University

GitHub: https://github.com/btw-anuj
