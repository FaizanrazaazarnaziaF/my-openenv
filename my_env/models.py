from typing import Any, Dict, List, Optional
from pydantic import BaseModel, root_validator
from openenv.core.env_server.types import Action as BaseAction, Observation as BaseObservation, State as BaseState

class Action(BaseAction):
    action_type: str  # "classify_issue" | "suggest_fix" | "write_fix" | "skip"
    hunk_id: str
    issue_type: str   # "bug" | "style" | "security" | "performance" | "none"
    severity: str     # "critical" | "major" | "minor" | "info"
    suggestion: str = ""

    model_config = {"extra": "forbid"}

class Observation(BaseObservation):
    hunks: List[Dict[str, Any]] = []
    current_hunk: Optional[Dict[str, Any]] = None
    task_id: str = ""
    progress: float = 0.0
    step_count: int = 0
    last_feedback: Optional[str] = None
    
class State(BaseState):
    hunks: List[Dict[str, Any]] = []
    current_hunk_idx: int = 0
    task_id: str = ""
    scores: List[float] = []
    max_steps: int = 0
