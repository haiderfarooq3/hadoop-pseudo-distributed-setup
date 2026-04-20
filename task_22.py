#!/usr/bin/env python3
"""Lab 02 — Task 22: Test 4 — Run WordCount MapReduce example
PDF step: hadoop jar %HADOOP_HOME%\\share\\hadoop\\mapreduce\\hadoop-mapreduce-examples-3.x.x.jar wordcount /input /output
macOS adaptation: $HADOOP_HOME path + forward slashes; Hadoop version 3.4.2.
Ensure /output doesn't exist (MapReduce refuses to overwrite).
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
    rc |= run("hdfs dfs -rm -r -skipTrash /output 2>/dev/null || true")
    rc |= run(
        'hadoop jar "$HADOOP_HOME/share/hadoop/mapreduce/hadoop-mapreduce-examples-3.4.2.jar" '
        "wordcount /input /output"
    )
    return rc


if __name__ == "__main__":
    sys.exit(main())
