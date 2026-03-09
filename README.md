# Automated Rollback System
### Disclaimer: This is a demo/learning project built on a smaller, production-style setup. It is not an actual production system. The goal is to simulate how automated rollbacks work in a real-world Kubernetes environment.

## Overview

This project demonstrates an **Automated Rollback System** using a **canary deployment strategy** on Kubernetes with monitoring via Prometheus. 

The purpose of this project is to showcase how modern production systems handle application failures, traffic routing, and automatic rollback when something goes wrong. It is a **small-scale demo**, not a full production system, but the architecture and methodology mimic real-world scenarios.

![canary_deployment](https://github.com/user-attachments/assets/c1915baa-0785-4816-88c3-879d7e2d82a6)

### Why This Project Matters

In real-world production systems:

- Rolling out a new version of an application carries risk.  
- A small bug can impact a large number of users.  
- Automatically detecting failures and rolling back ensures **high availability** and **minimal downtime**.  

This project shows how to:

1. Deploy multiple versions of an app using **canary deployment**.  
2. Monitor application health with **Prometheus**.  
3. Automatically rollback a failing version using a **Python controller script**.  

---

## Project Structure
                ┌──────────────┐
                │    Users     │
                └──────┬───────┘
                       │
                ┌──────▼───────┐
                │ K8s Service  │
                └──────┬───────┘
                       │
               Traffic Split
              ┌────────┴────────┐
              │                 │
        90% Traffic        10% Traffic
              │                 │
       ┌──────▼──────┐   ┌──────▼──────┐
       │ App v1 Pods │   │ App v2 Pods │
       │ (Stable)    │   │ (Canary)    │
       └──────┬──────┘   └──────┬──────┘
              │                 │
              └──────┬──────────┘
                     │
              Metrics Endpoint
                     │
               Prometheus
                     │
            Rollback Controller
                     │
           kubectl rollout undo


---

## Prerequisites

Make sure you have installed:

- [Docker](https://www.docker.com/get-started)  
- [Minikube](https://minikube.sigs.k8s.io/docs/start/)  
- [kubectl](https://kubernetes.io/docs/tasks/tools/)  
- Python 3.10+ (with `requests` library)  

---

## Step 1 — Clone the Repo and Start Building

```powershell
git clone https://github.com/Shubham3062/Automated-Rollback-System.git
```

---

## Step 2 — Check locally if both the applications are perfectly working or not

```powershell
   cd app/v1 \ python app.py  - For V1 (stable)
```
```
   cd app/v2 \ python app.py  - For V2 (faulty)
```
---

## Step 3 — Now Dockerize the application

```powershell
   minikube start --driver=docker (To start the Kubernetes cluster)
```
```   
   kubectl get nodes (Verify the cluster)
```
```   
   docker build -t hello-app:v1 -f docker/Dockerfile app/v1 (To make a docker image of V1 app)
```
```   
   docker build -t hello-app:v2 -f docker/Dockerfile app/v2 (To make a docker image of V2 faulty app)
```
---

## Step 4 — Verify the Docker Images

```powershell
docker images
```

---
## Step 5 — Deploy to K8s (minikube)

```powershell
   kubectl apply -f k8s/deployment-v1.yaml - For app v1
```
```
   kubectl apply -f k8s/deployment-v2.yaml - For faulty app V2
```
```
   kubectl apply -f k8s/service.yaml - For the traffic flow
```
```
   kubectl get deployments - For verifying the deployment
```
---
## Step 6 — Verify the services, it should be divert the traffic in 9:1 ratio.

```powershell
minikube service hello-service
```

---

Now, untill we've successfully made simple demo applications, dockerize these and made images on K8s container using minikube and now we can do access both of the application. We've used *Canary Deployment Strategy* for the deployment of the service.

---
## Step 7 — Deploy Prometheus for the monitoring.

```powershell
kubectl apply -f monitoring/prometheus.yaml
```

---
## Step 8 — To access Prometheus dashboard.

```powershell
minikube service prometheus-service (Please use different tab of the terminal)
```

---

See the metrics that prometheus is scraping from the service that we've deployed on K8s cluster. One can see the different metrics such as HTTP request count, Error rate, CPU utilization etc in a good graphical representation.

Now, We can see the requests are handled in a ~9:1 ratio and if we check total count of HTTP requests then we see that the V2 app (Faulty app) is getting a few requests and it gives *Internal Server Error (500)* as per our faulty application's workflow. 

Now , This is not a good scenario for the organisation to still forwarding traffic towards faulty application so they need to rollback those requests to the previous stabled version and this poject is doing the same thing using python rollback script. This script will see the prometheus metrics and if that found error_rate > 5% then it will automatically gets triggered and system will shut-down that faulty pod and divert traffic again at the previous stable pod.

---

## Step 9 — Run the Automated Rollback Controller.

```powershell
python rollback-controller/rollback.py
```

Run load tests or increase requests to v2 (to generate errors).

Watch rollback.py automatically scale down v2 → 0.

## Notes

 - This is a demo project. In real production, you’d use tools like Argo Rollouts, Flagger, Istio for advanced rollouts and metrics-based rollback.

 - Prometheus scrape intervals and error detection are simplified for demo purposes.

 - The project demonstrates the *methodology and architecture*, not large-scale production readiness.

## What You Learn From This Project

 - Dockerizing Python applications

 - Deploying multiple versions on Kubernetes

 - Canary deployment strategy

 - Prometheus monitoring basics

 - Writing a Python controller for automated rollback

 - Observing real-time traffic and metrics

## If you've learned from this project, give it a STAR. Feel free to reach out to me if you've any query.

# Connect on [LinkedIn](https://www.linkedin.com/in/shubhamshah30/) for more such content!
