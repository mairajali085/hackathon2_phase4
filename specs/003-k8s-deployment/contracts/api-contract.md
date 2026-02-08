# API Contract: Todo Chatbot Backend Service

## Overview
This document specifies the API contract for the Todo Chatbot backend service that will be deployed in the Kubernetes cluster.

## Base URL
`http://backend-service:8000` (internal cluster communication)
`http://<minikube-ip>:<nodeport>` (external access)

## Endpoints

### GET /health
**Description**: Health check endpoint to verify backend service is running
**Response**: 
- 200 OK: `{"status": "healthy", "timestamp": "ISO8601"}`

### GET /todos
**Description**: Retrieve all todos for the authenticated user
**Headers**: 
- Authorization: Bearer <token>
**Response**: 
- 200 OK: `[{id: string, title: string, completed: boolean, createdAt: ISO8601}]`
- 401 Unauthorized: `{error: string}`

### POST /todos
**Description**: Create a new todo
**Headers**: 
- Authorization: Bearer <token>
**Body**: `{title: string}`
**Response**: 
- 201 Created: `{id: string, title: string, completed: false, createdAt: ISO8601}`
- 400 Bad Request: `{error: string}`
- 401 Unauthorized: `{error: string}`

### PUT /todos/{id}
**Description**: Update an existing todo
**Headers**: 
- Authorization: Bearer <token>
**Path Parameter**: id (todo ID)
**Body**: `{title?: string, completed?: boolean}`
**Response**: 
- 200 OK: `{id: string, title: string, completed: boolean, updatedAt: ISO8601}`
- 400 Bad Request: `{error: string}`
- 401 Unauthorized: `{error: string}`
- 404 Not Found: `{error: string}`

### DELETE /todos/{id}
**Description**: Delete a todo
**Headers**: 
- Authorization: Bearer <token>
**Path Parameter**: id (todo ID)
**Response**: 
- 204 No Content
- 401 Unauthorized: `{error: string}`
- 404 Not Found: `{error: string}`

## Error Format
All error responses follow the format: `{error: string, code?: string}`

## Authentication
All endpoints except /health require a valid JWT token in the Authorization header.