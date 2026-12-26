# DevOps Task – Application Repository

A small frontend + backend app, built and shipped by GitHub Actions.
Full environment setup guide: [devops-infra](https://github.com/Luchhen/devops-infra).

## Files in this repo

| File | What it is |
| --- | --- |
| `backend/app.py` | Python Flask API: `/api/hello` (message, env, version, pod), `/health` (health check), `/metrics` (request count for Prometheus). Logs go to the console and to `/var/log/app/app.log` |
| `backend/requirements.txt` | Python libraries with fixed versions (Flask, gunicorn, prometheus-client) |
| `backend/Dockerfile` | Builds the backend image: Python slim base, runs as non-root user, starts gunicorn on port 5000 |
| `frontend/index.html` | Web page that calls `/api/hello` and shows the result |
| `frontend/default.conf.template` | nginx config: shows the page and sends `/api/` to the backend |
| `frontend/Dockerfile` | Builds the frontend image: unprivileged nginx on port 8080 |
| `.github/workflows/ci-cd.yml` | CI/CD pipeline: picks staging or production from the branch, builds and pushes both images to Docker Hub, updates the image tag in the GitOps repo |
| `docker-compose.yml` | Runs both containers locally for a quick test |
| `.gitignore` | Files git must not commit (Python cache, `.env`) |

## Run locally

```bash
docker compose up --build -d
curl -s localhost:8080/api/hello
```
Open http://localhost:8080

## CI/CD

| Branch | Environment |
| --- | --- |
| `develop` or `staging` | staging |
| `main` or `prod` | production |

Both GitHub Environments use the same names:

| Name | Type | Value |
| --- | --- | --- |
| `DOCKERHUB_USERNAME` | variable | Docker Hub account |
| `GITOPS_REPO` | variable | `Luchhen/devops-gitops` |
| `DOCKERHUB_TOKEN` | secret | Docker Hub access token |
| `GITOPS_DEPLOY_KEY` | secret | SSH key with write access to the GitOps repo |
