from fastapi import APIRouter, HTTPException, UploadFile, File
from typing import List
import uuid
from models import Submission, SubmissionCreate

router = APIRouter()

# Mock data store - in a real app this would be a database
submissions: List[Submission] = []

@router.post("/", response_model=Submission)
async def create_submission(submission: SubmissionCreate):
    new_submission = Submission(
        id=len(submissions) + 1,
        problem_id=submission.problem_id,
        user_id=submission.user_id,
        code_url=submission.code_url,
        code_file_cid=submission.code_file_cid,
        status="pending"
    )
    submissions.append(new_submission)
    
    # TODO: Add to evaluation queue
    # This would typically involve adding a task to Redis/Celery
    
    return new_submission

@router.post("/upload", response_model=Submission)
async def upload_submission_code(
    problem_id: int,
    user_id: int,
    file: UploadFile = File(...)
):
    # In a real app, you would:
    # 1. Save the file to storage (e.g., IPFS)
    # 2. Generate a CID for the file
    # 3. Create a submission record with the CID
    
    # Mock CID generation
    mock_cid = f"Qm{uuid.uuid4().hex[:44]}"
    
    new_submission = Submission(
        id=len(submissions) + 1,
        problem_id=problem_id,
        user_id=user_id,
        code_file_cid=mock_cid,
        status="pending"
    )
    submissions.append(new_submission)
    
    # TODO: Add to evaluation queue
    # This would typically involve adding a task to Redis/Celery
    
    return new_submission

@router.get("/{submission_id}", response_model=Submission)
async def get_submission(submission_id: int):
    for submission in submissions:
        if submission.id == submission_id:
            return submission
    raise HTTPException(status_code=404, detail="Submission not found")

@router.get("/user/{user_id}", response_model=List[Submission])
async def get_user_submissions(user_id: int):
    user_submissions = [s for s in submissions if s.user_id == user_id]
    return user_submissions