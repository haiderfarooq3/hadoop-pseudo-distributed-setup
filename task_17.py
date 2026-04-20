#!/usr/bin/env python3
"""Lab 02 — Task 17: Verify Hadoop Installation — Method 1: jps
PDF step: Open a new Command Prompt and run `jps`. Expected processes:
  NameNode, DataNode, ResourceManager, NodeManager, (SecondaryNameNode), Jps.
macOS: identical command (jps ships with the JDK).
"""
import os
import subprocess
import sys

os.environ["JAVA_HOME"] = "/opt/homebrew/opt/openjdk@11"
os.environ["PATH"] = f"{os.environ['JAVA_HOME']}/bin:{os.environ.get('PATH', '')}"


def run(cmd: str) -> int:
    """Run a shell command, streaming its output to stdout/stderr."""
    print(f"$ {cmd}", flush=True)
    proc = subprocess.run(cmd, shell=True, executable="/bin/bash")
    return proc.returncode


def main() -> int:
    rc = 0
    rc |= run("jps")
    rc |= run('echo "---"')
    rc |= run('echo "Hadoop-specific processes:"')
    rc |= run('jps | grep -E "NameNode|DataNode|ResourceManager|NodeManager|Jps" | sort')
    return rc


if __name__ == "__main__":
    sys.exit(main())
