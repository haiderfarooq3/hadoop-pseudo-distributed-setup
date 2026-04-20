#!/usr/bin/env python3
"""Lab 02 — Task 20: Test 2 — Create HDFS directories
PDF step: hdfs dfs -mkdir /input
macOS: identical (HDFS commands are platform-agnostic). Also create /user per
the executor's operational checklist.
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
    rc |= run("hdfs dfs -mkdir -p /user")
    rc |= run("hdfs dfs -mkdir -p /input")
    rc |= run('echo "--- HDFS root listing ---"')
    rc |= run("hdfs dfs -ls /")
    return rc


if __name__ == "__main__":
    sys.exit(main())
