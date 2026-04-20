#!/usr/bin/env python3
"""Lab 02 — Task 11: Configuration File 3 — hdfs-site.xml
PDF step: dfs.replication=1, dfs.namenode.name.dir=C:/hadoop/data/namenode,
          dfs.datanode.data.dir=C:/hadoop/data/datanode
macOS adaptation: name/data dirs moved to /Users/haider/hadoop-data/... (user-owned, POSIX).
"""
import subprocess
import sys

LAB_DIR = "/Users/haider/University/Bda Lab/Missing work/i221943_lab02"
HCONF = "/opt/homebrew/Cellar/hadoop/3.4.2/libexec/etc/hadoop"


def run(cmd: str) -> int:
    """Run a shell command, streaming its output to stdout/stderr."""
    print(f"$ {cmd}", flush=True)
    proc = subprocess.run(cmd, shell=True, executable="/bin/bash")
    return proc.returncode


def main() -> int:
    rc = 0
    rc |= run(f'cp "{LAB_DIR}/hdfs-site.xml" "{HCONF}/hdfs-site.xml"')
    rc |= run('echo "Installed hdfs-site.xml:"')
    rc |= run(f'cat "{HCONF}/hdfs-site.xml"')
    return rc


if __name__ == "__main__":
    sys.exit(main())
