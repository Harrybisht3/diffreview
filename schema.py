"""Day 3: structured output. Not wired into the CLI yet; that's your task."""
from typing import Literal

from pydantic import BaseModel


class Finding(BaseModel):
    file: str
    line: int | None = None
    severity: Literal["critical", "major", "minor", "nit"]
    category: str  # lifecycle, threading, null-safety, performance, security...
    issue: str
    suggestion: str


class Review(BaseModel):
    summary: str
    findings: list[Finding]
