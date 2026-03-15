import subprocess
import sys

def run_cmd(cmd, cwd, out_f):
    out_f.write(f"--- Running {cmd} in {cwd} ---\n")
    try:
        res = subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True)
        out_f.write("STDOUT:\n" + res.stdout + "\n")
        out_f.write("STDERR:\n" + res.stderr + "\n")
        out_f.write("RC: " + str(res.returncode) + "\n\n")
    except Exception as e:
        out_f.write("Error: " + str(e) + "\n\n")

with open(r"d:\Hackathon\ai-vaom\errors_out.txt", "w") as f:
    run_cmd(r".venv\Scripts\flake8.exe app/", r"d:\Hackathon\ai-vaom\backend", f)
    run_cmd(r".venv\Scripts\mypy.exe app/", r"d:\Hackathon\ai-vaom\backend", f)
    run_cmd("npx next lint", r"d:\Hackathon\ai-vaom\frontend", f)
    run_cmd("npm run build", r"d:\Hackathon\ai-vaom\frontend", f)
