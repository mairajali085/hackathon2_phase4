# Quickstart Guide: Cloud Native Todo Chatbot on Kubernetes

## Overview
This guide provides step-by-step instructions to deploy the Todo Chatbot application on a local Kubernetes cluster using Minikube and Helm.

## Prerequisites
- Docker Desktop with Gordon (Docker AI Agent) enabled
- Minikube installed and configured
- Helm 3 installed
- kubectl installed
- kubectl-ai and kagent installed (for AI-assisted operations)
- An OpenAI/Anthropic/Gemini API key configured for AI tools

## Step-by-Step Deployment

### 1. Start Minikube
```bash
minikube start --memory=4096 --cpus=2
```

### 2. Enable Minikube Docker Environment (for local image building)
```bash
eval $(minikube docker-env)
```

### 3. Containerize Applications
Use Gordon (Docker AI Agent) to generate Dockerfiles and build images:

For the backend:
```bash
# Navigate to backend directory
cd backend
docker ai "generate Dockerfile for Python FastAPI application"
docker build -t todo-backend:latest .
```

For the frontend:
```bash
# Navigate to frontend directory
cd frontend  # or wherever frontend code resides
docker ai "generate Dockerfile for React Vite application"
docker build -t todo-frontend:latest .
```

### 4. Create Helm Chart
```bash
helm create todo-chatbot
```

### 5. Customize Helm Chart
Edit the generated Helm chart files to match your application:
- Update `Chart.yaml` with appropriate version and description
- Modify `values.yaml` with your image names and configurations
- Replace default templates with proper deployments and services for your frontend and backend

### 6. Install the Helm Chart
```bash
helm install todo-chatbot ./todo-chatbot
```

### 7. Verify Deployment
```bash
kubectl get pods
kubectl get services
minikube service todo-chatbot-frontend --url  # Get frontend URL
```

### 8. Access the Application
Open the frontend URL in your browser:
```bash
minikube service todo-chatbot-frontend
```

## AI-Assisted Operations Examples
Once deployed, you can use AI tools for common operations:

Using kubectl-ai:
```bash
kubectl-ai "show me the status of all pods in the default namespace"
kubectl-ai "scale the todo-backend deployment to 3 replicas"
kubectl-ai "describe why my todo-frontend pod is in CrashLoopBackOff"
```

Using kagent:
```bash
kagent "analyze the cluster health"
kagent "suggest resource limits for todo-frontend and todo-backend"
kagent "optimize pod scheduling"
```

## Troubleshooting
- If images don't pull, ensure you're using the correct image names in your Helm chart
- If services aren't accessible, check that the ports match your application configuration
- If using Gordon fails, fall back to standard Docker commands with AI-generated Dockerfiles