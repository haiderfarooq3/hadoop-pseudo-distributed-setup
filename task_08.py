#!/usr/bin/env python3
"""Lab 02 — Task 08: Update PATH variable with Hadoop dirs
PDF (Windows) step: add %HADOOP_HOME%\\bin and %HADOOP_HOME%\\sbin to Path.
macOS adaptation: prepend $HADOOP_HOME/bin and $HADOOP_HOME/sbin to PATH.
(Homebrew already symlinks `hadoop`, `hdfs`, etc. into /opt/homebrew/bin, but we
still export the vars so `start-dfs.sh`/`start-yarn.sh` can be called directly.)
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
    rc |= run('echo "PATH now contains Hadoop dirs."')
    rc |= run('echo "which hadoop: $(which hadoop)"')
    rc |= run('echo "which hdfs:   $(which hdfs)"')
    rc |= run('echo "which start-dfs.sh: $(which start-dfs.sh)"')
    rc |= run('echo "which start-yarn.sh: $(which start-yarn.sh)"')
    return rc


if __name__ == "__main__":
    sys.exit(main())
