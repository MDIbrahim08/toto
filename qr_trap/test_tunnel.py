import subprocess
cmd = [
    "ssh", "-T",
    "-o", "StrictHostKeyChecking=no",
    "-o", "UserKnownHostsFile=NUL",
    "-R", "80:127.0.0.1:5174",
    "nokey@localhost.run"
]
proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
for i in range(90):
    line = proc.stdout.readline()
    if not line:
        break
    s = line.strip()
    if s and ("http" in s or "lhr.life" in s or "tunneled" in s):
        print(f"LINE {i}: {s}")
    if "tunneled" in s:
        break
proc.terminate()
