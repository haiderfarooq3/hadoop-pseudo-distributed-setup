#!/usr/bin/env python3
"""Lab 02 — Task 23: Test 5 — View WordCount Results
PDF step: hdfs dfs -cat /output/part-r-00000
macOS: identical command.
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
    rc |= run('echo "--- /output listing ---"')
    rc |= run("hdfs dfs -ls /output")
    rc |= run("echo")
    rc |= run('echo "--- part-r-00000 contents ---"')
    rc |= run("hdfs dfs -cat /output/part-r-00000")
    return rc


if __name__ == "__main__":
    sys.exit(main())
