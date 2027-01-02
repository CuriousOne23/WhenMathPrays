"""Multi-turn continuity component."""

from typing import Dict, Optional


class ContinuityState:
    def __init__(self):
        self.last_subject: Optional[str] = None
        self.last_response: Optional[str] = None

    def update(self, subject: Optional[str], response: str) -> Dict[str, Optional[str]]:
        if subject:
            self.last_subject = subject
        self.last_response = response
        return {"last_subject": self.last_subject, "last_response": self.last_response}
