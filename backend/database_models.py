from sqlalchemy import Column, Integer, String, Text, DateTime, Float, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    wallet_address = Column(String, unique=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    submissions = relationship("Submission", back_populates="user")
    certificates = relationship("Certificate", back_populates="user")

class Contest(Base):
    __tablename__ = "contests"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    start_time = Column(DateTime(timezone=True))
    end_time = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    problems = relationship("Problem", back_populates="contest")

class Problem(Base):
    __tablename__ = "problems"
    
    id = Column(Integer, primary_key=True, index=True)
    contest_id = Column(Integer, ForeignKey("contests.id"))
    title = Column(String, index=True)
    description = Column(Text)
    difficulty = Column(String)
    
    # Relationships
    contest = relationship("Contest", back_populates="problems")
    submissions = relationship("Submission", back_populates="problem")

class Submission(Base):
    __tablename__ = "submissions"
    
    id = Column(Integer, primary_key=True, index=True)
    problem_id = Column(Integer, ForeignKey("problems.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    code_url = Column(String, nullable=True)
    code_file_cid = Column(String, nullable=True)
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())
    status = Column(String, default="pending")  # pending, evaluating, completed, failed
    
    # Relationships
    problem = relationship("Problem", back_populates="submissions")
    user = relationship("User", back_populates="submissions")
    result = relationship("Result", back_populates="submission", uselist=False)

class Result(Base):
    __tablename__ = "results"
    
    id = Column(Integer, primary_key=True, index=True)
    submission_id = Column(Integer, ForeignKey("submissions.id"))
    correctness_score = Column(Float)
    style_score = Column(Float)
    originality_score = Column(Float)
    final_score = Column(Float)
    feedback = Column(Text)
    certificate_cid = Column(String, nullable=True)
    evaluated_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    submission = relationship("Submission", back_populates="result")

class Certificate(Base):
    __tablename__ = "certificates"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    token_uri = Column(String)
    submission_hash = Column(String)  # bytes32 in Solidity
    minted_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="certificates")