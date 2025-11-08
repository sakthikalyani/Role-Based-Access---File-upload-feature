import json

LOG_FILE = "metrics_log.jsonl"

def log_metrics(data):
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(data) + "\n")
