import uuid
from sqlalchemy import Column, String, DateTime, JSON, Boolean, ForeignKey, Integer, Text, Float
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Organization(Base):
    __tablename__ = "orgs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    github_installation_id = Column(String, unique=True)
    plan = Column(String, default="free")
    created_at = Column(DateTime, default=datetime.utcnow)

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    org_id = Column(UUID(as_uuid=True), index=True)
    email = Column(String, unique=True, index=True)
    role = Column(String)
    avatar_url = Column(String)

class Repository(Base):
    __tablename__ = "repos"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    org_id = Column(UUID(as_uuid=True), ForeignKey("orgs.id"), index=True)
    repo_full_name = Column(String, nullable=False)
    github_repo_id = Column(Integer, unique=True)
    installation_id = Column(String)
    auto_review = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Review(Base):
    __tablename__ = "reviews"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    org_id = Column(UUID(as_uuid=True), ForeignKey("orgs.id"), index=True)
    repo_id = Column(UUID(as_uuid=True), ForeignKey("repos.id"))
    pr_number = Column(Integer, nullable=False)
    head_sha = Column(String, nullable=False)
    status = Column(String, default="queued")
    severity_counts = Column(JSON, default={})
    idempotency_key = Column(String, unique=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class ReviewComment(Base):
    __tablename__ = "review_comments"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    review_id = Column(UUID(as_uuid=True), ForeignKey("reviews.id"), index=True)
    file_path = Column(String, nullable=False)
    line_number = Column(Integer, nullable=False)
    severity = Column(String)
    category = Column(String)
    suggestion = Column(Text)
    explanation = Column(Text)

class APIUsage(Base):
    __tablename__ = "api_usage"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    org_id = Column(UUID(as_uuid=True), ForeignKey("orgs.id"), index=True)
    review_id = Column(UUID(as_uuid=True), ForeignKey("reviews.id"))
    model_name = Column(String)
    input_tokens = Column(Integer, default=0)
    output_tokens = Column(Integer, default=0)
    cost_usd = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)