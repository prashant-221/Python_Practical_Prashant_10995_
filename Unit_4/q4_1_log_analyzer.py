# Name: Prashant | Roll No: 10995 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
import random
import re
from collections import Counter
from datetime import datetime, timedelta

random.seed(7)
levels = ["INFO", "WARNING", "ERROR"]
messages = {
    "INFO": ["User login successful", "Request processed successfully", "Cache refreshed", "Backup completed"],
    "WARNING": ["Disk usage high", "Slow response detected", "Retrying database connection"],
    "ERROR": ["Database connection failed", "Request timeout", "Null pointer exception in service"],
}

# 1. Generate server.log (write mode)
start = datetime(2026, 12, 1, 8, 0, 0)
with open("server.log", "w") as f:
    for i in range(25):
        lvl = random.choices(levels, weights=[6, 3, 2])[0]
        ts = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{ts} {lvl} {random.choice(messages[lvl])}\n")

# 2. Parse (read mode)
lines = words = chars = 0
severity = Counter()
word_counter = Counter()
with open("server.log", "r") as f:
    for line in f:
        lines += 1
        chars += len(line)
        words += len(line.split())
        parts = line.split(maxsplit=3)
        severity[parts[2]] += 1
        word_counter.update(w.lower() for w in re.findall(r"[A-Za-z]+", parts[3]))
top5 = word_counter.most_common(5)

# 3. Write report (write mode)
with open("report.txt", "w") as r:
    r.write("SERVER LOG ANALYSIS REPORT\n" + "=" * 30 + "\n")
    r.write(f"Total lines     : {lines}\nTotal words     : {words}\nTotal characters: {chars}\n\n")
    r.write("Severity counts:\n")
    for lvl in levels:
        r.write(f"  {lvl:<8}: {severity[lvl]}\n")
    r.write("\nTop 5 frequent words (messages):\n")
    for w, c in top5:
        r.write(f"  {w:<16}{c}\n")

# 4. Append audit (append mode)
with open("audit.txt", "a") as a:
    a.write(f"Analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

with open("report.txt") as r:
    print(r.read())
print("Files written: server.log, report.txt, audit.txt")
