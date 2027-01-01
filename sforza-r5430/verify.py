"""Check the frozen copy of the signs, then the key, the reading and the count."""
import hashlib, pathlib, runpy, sys
H = pathlib.Path(__file__).resolve().parent
SHA = "07e16bc183cc025f13a86ac1ecff6bcae0003d228bc0e7904fabbc18c174e179"
got = hashlib.sha256((H / "transcription_r5430.txt").read_bytes()).hexdigest()
if got != SHA:
    raise SystemExit(f"transcription_r5430.txt has changed: {got}")
sys.argv = ["decode.py", "--check"]
runpy.run_path(str(H / "decode.py"), run_name="__main__")
