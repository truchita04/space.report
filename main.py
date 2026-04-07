import psutil
from datetime import datetime

# Get current date & time
now = datetime.now()

# MEMORY
memory = psutil.virtual_memory()

# DISK (Windows uses C: drive)
disk = psutil.disk_usage('C:\\')

# Prepare report text
report = f"""
MEMORY AND DISK USAGE REPORT
Generated on: {now}

---------------- MEMORY (RAM) ----------------
Total Memory : {memory.total / (1024**3):.2f} GB
Used Memory  : {memory.used / (1024**3):.2f} GB
Free Memory  : {memory.available / (1024**3):.2f} GB
Usage        : {memory.percent} %

---------------- DISK SPACE -----------------
Total Disk   : {disk.total / (1024**3):.2f} GB
Used Disk    : {disk.used / (1024**3):.2f} GB
Free Disk    : {disk.free / (1024**3):.2f} GB
Usage        : {disk.percent} %

------------------------------------------------
"""

# Create and write to file
with open("system_report.txt", "w") as file:
    file.write(report)

print("Report saved as system_report.txt")