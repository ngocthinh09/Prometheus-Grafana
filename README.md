# MLOps Monitoring with Prometheus and Grafana

This project demonstrates how to set up a comprehensive monitoring system for a Machine Learning service (Iris Model) using Prometheus for data collection and Grafana for visualization.

## 🚀 Key Features
- **ML Service**: A FastAPI application serving predictions for the Iris flower classification.
- **Metrics Tracking**: Monitor request counts, latency, and data drift.
- **Auto-Provisioning**: Automatically connects Prometheus as a datasource for Grafana.
- **Alerting**: Pre-configured alerting rules for system errors and high latency.

## 🏗 Project Structure
- `server/`: Contains the API source code (FastAPI) and Dockerfile.
- `model/`: Contains the trained Iris model and prediction logic.
- `monitoring/`: Contains configuration files for Prometheus, Grafana, and Alertmanager.
- `scripts/`: Contains the `load_test.py` script for simulating realistic traffic.

## 🛠 Prerequisites
- Docker & Docker Compose.
- Python 3.9+ (if running the load test script outside of Docker).

## 🏃 Getting Started

### Step 1: Start the system with Docker
Open a terminal in the project's root directory and run:
```bash
docker compose up -d --build
```

### Step 2: Run the Traffic Simulation Script (Load Test)
To see data flowing into the charts, run the traffic generator script:
```bash
pip install requests
python scripts/load_test.py
```
*The script will cycle through several scenarios: Normal, High Load, Data Drift, and Error Storm.*

## 📊 Accessing Services
- **ML Service API**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Prometheus UI**: [http://localhost:9090/targets](http://localhost:9090/targets)
- **Grafana Dashboard**: [http://localhost:3000](http://localhost:3000)
  - **User**: `admin`
  - **Password**: `admin`

## 📈 Monitored Metrics
1. `inference_requests_total`: Total number of inference requests (Labels: method, endpoint, status).
2. `inference_duration_seconds`: Model inference processing time (Histogram).
3. `prediction_output_total`: Statistics of prediction results to detect Drift (Label: class).
4. `model_loaded`: Model memory load status.

## ⚠️ Alerting Configuration
Alerting rules are defined in `monitoring/rules.yml`:
- **HighErrorRate**: Alerts when the system error rate exceeds 10% within 1 minute.
- **HighLatency**: Alerts when 95% of requests (P95) respond slower than 0.5s.

## 💾 Persistence Note
To prevent losing your custom Grafana dashboards when deleting containers, ensure you have configured a **Docker Volume** for Grafana storage in your `docker-compose.yml` file.
