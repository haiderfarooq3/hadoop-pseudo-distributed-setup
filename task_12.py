#!/usr/bin/env python3
"""Lab 02 — Task 12: Configuration File 4 — mapred-site.xml
PDF step: Route MapReduce to YARN and set application.classpath.
macOS adaptation: classpath tokens use POSIX env syntax ($HADOOP_MAPRED_HOME).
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
    rc |= run(f'cp "{LAB_DIR}/mapred-site.xml" "{HCONF}/mapred-site.xml"')
    rc |= run('echo "Installed mapred-site.xml:"')
    rc |= run(f'cat "{HCONF}/mapred-site.xml"')
    return rc


if __name__ == "__main__":
    sys.exit(main())
