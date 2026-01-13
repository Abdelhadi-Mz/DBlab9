import os
import subprocess
import datetime
from pathlib import Path

DB_USER = os.getenv("DB_USER", "root")
DB_PASS = os.getenv("DB_PASS", "VotreMdp")              # changé
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "universite_dev")        # changé
BACKUP_DIR = os.getenv("BACKUP_DIR", "./backups")       # changé

Path(BACKUP_DIR).mkdir(parents=True, exist_ok=True)

ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
backup_file = os.path.join(BACKUP_DIR, f"dump_{DB_NAME}_{ts}.sql")  # changé (nom dynamique)

cmd = [
    "mysqldump",
    "-u", DB_USER,
    f"-p{DB_PASS}",
    "-h", DB_HOST,
    "--routines",
    "--triggers",
    "--events",
    "--single-transaction",
    DB_NAME,
]

result = subprocess.run(cmd, stdout=open(backup_file, "w"), stderr=subprocess.PIPE, text=True)

if result.returncode != 0:
    print("Backup FAILED!")
    print(result.stderr)
else:
    print("Backup saved to:", backup_file)




diiffff no pplagiat