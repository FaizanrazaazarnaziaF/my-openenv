from openenv.core.env_server.interfaces import Environment
from my_env.models import Action, Observation, State
from my_env.server.tasks import TASKS, HUNKS
from my_env.server.graders import grade_step

class CodeReviewEnvironment(Environment):
    def __init__(self):
        self._state = State()
        
    def reset(self, seed=None, episode_id=None, task_id="easy_classify", **kwargs) -> Observation:
        task_config = TASKS.get(task_id, TASKS["easy_classify"])
        task_hunks = [h for h in HUNKS if h["id"] in task_config["hunks"]]
        
        # Don't expose true labels
        safe_hunks = []
        for h in task_hunks:
            safe_hunks.append({
                "id": h["id"],
                "language": h["language"],
                "diff": h["diff"]
            })
            
        self._state = State(
            episode_id=episode_id,
            step_count=0,
            task_id=task_id,
            hunks=safe_hunks,
            current_hunk_idx=0,
            scores=[],
            max_steps=task_config["max_steps"]
        )
        
        return self._make_obs()
        
    def step(self, action: Action, **kwargs) -> Observation:
        self._state.step_count += 1
        
        task_config = TASKS.get(self._state.task_id)
        if not task_config:
            return self._make_obs(done=True, reward=0.0)
            
        if self._state.current_hunk_idx >= len(self._state.hunks):
            return self._make_obs(done=True, reward=0.0)
            
        current_safe_hunk = self._state.hunks[self._state.current_hunk_idx]
        actual_hunk = next((h for h in HUNKS if h["id"] == current_safe_hunk["id"]), None)
        
        reward = grade_step(self._state.task_id, action, actual_hunk)
        self._state.scores.append(reward)
        self._state.last_feedback = f"Reward for step: {reward:.2f}"
        
        # Move to next hunk if correct hunk was addressed
        if action.hunk_id == current_safe_hunk["id"] and action.action_type != "skip":
            self._state.current_hunk_idx += 1
            
        done = False
        if self._state.current_hunk_idx >= len(self._state.hunks):
            done = True
        elif self._state.step_count >= self._state.max_steps:
            done = True
            
        return self._make_obs(done=done, reward=reward)
        
    def _make_obs(self, done=False, reward=None) -> Observation:
        return Observation(
            done=done,
            reward=reward,
            hunks=self._state.hunks,
            current_hunk=self._state.hunks[self._state.current_hunk_idx] if self._state.current_hunk_idx < len(self._state.hunks) else None,
            task_id=self._state.task_id,
            progress=self._state.current_hunk_idx / len(self._state.hunks) if len(self._state.hunks) > 0 else 0.0,
            step_count=self._state.step_count,
            last_feedback=self._state.last_feedback
        )
        
    @property
    def state(self) -> State:
        return self._state
