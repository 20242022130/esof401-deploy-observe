# ESOF401 – Deploy and Observe a Small Application

**Student:** Fatima Abdullahi Sulaiman  
**Student ID:** 20242022130  
**Course:** ESOF401 – Software Deployment and Maintenance  
**Academic Year:** 2026–2027

## 1. Project Overview

This project demonstrates the deployment and monitoring of a Flask-based To-Do API. It uses Docker for containerisation, GitHub Actions for automated testing, and Prometheus and Grafana for monitoring.

## 2. Technologies Used

- Python and Flask – REST API
- Docker and Docker Compose – containerisation
- GitHub Actions – continuous integration
- Prometheus – metrics collection
- Grafana – monitoring dashboard
- Pytest – automated testing

## 3. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Application health check |
| GET | `/todos` | Retrieve all to-do items |
| POST | `/todos` | Create a to-do item |
| GET | `/slow` | Simulate a slow response |
| GET | `/fail` | Generate an intentional error |
| GET | `/metrics` | Expose Prometheus metrics |

## 4. Run the Project with Docker

Make sure Docker Desktop is running.

```bash
git clone https://github.com/20242022130/esof401-deploy-observe.git
cd esof401-deploy-observe
docker compose up --build -d
```

## 5. Access the Services

- API health check: http://localhost:5001/health
- Prometheus: http://localhost:9090
- Prometheus targets: http://localhost:9090/targets
- Grafana: http://localhost:3000

Grafana's default local login is `admin` / `admin`. Change the password when prompted.

## 6. Run Automated Tests

Install the dependencies and run the tests:

```bash
python3 -m pip install -r requirements.txt
python3 -m pytest -v
```

## 7. Monitoring

Prometheus scrapes application metrics from the `/metrics` endpoint every five seconds.

The Grafana dashboard displays:

- HTTP request rate by endpoint
- 95th percentile response time
- HTTP 5xx error rate

## 8. Stop the Services

```bash
docker compose down
```

## 9. GitHub Repository

https://github.com/20242022130/esof401-deploy-observe
