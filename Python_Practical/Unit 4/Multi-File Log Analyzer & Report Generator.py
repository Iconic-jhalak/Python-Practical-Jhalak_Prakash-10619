from datetime import datetime
from collections import Counter

sample_events = [
    ("INFO", "Server started on port 8080"),
    ("INFO", "Database connection established successfully"),
    ("WARNING", "High memory usage detected on worker node"),
    ("ERROR", "Failed to load cache from redis server"),
    ("INFO", "User authentication request processed"),
    ("INFO", "API health check passed"),
    ("WARNING", "Slow database query execution time"),
    ("ERROR", "Timeout while connecting to payment gateway"),
    ("INFO", "Scheduled backup completed"),
    ("WARNING", "Disk space below threshold on volume data"),
    ("INFO", "User session refreshed"),
    ("ERROR", "Null pointer exception in order service"),
    ("INFO", "Cache refreshed successfully"),
    ("WARNING", "Retry attempt triggered for email worker"),
    ("INFO", "Metrics exported to monitoring server"),
    ("ERROR", "Database connection lost during transaction"),
    ("INFO", "Database connection restored"),
    ("WARNING", "API rate limit approaching for client"),
    ("INFO", "Background cleanup job finished"),
    ("ERROR", "Failed to write response to client socket"),
]

# 1. Generate server.log ('w' mode)
with open("server.log", "w") as f:
    for idx, (level, msg) in enumerate(sample_events, start=1):
        f.write(f"2026-12-19 10:{idx:02d}:00 [{level}] {msg}\n")

# 2. Parse server.log ('r' mode)
lines = words = chars = 0
severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_counts = Counter()

with open("server.log", "r") as f:
    for line in f:
        lines += 1
        chars += len(line)
        tokens = line.split()
        words += len(tokens)

        for lvl in severity:
            if f"[{lvl}]" in line:
                severity[lvl] += 1

        # Count message words (skip date, time, severity tag)
        for w in tokens[3:]:
            word_counts[w.lower()] += 1

top_5 = word_counts.most_common(5)

# 3. Write formatted report to report.txt ('w' mode)
with open("report.txt", "w") as f:
    f.write("=== SERVER LOG ANALYSIS REPORT ===\n")
    f.write(f"Total Lines      : {lines}\n")
    f.write(f"Total Words      : {words}\n")
    f.write(f"Total Characters : {chars}\n\n")
    f.write("Severity Breakdown:\n")
    for lvl, cnt in severity.items():
        f.write(f"  {lvl:<8}: {cnt}\n")
    f.write("\nTop 5 Most Frequent Words:\n")
    for word, cnt in top_5:
        f.write(f"  {word:<15}: {cnt}\n")

# 4. Append execution timestamp to audit.txt ('a' mode)
with open("audit.txt", "a") as f:
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    f.write(f"[{ts}] Analyzed server.log ({lines} lines) -> report.txt generated\n")

print("Done: server.log, report.txt, and audit.txt updated.")