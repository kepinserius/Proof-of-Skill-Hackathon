from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# User models
class UserBase(BaseModel):
    wallet_address: str

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Contest models
class ContestBase(BaseModel):
    title: str
    description: str
    start_time: datetime
    end_time: datetime

class ContestCreate(ContestBase):
    pass

class Contest(ContestBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Problem models
class ProblemBase(BaseModel):
    contest_id: int
    title: str
    description: str
    difficulty: str

class ProblemCreate(ProblemBase):
    pass

class Problem(ProblemBase):
    id: int
    
    class Config:
        from_attributes = True

# Submission models
class SubmissionBase(BaseModel):
    problem_id: int
    user_id: int
    code_url: Optional[str] = None
    code_file_cid: Optional[str] = None

class SubmissionCreate(SubmissionBase):
    pass

class Submission(SubmissionBase):
    id: int
    submitted_at: datetime
    status: str
    
    class Config:
        from_attributes = True

# Result models
class ResultBase(BaseModel):
    submission_id: int
    correctness_score: float
    style_score: float
    originality_score: float
    final_score: float
    feedback: str
    certificate_cid: Optional[str] = None

class ResultCreate(ResultBase):
    pass

class Result(ResultBase):
    id: int
    evaluated_at: datetime
    
    class Config:
        from_attributes = True

# Certificate models
class CertificateBase(BaseModel):
    user_id: int
    token_uri: str
    submission_hash: str

class CertificateCreate(CertificateBase):
    pass

class Certificate(CertificateBase):
    id: int
    minted_at: datetime
    
    class Config:
        from_attributes = True