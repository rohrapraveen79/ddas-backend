from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field


class MatchedFile(BaseModel):
    id: UUID
    filename: str
    uploader_id: str
    department: str | None
    size_bytes: int
    created_at: datetime


class DuplicateMatch(BaseModel):
    kind: str
    similarity_score: int = Field(ge=0, le=100)
    file: MatchedFile


class CheckResponse(BaseModel):
    receipt_id: UUID
    status: str
    sha256: str
    size_bytes: int
    duplicate: DuplicateMatch | None = None
    expires_at: datetime


class UploadResponse(BaseModel):
    file_id: UUID
    status: str = "stored"
    sha256: str
    size_bytes: int


class OverrideRequest(BaseModel):
    receipt_id: UUID
    matched_file_id: UUID
    reason: str = Field(min_length=3, max_length=2000)
    department: str | None = Field(default=None, max_length=128)


class OverrideResponse(BaseModel):
    status: str = "override_logged"
    storage_reused_bytes: int
    matched_file_id: UUID


class StatsResponse(BaseModel):
    total_unique_files: int
    total_unique_storage_bytes: int
    storage_saved_bytes: int
    duplicate_rate_percent: float
    checks_total: int
    trend: list[dict]
    department_breakdown: list[dict]


class ActivityResponse(BaseModel):
    id: UUID
    action: str
    filename: str
    size_bytes: int
    uploader_id: str
    department: str | None
    exact_match: bool
    similarity_score: int | None
    created_at: datetime
