"""Check the frozen copies of the signs, then the key, the readings and the counts."""
import hashlib, pathlib, runpy, sys
H = pathlib.Path(__file__).resolve().parent
SHA = {
    "r5425": "906daf3b02c09825a411a98909ed3970afb6ab9765711e96bedf4e0aa3753b00",
    "r5426": "6e09dbe9866113bc18ddddd2f7f1422b26674fac3c95e55df11fa89cc9779441",
    "r5427": "dbb17872729eb20c36dadb23e61360501643df4d9df9e89608817b90f371675e",
    "r5428": "4d4c34b8a6444a596877268669893a4545efbb72f7727d577ae1d5fa1c00c251",
    "r5429": "f254999ed2eb0bb3fa7d0df49f68932e78ffafb595c4aa5186b7f9de66847946",
    "r5430": "07e16bc183cc025f13a86ac1ecff6bcae0003d228bc0e7904fabbc18c174e179",
}
for name, want in SHA.items():
    got = hashlib.sha256((H / f"transcription_{name}.txt").read_bytes()).hexdigest()
    if got != want:
        raise SystemExit(f"transcription_{name}.txt has changed: {got}")
sys.argv = ["decode.py", "--check"]
runpy.run_path(str(H / "decode.py"), run_name="__main__")
