# Proof-of-Skill Hackathon

A decentralized hackathon platform where participants can submit code solutions, get automatically evaluated, and receive NFT certificates for their achievements. This platform combines blockchain technology with automated code evaluation to create a trustless, transparent system for verifying programming skills.

## Table of Contents
- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [File Descriptions](#file-descriptions)
- [Setup Instructions](#setup-instructions)
- [Quick Start](#quick-start)
- [Verification Summary](#verification-summary)
- [Security Considerations](#security-considerations)
- [Services](#services)
- [Development](#development)
- [Testing](#testing)
- [Deployment](#deployment)
- [Future Improvements](#future-improvements)

## Overview

The Proof-of-Skill Hackathon platform is designed to:
- Allow participants to connect their wallets and create profiles
- Enable administrators to create contests and problems
- Accept code submissions through file uploads or GitHub links
- Automatically evaluate submissions through a multi-step pipeline
- Mint NFT certificates to successful participants' wallets

The evaluation pipeline includes:
1. Unit testing against provided test cases
2. Static code analysis for quality and security
3. LLM-based code review for style and documentation
4. Plagiarism detection to ensure originality
5. Final score computation and certificate minting

## Tech Stack

- **Frontend**: Next.js (App Router), React, Tailwind CSS, ethers.js/wagmi
- **Backend API**: FastAPI (Python) + Uvicorn + SQLAlchemy + Alembic
- **Queue**: Redis + Celery
- **Worker Evaluasi**: Dockerized service with Judge0 OR custom Docker sandbox
- **Database**: PostgreSQL
- **Storage**: IPFS (ipfs-http-client) for code/metadata storage
- **Blockchain**: Solidity smart contract (ERC-721) with Hardhat for Mumbai testnet
- **LLM**: OpenAI API for code explanation & style scoring

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Frontend (Next.js)                       │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │                   User Interface                          │  │
│  │  Wallet Connection │ Contest List │ Submission Form       │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────┬───────────────────────────────────────┘
                          │ API Calls
┌─────────────────────────▼───────────────────────────────────────┐
│                        Backend (FastAPI)                        │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │                    API Endpoints                          │  │
│  │  Auth │ Contests │ Submissions │ Results │ Certificates   │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────┬───────────────────────────────────────┘
                          │
        ┌─────────────────┼─────────────────┐
        ▼                 ▼                 ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│  PostgreSQL  │  │    Redis     │  │     IPFS     │
│   Database   │  │   (Queue)    │  │  (Storage)   │
└──────────────┘  └──────────────┘  └──────────────┘
                          │
                          ▼
                ┌─────────────────────┐
                │  Evaluation Worker  │
                │    (Celery + Docker)│
                └─────────────────────┘
                          │
        ┌─────────────────┼─────────────────┐
        ▼                 ▼                 ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   Judge0     │  │  OpenAI LLM  │  │  Plagiarism  │
│  (Sandbox)   │  │   Review     │  │    Check     │
└──────────────┘  └──────────────┘  └──────────────┘
                          │
                          ▼
                ┌─────────────────────┐
                │ Smart Contract      │
                │ (Solidity ERC-721)  │
                └─────────────────────┘
```

## Project Structure

```
Proof-of-Skill_Hackathon/
├── backend/                 # FastAPI backend service
├── contracts/               # Solidity smart contracts
├── docs/                    # Documentation files
├── frontend/                # Next.js frontend application
├── utils/                   # Utility scripts
├── worker/                  # Evaluation worker service
├── .env.example             # Environment variables template
├── .gitignore               # Global git ignore file
├── docker-compose.yml       # Docker services configuration
└── README.md                # This file
```

## File Descriptions

### Root Directory Files

**`.env.example`**
- Template for environment variables required by different services
- Includes database credentials, API keys, blockchain configuration
- Must be copied to `.env` and filled with actual values

**`.gitignore`**
- Global git ignore file to exclude unnecessary files and directories
- Prevents committing of sensitive data, dependencies, and build artifacts
- Subdirectories also have their own `.gitignore` files for specific exclusions

**`docker-compose.yml`**
- Defines all services needed for the platform
- Includes PostgreSQL, Redis, IPFS, Judge0, backend, frontend, and worker
- Configures networking, volumes, and environment variables for each service

### Backend Directory (`backend/`)

**`requirements.txt`**
- Lists all Python dependencies for the backend service
- Includes FastAPI, SQLAlchemy, Alembic, Celery, and other libraries

**`main.py`**
- Main entry point for the FastAPI application
- Configures CORS, includes routers, and sets up the application lifespan
- Initializes database connections and handles application startup/shutdown

**`database.py`**
- Database configuration and connection setup
- Creates both async and sync database engines
- Defines the base class for SQLAlchemy models

**`database_models.py`**
- SQLAlchemy database models for all entities:
  - User: Stores wallet addresses and user information
  - Contest: Hackathon contests with start/end times
  - Problem: Individual problems within contests
  - Submission: User code submissions
  - Result: Evaluation results for submissions
  - Certificate: Minted NFT certificates

**`models.py`**
- Pydantic models for request/response validation
- Defines data structures for API endpoints
- Includes models for users, contests, problems, submissions, results, and certificates

**`Dockerfile`**
- Docker configuration for the backend service
- Sets up Python environment and installs dependencies
- Exposes port 8000 for the API

**`alembic.ini`**
- Alembic configuration for database migrations
- Defines migration script location and database connection
- Configures logging and other Alembic settings

**`alembic/`**
- Contains Alembic migration scripts
- `env.py`: Migration environment configuration
- `script.py.mako`: Template for generating migration files
- `versions/`: Directory for migration scripts

**`routers/`**
- Contains API route definitions:
  - `auth.py`: User authentication and profile management
  - `contests.py`: Contest and problem management
  - `submissions.py`: Code submission handling
  - `results.py`: Result retrieval and management

### Frontend Directory (`frontend/`)

**`package.json`**
- Node.js dependencies and scripts for the frontend
- Includes Next.js, React, Tailwind CSS, wagmi, and RainbowKit
- Defines build, dev, and lint scripts

**`next.config.js`**
- Next.js configuration file
- Enables React strict mode and other Next.js settings

**`tailwind.config.js`**
- Tailwind CSS configuration
- Defines content paths and theme extensions

**`postcss.config.js`**
- PostCSS configuration for Tailwind CSS
- Includes tailwindcss and autoprefixer plugins

**`Dockerfile`**
- Docker configuration for the frontend service
- Sets up Node.js environment and installs dependencies
- Exposes port 3000 for the web application

**`app/`**
- Next.js App Router pages:
  - `layout.tsx`: Root layout with global styles and providers
  - `page.tsx`: Home page with contest listings
  - `providers.tsx`: Wallet connection providers (wagmi/RainbowKit)
  - `contest/[id]/page.tsx`: Contest details and problems
  - `submit/[id]/page.tsx`: Code submission form
  - `result/[submissionId]/page.tsx`: Submission results display

**`styles/`**
- Global CSS styles:
  - `globals.css`: Tailwind CSS directives

### Contracts Directory (`contracts/`)

**`package.json`**
- Node.js dependencies for smart contract development
- Includes Hardhat, OpenZeppelin contracts, and testing tools

**`hardhat.config.js`**
- Hardhat configuration for smart contract development
- Defines networks (Mumbai testnet) and compiler settings
- Configures Etherscan API keys for contract verification

**`contracts/Certificate.sol`**
- ERC-721 NFT smart contract for issuing certificates
- Includes minting functionality with duplicate prevention
- Stores submission hashes to prevent multiple certificates for same submission

**`test/Certificate.js`**
- Unit tests for the Certificate smart contract
- Tests minting, duplicate prevention, and query functions

**`scripts/deploy.js`**
- Deployment script for the Certificate contract
- Deploys to specified network and logs contract address

**`scripts/mint.js`**
- Example script for minting certificates
- Demonstrates how to call the mintCertificate function

### Worker Directory (`worker/`)

**`requirements.txt`**
- Python dependencies for the evaluation worker
- Includes Celery, Docker SDK, IPFS client, and OpenAI

**`main.py`**
- Celery worker implementation for code evaluation
- Defines evaluation tasks and scoring algorithms
- Integrates with Judge0, Docker sandbox, LLM, and plagiarism check

**`sandbox.py`**
- Docker sandbox implementation for secure code execution
- Configures resource limits and network isolation
- Provides function to run code in secure containers

**`Dockerfile`**
- Docker configuration for the worker service
- Installs Python dependencies and Docker CLI
- Sets up environment for running evaluation tasks

**`test_worker.py`**
- Unit tests for the evaluation worker
- Tests scoring calculations and error handling

### Utils Directory (`utils/`)

**`mint_certificate.py`**
- Utility script for minting certificates from the backend
- Connects to the blockchain and calls the mint function
- Can be integrated into the backend API

### Docs Directory (`docs/`)

**`architecture.md`**
- Detailed architecture diagram and component descriptions
- Explains how all services interact with each other

**`evaluation_flow.md`**
- Step-by-step description of the evaluation process
- Details each stage of submission evaluation

**`security.md`**
- Security considerations and best practices
- Explains sandboxing, access control, and data protection

**`example_submission_result.json`**
- Example JSON output of a submission evaluation
- Shows the structure of evaluation results

**`example_nft_metadata.json`**
- Example metadata for certificate NFTs
- Demonstrates the structure stored on IPFS

**`scoring_rubric.json`**
- Detailed scoring rubric for code evaluation
- Defines weights and scales for different evaluation criteria
- Maps scores to NFT rarities

**`next_steps.md`**
- Checklist for production deployment
- Lists tasks for smart contract deployment, IPFS setup, and security hardening

## Setup Instructions

### Prerequisites

- Docker and Docker Compose
- Node.js (v16 or higher)
- Python (v3.9 or higher)
- Foundry (for smart contract development)
- OpenAI API Key (for LLM features)

### Development Setup

1. Clone the repository:
```bash
git clone <repo-url>
cd proof-of-skill-hackathon
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your values
```

3. Start all services:
```bash
docker-compose up -d
```

4. Run database migrations:
```bash
docker-compose exec backend alembic upgrade head
```

5. Start the development server:
```bash
# Frontend
cd frontend && npm run dev

# Backend (if not using docker)
cd backend && uvicorn main:app --reload
```

6. Deploy smart contract (to Mumbai testnet):
```bash
cd contracts
npx hardhat run scripts/deploy.js --network mumbai
```

## Quick Start

For a faster setup, see our [Quick Start Guide](QUICKSTART.md) which provides simplified instructions to get the platform running quickly.

## Verification Summary

See our [Verification Summary](VERIFICATION.md) for a detailed report of all components tested and verified as working correctly.

## Security Considerations

⚠️ **Important**: The evaluation worker runs user-submitted code. Never run this in a production environment without proper sandboxing. The current implementation uses Docker with network isolation and resource limits as a basic security measure.

Recommended production sandboxing options:
- Judge0 API (external service)
- gVisor (Google's user-space kernel)
- Firecracker (AWS's microVMs)

Additional security measures:
- Input validation on all API endpoints
- Rate limiting to prevent abuse
- Secure storage of API keys and secrets
- Regular security audits of smart contracts
- Monitoring and alerting for suspicious activities

## Services

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- PostgreSQL: localhost:5432
- Redis: localhost:6379
- IPFS: localhost:5001
- Judge0: localhost:2358 (if using self-hosted)

## Development

### Backend Development

To run the backend locally without Docker:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend Development

To run the frontend locally:
```bash
cd frontend
npm install
npm run dev
```

### Smart Contract Development

To compile contracts:
```bash
cd contracts
npx hardhat compile
```

To run contract tests:
```bash
cd contracts
npx hardhat test
```

### Worker Development

To run the worker locally:
```bash
cd worker
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
celery -A main worker --loglevel=info
```

## Testing

### Backend Tests

```bash
cd backend
# Run tests (when implemented)
python -m pytest
```

### Frontend Tests

```bash
cd frontend
npm run test  # If test scripts are added
npm run lint
```

### Contract Tests

```bash
cd contracts
npx hardhat test
```

### Worker Tests

```bash
cd worker
python -m pytest test_worker.py -v
```

## Deployment

### Smart Contract Deployment

1. Update environment variables in `.env`:
   - PRIVATE_KEY: Your wallet's private key
   - MUMBAI_RPC_URL: Polygon Mumbai RPC URL

2. Deploy the contract:
```bash
cd contracts
npx hardhat run scripts/deploy.js --network mumbai
```

3. Note the deployed contract address and update environment variables

### Production Deployment

For production deployment, follow these steps:

1. Set up proper infrastructure (cloud servers, databases, etc.)
2. Configure domain names and SSL certificates
3. Implement proper secret management
4. Set up monitoring and logging
5. Run load tests to determine capacity
6. Implement CI/CD pipelines for automated deployments
7. Conduct security audits

## Future Improvements

1. **Enhanced Evaluation Pipeline**:
   - Integrate more sophisticated plagiarism detection
   - Add support for more programming languages
   - Implement performance benchmarking

2. **User Experience**:
   - Add real-time submission status updates
   - Implement user profiles with achievement tracking
   - Add contest leaderboards

3. **Security Enhancements**:
   - Implement more robust sandboxing solutions
   - Add multi-factor authentication
   - Implement rate limiting and DDoS protection

4. **Scalability**:
   - Implement horizontal scaling for worker nodes
   - Add caching for frequently accessed data
   - Optimize database queries

5. **Additional Features**:
   - Add team-based contests
   - Implement contest categories and difficulty levels
   - Add social features (sharing, commenting)