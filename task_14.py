#!/usr/bin/env python3
"""Lab 02 — Task 14: Format the Namenode
PDF step: Run `hdfs namenode -format` in an Administrator cmd prompt.
macOS: no admin prompt needed; -force skips the interactive confirmation.
Clean any stale state (first-time format only; see PDF's Issue 2).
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
    rc |= run("rm -rf /Users/haider/hadoop-data/namenode/* /Users/haider/hadoop-data/datanode/*")
    rc |= run("hdfs namenode -format -force")
    return rc


if __name__ == "__main__":
    sys.exit(main())
