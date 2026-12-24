#!/usr/bin/env python3
"""Tiny CPU benchmark: report machine specs and SHA-256 throughput.

Run locally or in CI to compare single-core vs multi-core scaling.
"""
import hashlib
import multiprocessing as mp
import os
import platform
import time

BLOCK = b"x" * 65536
ITERS = 20000  # ~1.31 GB hashed per worker


def work(_):
    h = hashlib.sha256()
    for _ in range(ITERS):
        h.update(BLOCK)
    return h.hexdigest()[:8]


def bench(workers):
    t0 = time.perf_counter()
    if workers == 1:
        work(0)
    else:
        with mp.Pool(workers) as pool:
            pool.map(work, range(workers))
    dt = time.perf_counter() - t0
    gb = workers * ITERS * len(BLOCK) / 1e9
    print(f"workers={workers} time={dt:.2f}s throughput={gb / dt:.2f} GB/s")
    return gb / dt


def main():
    print(f"platform: {platform.platform()}")
    print(f"cpu count (os.cpu_count): {os.cpu_count()}")
    try:
        with open("/proc/cpuinfo") as f:
            for line in f:
                if line.startswith("model name"):
                    print(f"cpu model: {line.split(':', 1)[1].strip()}")
                    break
        with open("/proc/meminfo") as f:
            for line in f:
                if line.startswith(("MemTotal", "MemAvailable", "Balloon")):
                    print(line.strip())
    except OSError:
        pass
    single = bench(1)
    cores = os.cpu_count() or 1
    if cores > 1:
        multi = bench(cores)
        print(f"scaling: {multi / single:.2f}x on {cores} workers")


if __name__ == "__main__":
    main()
