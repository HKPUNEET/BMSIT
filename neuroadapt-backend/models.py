from pydantic import BaseModel, Field
from typing import Optional, List, Dict
from enum import Enum


class AgentStatus(str, Enum):
    """Agent execution status"""
    OK = "ok"
    DEGRADED = "degraded"
    FAILED = "failed"


class PipelineState(BaseModel):
    """Shared state flowing through all pipeline agents"""
    job_id: str
    raw_text: str = ""
    cleaned_text: str = ""
    simplified_text: str = ""
    transformed_chunks: List[Dict] = Field(default_factory=list)
    html_output: str = ""
    agent_statuses: Dict[str, str] = Field(default_factory=dict)
    errors: List[str] = Field(default_factory=list)
    degraded: bool = False


class UploadRequest(BaseModel):
    """Request body for direct text upload"""
    text: str = Field(..., min_length=1, max_length=1_000_000)


class JobStatus(BaseModel):
    """Response for /status/{job_id}"""
    job_id: str
    status: str  # "processing" | "complete" | "failed"
    degraded: bool
    agent_statuses: Dict[str, str]


class JobResult(BaseModel):
    """Response for /result/{job_id}"""
    job_id: str
    html: str
    degraded: bool
    errors: List[str]
    agent_statuses: Dict[str, str]


class UploadResponse(BaseModel):
    """Response for /upload"""
    job_id: str
    status: str  # "processing"
