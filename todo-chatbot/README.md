# Todo Chatbot Helm Chart

This Helm chart deploys the Todo Chatbot application to Kubernetes, consisting of a frontend (React/Next.js) and backend (Python/FastAPI) service.

## Chart Structure

- `templates/` - Kubernetes resource templates
  - `deployment-backend.yaml` - Backend service deployment
  - `deployment-frontend.yaml` - Frontend service deployment
  - `service-backend.yaml` - Backend service definition
  - `service-frontend.yaml` - Frontend service definition
  - `configmap.yaml` - Application configuration
- `Chart.yaml` - Chart metadata
- `values.yaml` - Default configuration values

## Prerequisites

- Kubernetes 1.19+
- Helm 3+

## Installing the Chart

To install the chart with the release name `todo-chatbot`:

```bash
helm install todo-chatbot ./todo-chatbot
```

## Configuration

The following table lists the configurable parameters of the todo-chatbot chart and their default values.

### Backend Configuration

| Parameter | Description | Default |
|-----------|-------------|---------|
| `backend.replicaCount` | Number of backend pods | `1` |
| `backend.image.repository` | Backend image repository | `todo-backend` |
| `backend.image.tag` | Backend image tag | `latest` |
| `backend.image.pullPolicy` | Backend image pull policy | `IfNotPresent` |
| `backend.service.type` | Backend service type | `ClusterIP` |
| `backend.service.port` | Backend service port | `8000` |
| `backend.resources` | CPU/Memory resource requests/limits | `{}` |

### Frontend Configuration

| Parameter | Description | Default |
|-----------|-------------|---------|
| `frontend.replicaCount` | Number of frontend pods | `1` |
| `frontend.image.repository` | Frontend image repository | `todo-frontend` |
| `frontend.image.tag` | Frontend image tag | `latest` |
| `frontend.image.pullPolicy` | Frontend image pull policy | `IfNotPresent` |
| `frontend.service.type` | Frontend service type | `NodePort` |
| `frontend.service.port` | Frontend service port | `3000` |
| `frontend.resources` | CPU/Memory resource requests/limits | `{}` |

## AI-Assisted Operations

This deployment supports AI-assisted operations using kubectl-ai and kagent when available:

### Using kubectl-ai (if installed)

```bash
# Check the status of all pods
kubectl-ai "show me the status of all pods in the default namespace"

# Scale the backend deployment to 3 replicas
kubectl-ai "scale the todo-backend deployment to 3 replicas"

# Describe why a pod is in CrashLoopBackOff
kubectl-ai "describe why my todo-frontend pod is in CrashLoopBackOff"
```

### Using kagent (if installed)

```bash
# Analyze the cluster health
kagent "analyze the cluster health"

# Suggest resource limits
kagent "suggest resource limits for todo-frontend and todo-backend"

# Optimize pod scheduling
kagent "optimize pod scheduling"
```

## Uninstalling the Chart

To uninstall/delete the `todo-chatbot` release:

```bash
helm delete todo-chatbot
```

## Development

To make changes to the chart:

1. Make your changes to the templates or values
2. Lint the chart: `helm lint ./todo-chatbot`
3. Install or upgrade: `helm upgrade todo-chatbot ./todo-chatbot`