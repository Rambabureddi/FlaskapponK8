# Simple Python Kubernetes App

This repository contains a minimal Python Flask application containerized for Kubernetes deployment.

## Files

- `app.py` - simple Flask web app.
- `Dockerfile` - builds the container image.
- `k8s/deployment.yaml` - Kubernetes Deployment manifest.
- `k8s/service.yaml` - Kubernetes Service manifest.
- `.github/workflows/deploy.yaml` - GitHub Actions workflow for build and deploy.

## Deploy with GitHub Actions

1. Create a `KUBE_CONFIG_DATA` secret containing the base64-encoded kubeconfig for your cluster.
2. Push to GitHub and let Actions build and deploy.

The workflow builds the Docker image, pushes it to GitHub Container Registry, and applies the Kubernetes manifests.

The `k8s/deployment.yaml` manifest uses the `IMAGE_NAME` environment variable from the workflow, so no manual image replacement is needed unless you want a custom image path.
