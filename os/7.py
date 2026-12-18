import subprocess
import sys
from pathlib import Path


def log_run(cmd, log_path, timeout=2):
    with open(log_path, "wb") as log:
        result = subprocess.run(
            cmd,
            stdout=log,
            stderr=subprocess.STDOUT,
            timeout=timeout,
            check=False,
            shell=False
        )

    return result.returncode


if __name__ == "__main__":
    py = [sys.executable, "-c"]
    code = "import sys; print('GO', flush=True); print('END', file=sys.stderr)"

    print(log_run(py + [code], "pedal.log"))
    print(Path("pedal.log").read_text(encoding="utf-8").splitlines())