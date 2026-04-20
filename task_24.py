#!/usr/bin/env python3
"""Lab 02 — Task 24: Additional Useful Commands
PDF step: hdfs dfs -ls /  |  hdfs dfsadmin -report  |  hdfs dfs -rm -r /output
macOS: all identical.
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
    rc |= run('echo "=== hdfs dfs -ls / ==="')
    rc |= run("hdfs dfs -ls /")
    rc |= run("echo")
    rc |= run('echo "=== hdfs dfsadmin -report ==="')
    rc |= run("hdfs dfsadmin -report")
    rc |= run("echo")
    rc |= run('echo "=== hdfs dfs -rm -r /output (demo delete) ==="')
    rc |= run("hdfs dfs -rm -r /output")
    rc |= run("echo")
    rc |= run('echo "=== hdfs dfs -ls / (after delete) ==="')
    rc |= run("hdfs dfs -ls /")
    return rc


if __name__ == "__main__":
    sys.exit(main())
