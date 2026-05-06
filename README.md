# Ping-Pong Microservices on Kubernetes (Kind)

Two small Python services communicate over Kubernetes internal DNS:

- `service-a` calls `service-b` at `http://service-b:5001/pong`
- `service-b` increments a Redis counter and returns `pong`
- Redis uses a PVC so data survives pod restarts

## Project Structure

- `service-a/` Flask app that sends ping
- `service-b/` Flask app that receives ping and updates Redis
- `k8s/` Kubernetes manifests
- `.github/workflows/ci.yml` GitHub Actions image build pipeline

## 1) Run Locally with Kind

Prerequisites:

- Docker
- Kind
- kubectl

Create cluster:

```bash
kind create cluster --name ping-pong
```

Build Docker images:

```bash
docker build -t service-a:local ./service-a
docker build -t service-b:local ./service-b
```

Load images into Kind:

```bash
kind load docker-image service-a:local --name ping-pong
kind load docker-image service-b:local --name ping-pong
```

Deploy resources:

```bash
kubectl apply -f k8s/redis.yaml
kubectl apply -f k8s/service-b.yaml
kubectl apply -f k8s/service-a.yaml
```

Check pods:

```bash
kubectl get pods
kubectl get svc
```

## 2) Test Ping -> Pong

Use port-forward:

```bash
kubectl port-forward service/service-a 5000:5000
```

In another terminal:

```bash
curl http://localhost:5000/ping
```

Example response:

```json
{
  "message": "ping -> pong",
  "service": "service-a",
  "service_b_response": {
    "counter": 1,
    "message": "pong",
    "service": "service-b"
  }
}
```

Run multiple times and the Redis `counter` increases.

## 3) Prove Redis Persistence

Delete Redis pod:

```bash
kubectl delete pod -l app=redis
```

Call `/ping` again after Redis restarts. The counter should continue, not reset.

## 4) CI/CD Pipeline

GitHub Actions workflow:

- Triggers on push and pull requests
- Builds Docker images for `service-a` and `service-b`

File: `.github/workflows/ci.yml`

## 5) Assignment Concepts Covered

- Kubernetes service discovery via internal DNS (`service-b`)
- Stateless app pattern (`service-a`, `service-b`)
- Stateful app pattern with PVC (`redis`)
- Containerization and automated image builds with GitHub Actions
