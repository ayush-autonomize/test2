# Genesis Service Error Processor

## Overview
Centralized error handling microservice that processes Kafka events to:
- Classify errors by type/severity
- Execute automated recovery procedures
- Update system statuses
- Provide health monitoring

## Key Capabilities
✅ Real-time error processing from Kafka
✅ Automatic retries for transient failures
✅ Security alerts for authentication issues
✅ System health checks & metrics
✅ Horizontal scaling with stateless design

## Core Functionalities
- Message validation & schema enforcement
- Error type detection (Transient/Validation/System)
- Status updates to Copilot Management Service
- Secure encrypted communications
- Resource usage monitoring

## Technologies
⌘ Python 3.12 | ⌘ Kafka | ⌘ Docker
⌘ Poetry | ⌘ psutil | ⌘ REST APIs

## Getting Started

### Prerequisites
- Python 3.12+
- Kafka instance
- Docker (optional)

1. Install dependencies:
```bash
poetry install
```

2. Configure environment:
```bash
cp .env.example .env  # Update Kafka credentials
```

3. Run service:
```bash
# Docker
docker build -t error-processor .
docker run -p 8080:8080 error-processor

# Local
poetry run python main.py
```

Verify operation:
```bash
curl http://localhost:8080/health
```
