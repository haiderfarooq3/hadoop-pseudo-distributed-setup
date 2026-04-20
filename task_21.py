#!/usr/bin/env python3
"""Lab 02 — Task 21: Test 3 — Upload file to HDFS
PDF step: hdfs dfs -put C:\\hadoop\\test.txt /input
macOS adaptation: local path becomes /Users/haider/hadoop-data/test.txt.
"""
import os
import subprocess
import sys

os.environ["JAVA_HOME"] = "/opt/homebrew/opt/openjdk@11"
os.environ["HADOOP_HOME"] = "/opt/homebrew/opt/hadoop/libexec"
os.environ["PATH"] = (
    f"{os.environ['HADOOP_HOME']}/bin:"
    f"{os.environ['HADOOP_HOME']}/sbin:"
    f"{os.environ['JAVA_HOME']}/bin:"
    f"{os.environ.get('PATH', '')}"
)


def run(cmd: str) -> int:
    """Run a shell command, streaming its output to stdout/stderr."""
    print(f"$ {cmd}", flush=True)
    proc = subprocess.run(cmd, shell=True, executable="/bin/bash")
    return proc.returncode


def main() -> int:
    rc = 0
    rc |= run("hdfs dfs -put -f /Users/haider/hadoop-data/test.txt /input/test.txt")
    rc |= run('echo "--- /input listing ---"')
    rc |= run("hdfs dfs -ls /input")
    rc |= run('echo "--- cat from HDFS ---"')
    rc |= run("hdfs dfs -cat /input/test.txt")
    return rc


if __name__ == "__main__":
    sys.exit(main())
