# Microservices Recommender System

A microservices-based demo recommender system with feedback collection, user simulation, and monitoring using **Prometheus** and **Grafana**.  
Each service runs independently with its own Docker container and can be deployed to Kubernetes.

---

## Overview

This project demonstrates:
- A **Recommender Service** that provides item recommendations.
- A **Feedback Collector Service** that stores user feedback and computes evaluation metrics (e.g., RMSE).
- A **User Simulator** that generates synthetic user traffic.
- A monitoring stack with **Prometheus** + **Grafana**.

---

## Architecture

```
User Simulator ---> Recommender ---> Feedback Collector ---> Prometheus ---> Grafana
```

- **Recommender**: estimates ratings, serves Top-N results.  
- **Feedback Collector**: collects true vs predicted ratings, computes RMSE.  
- **User Simulator**: sends synthetic requests and feedback.  
- **Prometheus + Grafana**: monitoring and visualization.  

---

## Services

### 1. Recommender (`recommender.py`)
- Loads historical rating data.
- Provides endpoints:
  - `GET /recommend?itemid=<id>` → return estimated rating
  - `GET /topn` → return top-N items
  - `GET /metrics` → Prometheus metrics
- Runs on **port 5001**.

### 2. Feedback Collector (`feedback_collector.py`)
- Collects user ratings vs predicted ratings.
- Computes RMSE and unique user count.
- Provides endpoints:
  - `POST /feedback` → submit feedback
  - `GET /metrics` → Prometheus metrics
- Runs on **port 5002**.

### 3. User Simulator (`user_simulator.py`)
- Reads user-item interactions from a dataset (CSV).
- Sends requests to Recommender, posts feedback to Feedback Collector.
- Simulates continuous traffic with threading.

---

## 📦 Deployment

### Run with Docker

Each service has its own `Dockerfile`.

**Recommender:**
```bash
cd recommender
docker build -t recommender-service .
docker run -p 5001:5001 recommender-service
```

**Feedback Collector:**
```bash
cd feedback_collector
docker build -t feedback-collector-service .
docker run -p 5002:5002 feedback-collector-service
```

**User Simulator:**
```bash
cd user_simulator
docker build -t user-simulator-service .
docker run user-simulator-service
```

---

### Run with Kubernetes

All manifests are in `kubernetes/`:

- `recommender-deployment.yaml`
- `feedback-collector-deployment.yaml`
- `user-simulator-deployment.yaml`
- `prometheus-deployment.yaml` + `prometheus-configmap.yaml`
- `grafana-deployment.yaml`

Deploy everything:

```bash
kubectl apply -f kubernetes/
```

---

## Monitoring

- **Prometheus** scrapes `/metrics` endpoints of recommender and feedback collector.  
- **Grafana** visualizes:
  - Request counts
  - Top-N item counts
  - Feedback RMSE
  - Unique user coverage