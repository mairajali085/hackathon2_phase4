# Data Model: Cloud Native Todo Chatbot - Phase IV: Local Kubernetes Deployment

## Overview
This document defines the data models and entities relevant to the Kubernetes deployment of the Todo Chatbot application.

## Application Components

### Todo Chatbot Application
- **Frontend Service**: React/Vite application serving the user interface
  - Port: 3000
  - Purpose: Provides UI for interacting with the todo chatbot
  - Communication: Makes HTTP requests to backend service

- **Backend Service**: Python/FastAPI application providing the API
  - Port: 8000
  - Purpose: Exposes REST API endpoints for todo operations
  - Communication: Receives requests from frontend, responds with JSON

### Kubernetes Resources

#### Deployment
- **apiVersion**: apps/v1
- **kind**: Deployment
- **metadata**: name, namespace, labels
- **spec**: 
  - replicas: number of pod instances
  - selector: label selector for pods
  - template: pod template specification
    - containers: container specifications
    - env: environment variables
    - resources: CPU/memory limits and requests
    - livenessProbe: health check configuration
    - readinessProbe: readiness check configuration

#### Service
- **apiVersion**: v1
- **kind**: Service
- **metadata**: name, namespace, labels
- **spec**:
  - selector: label selector for pods
  - ports: port mappings
  - type: Service type (ClusterIP, NodePort, LoadBalancer)

#### ConfigMap
- **apiVersion**: v1
- **kind**: ConfigMap
- **metadata**: name, namespace, labels
- **data**: key-value pairs of configuration data

#### Namespace (Optional)
- **apiVersion**: v1
- **kind**: Namespace
- **metadata**: name
- Purpose: Isolate the application resources

## Helm Chart Structure

### Chart.yaml
- **apiVersion**: API version of Helm
- **name**: Chart name
- **version**: Chart version
- **appVersion**: Application version
- **description**: Brief description of the chart

### values.yaml
- **frontend**: Frontend service configuration
  - image: Docker image details
  - replicaCount: Number of replicas
  - service: Service configuration
  - resources: Resource limits and requests
- **backend**: Backend service configuration
  - image: Docker image details
  - replicaCount: Number of replicas
  - service: Service configuration
  - resources: Resource limits and requests
- **common**: Common configuration values

### Templates
- **deployment-frontend.yaml**: Frontend deployment template
- **deployment-backend.yaml**: Backend deployment template
- **service-frontend.yaml**: Frontend service template
- **service-backend.yaml**: Backend service template
- **configmap.yaml**: Configuration template
- **namespace.yaml**: Namespace template (if used)

## Environment Variables

### Frontend
- **REACT_APP_API_URL**: URL of the backend API
- **NODE_ENV**: Environment mode (development/production)

### Backend
- **PORT**: Port number for the application
- **DATABASE_URL**: URL for database connection (if used)
- **DEBUG**: Debug mode flag