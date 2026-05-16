"""Data models for questions and answers"""

from dataclasses import dataclass


@dataclass
class Answer:
    """Represents an answer with header, body, and associated file"""
    
    title: str
    body_text: str
    filename: str


@dataclass
class Question:
    """Represents a question with possible answers"""
    
    title: str
    question_text: str
    answers: dict[str, Answer|"Question"]
    filename: str | None = None
