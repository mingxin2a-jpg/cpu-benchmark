import hashlib, os, platform, socket, time

shard = os.environ.get("SHARD", "?")
shards = os.environ.get("SHARDS", "?")
print(f"hello from shard {shard} of {shards}")
print(f"hostname: {socket.gethostname()}")
print(f"platform: {platform.platform()}")
print(f"cpu count: {os.cpu_count()}")
try:
    for line in open("/proc/meminfo"):
        if line.startswith(("MemTotal", "MemAvailable")):
            print(line.strip())
except OSError:
    pass
data = b"x" * 65536
start = time.time()
for _ in range(5000):
    hashlib.sha256(data).hexdigest()
print(f"small compute done in {time.time()-start:.2f}s")
print("TASK_OK")
