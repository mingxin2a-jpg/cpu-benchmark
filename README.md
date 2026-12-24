# cpu-benchmark

A tiny SHA-256 throughput benchmark for comparing single-core vs
multi-core scaling on whatever machine runs it.

Run it locally:

```bash
python3 benchmark.py
```

Or trigger the **benchmark** workflow from the Actions tab; it runs the
benchmark on four parallel runners and prints each machine's specs.
