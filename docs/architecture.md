# Architecture Overview

## Component Diagram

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

## Component Descriptions

### Frontend (Next.js)
- Built with Next.js App Router for server-side rendering
- Uses Tailwind CSS for styling
- Integrates with Wagmi and RainbowKit for wallet connection
- Communicates with backend via REST API

### Backend (FastAPI)
- REST API built with FastAPI for high performance
- Manages user authentication, contests, problems, submissions, and results
- Uses SQLAlchemy for ORM and Alembic for database migrations
- Queues evaluation tasks in Redis

### Database (PostgreSQL)
- Stores all persistent data including users, contests, problems, submissions, and results
- Uses SQLAlchemy models for data access

### Queue (Redis)
- Used as a message broker for Celery
- Stores evaluation tasks to be processed by workers

### Storage (IPFS)
- Stores code submissions and certificate metadata
- Uses ipfs-http-client for interaction

### Evaluation Worker (Celery + Docker)
- Processes submission evaluation tasks from the queue
- Runs code in secure Docker sandboxes
- Performs multiple evaluation steps:
  1. Unit testing
  2. Static analysis
  3. LLM code review
  4. Plagiarism checking
- Aggregates scores and generates results

### External Services
- Judge0: Code execution sandbox (optional)
- OpenAI: LLM code review and scoring
- Plagiarism detection service (conceptual)

### Smart Contract (Solidity)
- ERC-721 NFT contract for issuing certificates
- Deployed to Polygon Mumbai testnet
- Mints certificates to winners' wallets