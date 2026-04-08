def check_keyword_overlap(true_keywords, suggestion_text):
    if not suggestion_text:
        return 0.0
    
    stopwords = {"a", "the", "is", "to", "of", "and", "or", "in", "it", "use", "with"}
    # split and clean
    suggest_words = set(suggestion_text.lower().replace(",", " ").replace(".", " ").split())
    suggest_words = suggest_words - stopwords

    overlap_count = sum(1 for kw in true_keywords if kw in suggest_words)
    return overlap_count / len(true_keywords) if true_keywords else 0.0

def grade_step(task_id, action, hunk_data):
    if not hunk_data:
        return -0.05
    # Base penalty
    if action.action_type == "skip":
        return -0.02
        
    if action.hunk_id != hunk_data["id"]:
        return -0.05
    
    # Classify score
    classify_score = 0.0
    issue_penalty = 0.0
    predicted_issue = action.issue_type
    true_issue = hunk_data["true_issue"]
    
    if predicted_issue == true_issue:
        classify_score = 1.0
    elif (predicted_issue in ["bug", "security"] and true_issue in ["bug", "security"]) or \
         (predicted_issue in ["style", "performance"] and true_issue in ["style", "performance"]):
        classify_score = 0.4
    else:
        classify_score = 0.0
        
    if true_issue in ["security", "bug"] and predicted_issue == "none":
        issue_penalty = -0.05
        classify_score = 0.0
        
    # Severity score
    severity_map = {"critical": 4, "major": 3, "minor": 2, "info": 1, "": 0, "none": 0}
    pred_sev_val = severity_map.get(action.severity, 0)
    true_sev_val = severity_map.get(hunk_data["true_severity"], 0)
    
    severity_score = 0.0
    if action.severity and action.severity != "none":
        severity_score = max(0.0, 1.0 - abs(pred_sev_val - true_sev_val) * 0.3)
        
    # Written fix score
    written_fix_score = 0.0
    if action.suggestion:
        written_fix_score += 0.1
        overlap = check_keyword_overlap(hunk_data.get("true_keywords", []), action.suggestion)
        written_fix_score += overlap * 0.7
        if len(action.suggestion) > 50:
            written_fix_score += 0.1
        if len(action.suggestion) > 120:
            written_fix_score += 0.1
        written_fix_score = min(1.0, written_fix_score)
        
    # Task weighting
    if task_id == "easy_classify":
        final_score = classify_score
    elif task_id == "medium_severity":
        final_score = (classify_score * 0.4) + (severity_score * 0.6)
    elif task_id == "hard_write_fix":
        final_score = (classify_score * 0.2) + (severity_score * 0.3) + (written_fix_score * 0.5)
    else:
        final_score = 0.0
        
    return final_score + issue_penalty
