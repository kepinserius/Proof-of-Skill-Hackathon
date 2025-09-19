# Quick Start Guide

This guide will help you quickly get the Proof-of-Skill Hackathon platform up and running on your local machine.

## Prerequisites

Before you begin, ensure you have the following installed:
- Docker and Docker Compose
- Node.js (v16 or higher)
- Python (v3.9 or higher)

## Quick Setup

1. **Clone and Prepare**
```bash
git clone <repo-url>
cd proof-of-skill-hackathon
cp .env.example .env
# Edit .env with your actual values (API keys, etc.)
```

2. **Start All Services**
```bash
docker-compose up -d
```

3. **Run Database Migrations**
```bash
docker-compose exec backend alembic upgrade head
```

4. **Access the Platform**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000

## Verify Services

Check that all services are running:
```bash
docker-compose ps
```

You should see all services in the "Up" state.

## Development Commands

### Frontend Development
```bash
cd frontend
npm run dev
```

### Backend Development
```bash
cd backend
# Activate virtual environment if not already done
source venv/bin/activate
# Run development server
uvicorn main:app --reload
```

### Smart Contract Development
```bash
cd contracts
# Compile contracts
npx hardhat compile
# Run tests
npx hardhat test
```

### Worker Development
```bash
cd worker
# Activate virtual environment if not already done
source venv/bin/activate
# Run worker
celery -A main worker --loglevel=info
```

## Common Issues and Solutions

1. **Port Conflicts**: If you get port conflicts, modify the ports in `docker-compose.yml`

2. **Database Connection Issues**: Ensure PostgreSQL is running and credentials in `.env` are correct

3. **Missing Dependencies**: Run `npm install` in frontend and `pip install -r requirements.txt` in backend/worker

4. **Blockchain Deployment**: For contract deployment to Mumbai testnet:
   ```bash
   cd contracts
   npx hardhat run scripts/deploy.js --network mumbai
   ```

## Next Steps

1. Explore the frontend at http://localhost:3000
2. Check the API documentation at http://localhost:8000/docs
3. Review the detailed documentation in the `docs/` directory
4. Run tests to ensure everything is working correctly