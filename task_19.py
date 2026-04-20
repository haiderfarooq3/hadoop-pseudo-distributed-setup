#!/usr/bin/env python3
"""Lab 02 — Task 19: Test 1 — Create a Test File
PDF (Windows) step: echo Hello Hadoop World > C:\\hadoop\\test.txt (+ two more echos).
macOS adaptation: same echos but pointed at /Users/haider/hadoop-data/test.txt
(Windows C:\\hadoop\\ -> /Users/haider/hadoop-data/).
"""
import subprocess
import sys


def run(cmd: str) -> int:
    """Run a shell command, streaming its output to stdout/stderr."""
    print(f"$ {cmd}", flush=True)
    proc = subprocess.run(cmd, shell=True, executable="/bin/bash")
    return proc.returncode


def main() -> int:
    rc = 0
    rc |= run('echo "Hello Hadoop World" >  /Users/haider/hadoop-data/test.txt')
    rc |= run('echo "This is a test file" >> /Users/haider/hadoop-data/test.txt')
    rc |= run('echo "Hadoop is working"   >> /Users/haider/hadoop-data/test.txt')
    rc |= run('echo "test.txt contents:"')
    rc |= run("cat /Users/haider/hadoop-data/test.txt")
    return rc


if __name__ == "__main__":
    sys.exit(main())
