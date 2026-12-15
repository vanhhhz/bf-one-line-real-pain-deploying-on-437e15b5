import os

os.makedirs("/output", exist_ok=True)
out_path = os.path.join("/output", "entry.txt")
with open(out_path, "w", encoding="utf-8", newline="") as f:
    f.write("Deploying on Friday is just scheduling your weekend as an unpaid on-call internship with the bug you wrote.")
