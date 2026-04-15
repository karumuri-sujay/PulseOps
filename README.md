# PulseOps

A portfolio-grade end-to-end DevOps project that demonstrates the full software delivery lifecycle — from infrastructure provisioning to deployment, monitoring, and security.

> Stack: Python API · Docker · Terraform · Kubernetes · GitHub Actions

---

## Project Goal

Deploy a containerised microservice application on Kubernetes, provisioned with Terraform, automated via CI/CD, and observed with a full monitoring stack.

---

## Subtasks

### Phase 1 — Application

- [X] 1.1 Build a simple REST API (Python/FastAPI) with `/health`, `/ready`, `/metrics`, and task CRUD endpoints
- [X] 1.2 Write unit tests for the API (health + tasks)
- [ ] 1.3 Add a basic frontend (optional HTML dashboard or React app)

### Phase 2 — Containerization

- [ ] 2.1 Write a multi-stage `Dockerfile` for the API
- [ ] 2.2 Create a `docker-compose.yml` for local development
- [ ] 2.3 Push image to Docker Hub or AWS ECR

### Phase 3 — Infrastructure as Code (Terraform)

- [ ] 3.1 Provision a VPC, subnets, and security groups on AWS
- [ ] 3.2 Set up an EKS (Kubernetes) cluster
- [ ] 3.3 Configure remote state backend (S3 + DynamoDB lock)
- [ ] 3.4 Create separate workspaces for `dev` and `prod`

### Phase 4 — Kubernetes Deployment

- [ ] 4.1 Write Kubernetes manifests (Deployment, Service, Ingress, ConfigMap, Secret)
- [ ] 4.2 Package manifests into a Helm chart
- [ ] 4.3 Configure Horizontal Pod Autoscaler (HPA)
- [ ] 4.4 Set resource requests and limits

### Phase 5 — CI/CD Pipeline (GitHub Actions)

- [ ] 5.1 Lint and test on every pull request
- [ ] 5.2 Build and push Docker image on merge to `main`
- [ ] 5.3 Run Terraform plan on PR, apply on merge
- [ ] 5.4 Deploy to Kubernetes using Helm on successful build
- [ ] 5.5 Implement rollback on failed deployment

### Phase 6 — Observability (optional)

- [ ] 6.1 Deploy Prometheus and Grafana via Helm into the cluster
- [ ] 6.2 Expose app metrics via `/metrics` endpoint
- [ ] 6.3 Build a Grafana dashboard (request rate, error rate, latency)
- [ ] 6.4 Configure Alertmanager with email/Slack alerts

### Phase 7 — Security (DevSecOps)

- [ ] 7.1 Add Trivy container image scanning to the CI pipeline
- [ ] 7.2 Add secret scanning (Gitleaks or GitHub secret scanning)
- [ ] 7.3 Run SAST with SonarQube or CodeQL
- [ ] 7.4 Use HashiCorp Vault (or AWS Secrets Manager) for secrets injection

### Phase 8 — Documentation & Portfolio Polish

- [ ] 8.1 Write architecture diagram (draw.io or diagrams.net)
- [ ] 8.2 Document runbook: how to deploy, rollback, and scale
- [ ] 8.3 Add project walkthrough / demo video link
- [ ] 8.4 Publish write-up on LinkedIn or a blog

---

## Architecture Overview

```
GitHub (source) 
   │
   ▼
GitHub Actions (CI/CD)
   ├── Test → Lint → Scan (Trivy, Gitleaks)
   ├── Terraform Apply (AWS infra)
   └── Helm Deploy (EKS)
              │
              ▼
         AWS EKS Cluster
         ├── PulseOps API (pods)
         ├── Prometheus
         └── Grafana
```

---

## Folder Structure (planned)

```
devops_project/
├── app/                  # FastAPI application + tests
├── docker/               # Dockerfile, docker-compose.yml
├── terraform/            # IaC for AWS (VPC, EKS)
├── k8s/                  # Raw Kubernetes manifests
├── helm/                 # Helm chart for the app
├── .github/workflows/    # GitHub Actions pipelines
├── monitoring/           # Prometheus rules, Grafana dashboards
└── README.md
```

---

## Status

| Phase                 | Status                                        |
| --------------------- | --------------------------------------------- |
| 1 — Application      | In progress (1.3 optional frontend remaining) |
| 2 — Containerization | Not started                                   |
| 3 — Terraform        | Not started                                   |
| 4 — Kubernetes       | Not started                                   |
| 5 — CI/CD            | Not started                                   |
| 6 — Observability    | Not started                                   |
| 7 — Security         | Not started                                   |
| 8 — Documentation    | Not started                                   |
