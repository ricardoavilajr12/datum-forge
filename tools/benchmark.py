"""Time the entire release CLI including CUDA startup and raster output."""
import json, pathlib, statistics, subprocess, tempfile, time
query = subprocess.check_output(["nvidia-smi","--query-gpu=name,driver_version","--format=csv,noheader"],text=True).strip()
if not query.startswith("NVIDIA RTX A5000,") or "\n" in query:
    raise SystemExit("Benchmark requires a single RTX A5000")
binary = pathlib.Path("target/release/datum-forge").resolve(strict=True)
samples = []
for i in range(11):
    with tempfile.TemporaryDirectory() as tmp:
        start = time.perf_counter_ns()
        output = subprocess.check_output([binary],input=b'{"holes":[[35,40,20],[85,40,20]]}',cwd=tmp,timeout=60)
        elapsed = (time.perf_counter_ns()-start)/1e6
        data = json.loads(output)
        if abs(data["cuda_mass_g"]-112.97278237)>0.25 or not (pathlib.Path(tmp)/'section.pgm').is_file():
            raise ValueError("invalid raster result")
        if i:
            samples.append(elapsed)
print(json.dumps(dict(device=query,revision=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
    samples_ms=samples,median_ms=statistics.median(samples),warmups=1),indent=2))
