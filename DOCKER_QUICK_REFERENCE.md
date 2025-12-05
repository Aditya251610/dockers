# Docker & Microservices Quick Reference Guide

## 📚 Topics You're Learning

### 1. **Docker Basics** (`docker-basics/`)
- Building single container applications
- Creating Dockerfiles
- Running containers with specific ports and commands
- Using FastAPI with Docker

### 2. **Docker Compose Basics** (`compose-basics/`)
- Multi-container orchestration
- Service dependencies
- Environment variables
- Network communication between services
- Volume management for data persistence

### 3. **Microservices Architecture Flow 1** (`compose-basics/microservices-flow1/`)
- Simple API Gateway + User Service
- Service-to-service communication
- Port exposures and networking

### 4. **Microservices Architecture Flow 2** (`compose-basics/microservices-flow2/`)
- API Gateway + Auth Service + User Service
- Authentication flow between services
- Multiple service coordination

### 5. **Production-like Microservices** (`microservice-prod-mimic/`)
- Advanced architecture (API Gateway + Auth + User + Profile)
- Request aggregation across services
- Error handling and service resilience
- Async HTTP calls between services

---

## 🚀 Essential Docker Commands

### Docker Basics
```bash
# Build an image
docker build -t image-name:tag .

# Run a container
docker run -p host-port:container-port --name container-name image-name:tag

# View running containers
docker ps

# View all containers (including stopped)
docker ps -a

# Stop a container
docker stop container-name

# Remove a container
docker rm container-name

# View logs
docker logs container-name

# Access container shell
docker exec -it container-name bash
```

### Docker Compose
```bash
# Start all services
docker-compose up

# Start in background (detached mode)
docker-compose up -d

# Stop all services
docker-compose down

# View logs of all services
docker-compose logs

# View logs of specific service
docker-compose logs service-name

# Follow logs (live updates)
docker-compose logs -f

# Build images
docker-compose build

# Rebuild and start
docker-compose up --build

# Run one-off command in service
docker-compose exec service-name bash

# Remove volumes too
docker-compose down -v
```

---

## 📋 Dockerfile Essentials

### Basic Structure
```dockerfile
FROM python:3.10-slim              # Base image
WORKDIR /app                       # Set working directory
COPY requirements.txt .            # Copy dependencies
RUN pip install -r requirements.txt # Install dependencies
COPY . .                           # Copy application code
CMD ["uvicorn", "main:app", ...]  # Default command
```

### Key Instructions
- **FROM**: Base image (python, alpine, ubuntu, etc.)
- **WORKDIR**: Set container working directory
- **RUN**: Execute commands during build
- **COPY**: Copy files from host to container
- **ENV**: Set environment variables
- **EXPOSE**: Document which ports app uses
- **CMD**: Default command when container starts

---

## 🔗 Docker Compose Essentials

### Basic Structure
```yaml
version: "3.9"

services:
  service-name:
    build: ./path          # or image: image-name
    container_name: name
    ports:
      - "host:container"   # Port mapping
    environment:
      VAR_NAME: value      # Environment variables
    depends_on:
      - other-service      # Service dependencies
    networks:
      - network-name       # Network assignment
    volumes:
      - vol-name:/path     # Volume mount

networks:
  network-name:
    driver: bridge

volumes:
  vol-name:
```

### Key Concepts
- **services**: Containers to run
- **ports**: Map host port to container port (host:container)
- **environment**: Set environment variables
- **depends_on**: Service startup order (doesn't wait for readiness!)
- **networks**: Enable inter-service communication
- **volumes**: Persist data across container restarts

---

## 🌐 Microservices Communication

### Service-to-Service HTTP Calls
- Use service name as hostname: `http://service-name:port`
- Services on same network can reach each other
- Container name ≠ hostname (use service name)

### Example (from your api-gateway)
```python
AUTH_URL = "http://auth-service:8002/validate"
USER_URL = "http://user-service:8001/users"

async with httpx.AsyncClient() as client:
    response = await client.get(AUTH_URL, headers={...})
```

### Port Conventions
- `8000`: API Gateway (public)
- `8001`: User Service
- `8002`: Auth Service
- `8003`: Profile Service

---

## 🛠️ Quick Start Workflows

### Starting a Project
```bash
cd project-directory
docker-compose up --build
```

### Debugging a Service
```bash
docker-compose logs service-name -f     # Follow logs
docker-compose exec service-name bash   # Enter container shell
```

### Restarting Services
```bash
docker-compose restart service-name     # Restart one service
docker-compose restart                  # Restart all services
```

### Checking Network Communication
```bash
docker-compose exec api-gateway ping user-service
```

### Clean Up Everything
```bash
docker-compose down -v                  # Remove containers, networks, volumes
docker system prune -a                  # Remove unused images
```

---

## 🏗️ Your Project Structures

### Single Container (docker-basics/)
```
Service: FastAPI app
Port: 8000
Endpoint: GET /ping → {"message": "pong"}
```

### Monolith with Dependencies (compose-basics/)
```
api-service (FastAPI)
├── redis (caching)
└── postgres (database)
Network: app-net
Port: 8000
```

### Microservice Flow 1
```
api-gateway (8000) → user-service (8001)
Network: micro-net
```

### Microservice Flow 2
```
api-gateway (8000) → auth-service
                  → user-service
Network: micro-net
```

### Production-like (microservice-prod-mimic/)
```
api-gateway (8000)
├── auth-service (8002)
├── user-service (8001)
└── profile-service (8003)
Network: flow3-net
Aggregation endpoint: GET /aggregate/{username}
```

---

## 💡 Best Practices

### Networking
- Use custom networks instead of default bridge
- Services communicate via service name, not IP
- Don't expose internal services unnecessarily

### Port Management
- Only expose ports needed externally
- Use different port numbers per service
- Keep gateway at port 8000

### Environment Variables
- Define sensitive data in .env file
- Don't hardcode credentials
- Pass via docker-compose.yml environment section

### Volumes
- Use named volumes for databases
- Map specific paths for logs
- Don't use volumes for application code in production

### Error Handling
- Always handle service connectivity failures
- Use timeouts for HTTP calls
- Implement retry logic for resilience

---

## 🔍 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Service not found | Check network, use service name not container name |
| Connection refused | Check port mapping, ensure service is running |
| Volume not persisting | Verify volume is mounted correctly in compose file |
| Logs not visible | Use `docker-compose logs -f` for live view |
| Port already in use | Change port mapping or kill existing container |
| Out of memory | Reduce container resource limits or restart |

---

## 📝 Your Learning Path

1. ✅ **Docker Basics** - Single container with FastAPI
2. ✅ **Docker Compose** - Multiple services with dependencies
3. ✅ **Microservices Flow 1** - Simple service-to-service
4. ✅ **Microservices Flow 2** - Multiple services coordination
5. ✅ **Production-like** - Advanced architecture with aggregation

---

## 🎯 Quick Reference Checklist

- [ ] Can build and run a Dockerfile
- [ ] Can write a basic docker-compose.yml
- [ ] Understand port mapping (host:container)
- [ ] Know service-to-service communication
- [ ] Can read container logs
- [ ] Understand volumes and persistence
- [ ] Know environment variable injection
- [ ] Can debug connectivity issues
- [ ] Understand microservice dependencies
- [ ] Can implement request aggregation across services
