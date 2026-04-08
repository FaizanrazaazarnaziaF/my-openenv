HUNKS = [
    {
        "id": "h1",
        "language": "python",
        "diff": "- query = f\"SELECT * FROM users WHERE username = '{username}'\"\n+ query = \"SELECT * FROM users WHERE username = %s\"",
        "true_issue": "security",
        "true_severity": "critical",
        "true_fix": "Use parameterized queries to prevent SQL injection vulnerabilities.",
        "true_keywords": ["parameterized", "injection", "sql", "prevent", "vulnerability"]
    },
    {
        "id": "h2",
        "language": "python",
        "diff": "- user_input = eval(request.body)\n+ user_input = json.loads(request.body)",
        "true_issue": "security",
        "true_severity": "critical",
        "true_fix": "Replace eval with json.loads for safe parsing of user input.",
        "true_keywords": ["replace", "eval", "json.loads", "safe", "parsing", "input"]
    },
    {
        "id": "h3",
        "language": "python",
        "diff": "- DB_PASS = \"secret123\"\n+ DB_PASS = os.getenv(\"DB_PASS\")",
        "true_issue": "security",
        "true_severity": "critical",
        "true_fix": "Remove hardcoded password and read from environment variable instead.",
        "true_keywords": ["remove", "hardcoded", "password", "environment", "variable"]
    },
    {
        "id": "h4",
        "language": "python",
        "diff": "- except:\n-     pass\n+ except Exception as e:\n+     logger.error(f\"An error occurred: {e}\")",
        "true_issue": "bug",
        "true_severity": "major",
        "true_fix": "Avoid bare except. Catch specific exceptions and log them.",
        "true_keywords": ["avoid", "bare", "except", "catch", "specific", "exceptions", "log"]
    },
    {
        "id": "h5",
        "language": "python",
        "diff": "- for i in range(len(items)):\n-     if items[i] == target:\n-         return i\n+ for i in range(len(items) - 1): # off-by-one error introduced here in old code\n+     pass",
        "true_issue": "bug",
        "true_severity": "major",
        "true_fix": "Fix off-by-one error in loop iteration.",
        "true_keywords": ["fix", "error", "loop", "iteration", "bounds"]
    },
    {
        "id": "h6",
        "language": "python",
        "diff": "- return data.get('user').get('name')\n+ user = data.get('user')\n+ return user.get('name') if user else None",
        "true_issue": "bug",
        "true_severity": "major",
        "true_fix": "Add missing null check before accessing nested dictionary keys.",
        "true_keywords": ["add", "missing", "null", "check", "nested", "dictionary"]
    },
    {
        "id": "h7",
        "language": "python",
        "diff": "- result = [x for x in my_list]\n+ result = list(my_list)",
        "true_issue": "performance",
        "true_severity": "minor",
        "true_fix": "Remove unnecessary list comprehension when converting an iterable to list.",
        "true_keywords": ["remove", "unnecessary", "list", "comprehension", "converting"]
    },
    {
        "id": "h8",
        "language": "python",
        "diff": "- for item in items:\n-     val = config_dict['key']\n+ val = config_dict['key']\n+ for item in items:",
        "true_issue": "performance",
        "true_severity": "minor",
        "true_fix": "Move repeated dictionary lookup outside of the loop.",
        "true_keywords": ["move", "repeated", "dictionary", "lookup", "outside", "loop"]
    },
    {
        "id": "h9",
        "language": "python",
        "diff": "- def my_func(a,b):\n+ def my_func(a, b):",
        "true_issue": "style",
        "true_severity": "info",
        "true_fix": "Follow PEP8 spacing guidelines by adding a space after comma.",
        "true_keywords": ["follow", "pep8", "spacing", "guidelines", "space", "after", "comma"]
    },
    {
        "id": "h10",
        "language": "python",
        "diff": "- if is_valid == True:\n+ if is_valid:",
        "true_issue": "style",
        "true_severity": "minor",
        "true_fix": "Remove redundant boolean comparison == True.",
        "true_keywords": ["remove", "redundant", "boolean", "comparison"]
    },
    {
        "id": "h11",
        "language": "python",
        "diff": "- count = 0\n- def increment():\n-     global count\n-     count += 1",
        "true_issue": "bug",
        "true_severity": "major",
        "true_fix": "Avoid global variable mutation. Encapsulate state in a class or pass as argument.",
        "true_keywords": ["avoid", "global", "variable", "mutation", "encapsulate", "state", "class"]
    },
    {
        "id": "h12",
        "language": "python",
        "diff": "- result = total / count\n+ result = total / count if count != 0 else 0",
        "true_issue": "bug",
        "true_severity": "critical",
        "true_fix": "Add check for division by zero before performing division.",
        "true_keywords": ["add", "check", "division", "zero", "performing"]
    },
    {
        "id": "h13",
        "language": "python",
        "diff": "- def append_item(item, lst=[]):\n+ def append_item(item, lst=None):\n+     if lst is None:\n+         lst = []",
        "true_issue": "bug",
        "true_severity": "major",
        "true_fix": "Use None instead of mutable default argument to prevent shared state.",
        "true_keywords": ["none", "instead", "mutable", "default", "argument", "prevent", "shared", "state"]
    },
    {
        "id": "h14",
        "language": "python",
        "diff": "- s = \"\"\n- for word in words:\n-     s += word\n+ s = \"\".join(words)",
        "true_issue": "performance",
        "true_severity": "minor",
        "true_fix": "Use string join instead of loop concatenation for better performance.",
        "true_keywords": ["string", "join", "instead", "loop", "concatenation", "performance"]
    },
    {
        "id": "h15",
        "language": "python",
        "diff": "- def get_user_id(username):\n+ def get_user_id(username) -> int:",
        "true_issue": "style",
        "true_severity": "info",
        "true_fix": "Add missing type hint annotation for return value.",
        "true_keywords": ["add", "missing", "type", "hint", "annotation", "return", "value"]
    }
]

TASKS = {
    "easy_classify": {
        "hunks": ["h1", "h4", "h7", "h9", "h12"],
        "max_steps": 15,
        "difficulty": "easy",
        "required_action": "classify_issue"
    },
    "medium_severity": {
        "hunks": ["h1", "h2", "h4", "h6", "h8", "h10", "h13", "h15"],
        "max_steps": 25,
        "difficulty": "medium",
        "required_action": "suggest_fix"
    },
    "hard_write_fix": {
        "hunks": ["h1", "h2", "h3", "h4", "h5", "h6", "h8", "h10", "h11", "h12", "h13", "h14"],
        "max_steps": 40,
        "difficulty": "hard",
        "required_action": "write_fix"
    }
}
