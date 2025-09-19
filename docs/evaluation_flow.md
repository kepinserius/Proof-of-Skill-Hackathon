# Evaluation Flow

## Overview

The evaluation process is designed to automatically assess hackathon submissions based on multiple criteria. The flow is asynchronous and uses a queue-based system to handle submissions at scale.

## Flow Diagram

```
User Submission
       │
       ▼
Validate Submission
       │
       ▼
Queue Evaluation Task
       │
       ▼
┌─────────────────────┐
│  Evaluation Worker  │
└─────────────────────┘
       │
       ▼
1. Retrieve Submission
       │
       ▼
2. Run Unit Tests
       │
       ▼
3. Static Analysis
       │
       ▼
4. LLM Review
       │
       ▼
5. Plagiarism Check
       │
       ▼
6. Aggregate Scores
       │
       ▼
7. Generate Certificate (if passing)
       │
       ▼
8. Store Result
       │
       ▼
Notify User
```

## Detailed Steps

### 1. Submission Receipt
When a user submits their solution, the backend:
- Validates the submission data
- Stores the submission in the database with "pending" status
- Queues an evaluation task in Redis

### 2. Unit Testing
The worker retrieves the submission and runs unit tests:
- For languages with Judge0 support: Submits code to Judge0 API
- For other cases: Runs tests in a Docker sandbox
- Captures test results and logs

### 3. Static Analysis
Performs static code analysis:
- Checks for code quality issues
- Identifies potential security vulnerabilities
- Validates coding standards

### 4. LLM Review
Uses OpenAI's GPT models to:
- Review code structure and organization
- Assess code documentation and comments
- Provide qualitative feedback
- Score code style (0-100)

### 5. Plagiarism Check
Checks for code originality:
- Compares against known code repositories
- Identifies copied solutions
- Generates originality score (0-100)

### 6. Score Aggregation
Calculates final score using weighted formula:
- Correctness: 60%
- Style: 20%
- Originality: 20%

### 7. Certificate Generation
If the final score is ≥ 70:
- Generates certificate metadata
- Uploads metadata to IPFS
- Prepares for NFT minting

### 8. Result Storage
Stores all evaluation results in the database:
- Individual scores
- Feedback comments
- Logs and errors
- Certificate CID (if applicable)

### 9. User Notification
Notifies the user that evaluation is complete:
- Through UI (when user checks results)
- Optionally via email or other channels