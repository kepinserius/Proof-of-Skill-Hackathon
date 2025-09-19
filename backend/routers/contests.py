from fastapi import APIRouter, HTTPException
from typing import List
from models import Contest, ContestCreate, Problem, ProblemCreate

router = APIRouter()

# Mock data store - in a real app this would be a database
contests: List[Contest] = []
problems: List[Problem] = []

@router.post("/", response_model=Contest)
async def create_contest(contest: ContestCreate):
    new_contest = Contest(
        id=len(contests) + 1,
        title=contest.title,
        description=contest.description,
        start_time=contest.start_time,
        end_time=contest.end_time
    )
    contests.append(new_contest)
    return new_contest

@router.get("/", response_model=List[Contest])
async def get_contests():
    return contests

@router.get("/{contest_id}", response_model=Contest)
async def get_contest(contest_id: int):
    for contest in contests:
        if contest.id == contest_id:
            return contest
    raise HTTPException(status_code=404, detail="Contest not found")

@router.post("/{contest_id}/problems", response_model=Problem)
async def create_problem(contest_id: int, problem: ProblemCreate):
    # Verify contest exists
    contest_found = False
    for contest in contests:
        if contest.id == contest_id:
            contest_found = True
            break
    
    if not contest_found:
        raise HTTPException(status_code=404, detail="Contest not found")
    
    new_problem = Problem(
        id=len(problems) + 1,
        contest_id=contest_id,
        title=problem.title,
        description=problem.description,
        difficulty=problem.difficulty
    )
    problems.append(new_problem)
    return new_problem

@router.get("/{contest_id}/problems", response_model=List[Problem])
async def get_problems(contest_id: int):
    contest_problems = [p for p in problems if p.contest_id == contest_id]
    return contest_problems