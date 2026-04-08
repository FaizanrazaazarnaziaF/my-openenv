import os
import json
import time
from openai import OpenAI
import requests

API_KEY      = os.getenv("HF_TOKEN") or os.getenv("API_KEY")
API_BASE_URL = os.getenv("API_BASE_URL", "https://router.huggingface.co/v1")
MODEL_NAME   = os.getenv("MODEL_NAME", "Qwen/Qwen2.5-72B-Instruct")
ENV_URL      = os.getenv("ENV_URL", "http://localhost:7860")

def run_task(task_id):
    client = OpenAI(api_key=API_KEY, base_url=API_BASE_URL)
    
    print(f"[START] task={task_id} env=code-review-env model={MODEL_NAME}", flush=True)
    
    # Wait for environment to be ready
    for _ in range(30):
        try:
            health = requests.get(f"{ENV_URL}/health").status_code
            if health == 200:
                break
        except requests.exceptions.ConnectionError:
            time.sleep(1)
            
    # Reset
    resp = requests.post(f"{ENV_URL}/reset", json={"task_id": task_id, "episode_id": "ep1"})
    obs = resp.json()
    
    done = obs.get("done", False)
    step = 0
    rewards = []
    
    while not done:
        step += 1
        current_hunk = obs.get("current_hunk")
        if not current_hunk:
            action = {"action_type": "skip", "hunk_id": "", "issue_type": "none", "severity": "none", "suggestion": ""}
        else:
            hunk_id = current_hunk["id"]
            diff = current_hunk["diff"]
            
            prompt = f"""
            You are reviewing a code diff chunk. Return a JSON with the following fields:
            {{ "action_type": "write_fix", "hunk_id": "{hunk_id}", "issue_type": "<issue>", "severity": "<severity>", "suggestion": "<fix>" }}
            Issue types: bug, style, security, performance, none
            Severity: critical, major, minor, info
            Diff:
            {diff}
            Output only raw JSON, no Markdown.
            """
            
            messages = [{"role": "system", "content": "Return ONLY valid JSON, no markdown, no preamble."},
                        {"role": "user", "content": prompt}]
            try:
                response = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=messages,
                    temperature=0.0
                )
                content = response.choices[0].message.content.strip()
                if content.startswith("```json"):
                    content = content[7:-3]
                if content.startswith("```"):
                    content = content[3:-3]
                action = json.loads(content)
            except Exception as e:
                action = {"action_type": "skip", "hunk_id": hunk_id, "issue_type": "none", "severity": "none", "suggestion": ""}

        resp = requests.post(f"{ENV_URL}/step", json={"action": action})
        obs = resp.json()
        reward = obs.get("reward", 0.0)
        rewards.append(reward)
        done = obs.get("done", False)
        err = "null"
        
        compact_action = f"{action.get('action_type', 'none')}('{action.get('hunk_id', '')}','{action.get('issue_type', 'none')}')"
        print(f"[STEP] step={step} action={compact_action} reward={reward:.2f} done={str(done).lower()} error={err}", flush=True)
    
    total_score = sum(rewards) / len(rewards) if rewards else 0.0
    rewards_str = ",".join([f"{r:.2f}" for r in rewards])
    print(f"[END] success=true steps={step} score={total_score:.3f} rewards={rewards_str}", flush=True)

if __name__ == "__main__":
    for t in ["easy_classify", "medium_severity", "hard_write_fix"]:
        run_task(t)
