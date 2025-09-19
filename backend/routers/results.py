from fastapi import APIRouter, HTTPException
from typing import List
from models import Result, ResultCreate

router = APIRouter()

# Mock data store - in a real app this would be a database
results: List[Result] = []

@router.post("/", response_model=Result)
async def create_result(result: ResultCreate):
    new_result = Result(
        id=len(results) + 1,
        submission_id=result.submission_id,
        correctness_score=result.correctness_score,
        style_score=result.style_score,
        originality_score=result.originality_score,
        final_score=result.final_score,
        feedback=result.feedback,
        certificate_cid=result.certificate_cid
    )
    results.append(new_result)
    return new_result

@router.get("/{result_id}", response_model=Result)
async def get_result(result_id: int):
    for result in results:
        if result.id == result_id:
            return result
    raise HTTPException(status_code=404, detail="Result not found")

@router.get("/submission/{submission_id}", response_model=Result)
async def get_result_by_submission(submission_id: int):
    for result in results:
        if result.submission_id == submission_id:
            return result
    raise HTTPException(status_code=404, detail="Result not found")