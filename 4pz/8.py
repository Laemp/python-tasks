import subprocess
import sys

FAST = "print(42)"
BROKEN = "raise SystemExit(7)"
SLEEPY = "import time; time.sleep(30)"


def run_robot(code, timeout):
    cmd = [sys.executable, "-c", code]
    with subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
    ) as proc:
        try:
            stdout, stderr = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.communicate()
            raise
        if proc.returncode != 0:
            raise subprocess.CalledProcessError(
                proc.returncode, cmd, output=stdout, stderr=stderr
            )
        return stdout


def demo():
    assert run_robot(FAST, timeout=3) == "42\n"

    try:
        run_robot(BROKEN, timeout=3)
    except subprocess.CalledProcessError as e:
        assert e.returncode == 7
        assert e.cmd == [sys.executable, "-c", BROKEN]
        assert e.output == ""
        assert e.stderr == ""

    try:
        run_robot(SLEEPY, timeout=0.2)
    except subprocess.TimeoutExpired:
        pass

    print("OK")


if __name__ == "__main__":
    demo()