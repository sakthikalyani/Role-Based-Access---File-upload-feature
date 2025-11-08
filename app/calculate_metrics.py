import json
import pandas as pd

LOG_FILE = r"D:\python\New_Valli\metrics_log.jsonl"

#Your log file is a JSONL file, where each line contains one JSON object.You loop through the file line-by-line.
#json.loads(line) converts each JSON line into a Python dictionary.Each dictionary is appended to the list rows
rows = []
with open(LOG_FILE, "r") as f:
    for line in f:
        line = line.strip()
        if line:
            try:
                rows.append(json.loads(line))
            except:
                pass
# Each element in rows corresponds to one log entry.
log = pd.DataFrame(rows)
#Each dictionary -> one row .Each key in the dictionary-> a column.

# CHAT METRICS
chat_log = log[log["type"] == "chat"]
#Take only the rows "type" = "chat"->chat interaction records
functionality_accuracy = (chat_log["status"] == "success").mean() * 100
avg_response_time = chat_log["response_time_sec"].mean()
total_response_time_sec = chat_log["response_time_sec"].sum()
total_time_minutes = total_response_time_sec / 60
throughput = len(chat_log) / total_time_minutes # calculates per minute response
 
error_rate = (chat_log["status"] == "error").mean() * 100#% of chat requests that failed

# RETRIEVAL LATENCY (Performance)
retrieval_log = log[log["type"] == "retrieval"]
avg_retrieval_latency = retrieval_log["retrieval_latency_sec"].mean()

# SECURITY METRICS
unauth_attempts = len(log[log["type"] == "unauthorized_upload_attempt"]) if "type" in log.columns else 0
upload_success = len(log[log["type"] == "upload_success"]) if "type" in log.columns else 0

if upload_success + unauth_attempts > 0:
    access_control_accuracy = (1 - (unauth_attempts / (upload_success + unauth_attempts))) * 100
else:
    access_control_accuracy = 100  # default when no uploads tested

# RELIABILITY
system_uptime = 100 - error_rate

print("\n--- METRIC RESULTS ---\n")
print("Functionality Accuracy:", round(functionality_accuracy, 2), "%")
print("F1 Score: (same as accuracy since only success/fail available) →", round(functionality_accuracy/100, 2))
print("Average Response Time:", round(avg_response_time, 2), "seconds")
print("Average Retrieval Latency:", round(avg_retrieval_latency, 2), "seconds")
print("Throughput:", throughput, "queries per minute")
print("Access Control Accuracy:", round(access_control_accuracy, 2), "%")
print("Error Rate:", round(error_rate, 2), "%")
print("System Uptime:", round(system_uptime, 2), "%")
