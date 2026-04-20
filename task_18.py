#!/usr/bin/env python3
"""Lab 02 — Task 18: Verify Hadoop Installation — Method 2: Web UIs
PDF step: Browse to http://localhost:9870 (NameNode) and http://localhost:8088 (RM).
macOS: identical URLs — we probe them with curl (follow redirects) and capture HTTP status + title.
"""
import subprocess
import sys


def run(cmd: str) -> int:
    """Run a shell command, streaming its output to stdout/stderr."""
    print(f"$ {cmd}", flush=True)
    proc = subprocess.run(cmd, shell=True, executable="/bin/bash")
    return proc.returncode


def main() -> int:
    rc = 0
    rc |= run('echo "=== NameNode Web UI (http://localhost:9870) ==="')
    rc |= run(
        "curl -s -L -o /tmp/nn.html "
        '-w "final URL: %{url_effective}\\nHTTP %{http_code}  bytes=%{size_download}\\n" '
        "http://localhost:9870/"
    )
    rc |= run(
        "echo \"title:\"; "
        "/usr/bin/perl -ne 'print \"$1\\n\" if /<title>(.*?)<\\/title>/i' /tmp/nn.html | head -1"
    )
    rc |= run(
        "echo \"snippet:\"; "
        "/usr/bin/perl -ne 'print if /Overview|Hadoop|Live Nodes|Cluster ID|Version/' /tmp/nn.html "
        "| sed -e 's/<[^>]*>//g' -e 's/^[[:space:]]*//' | grep -v '^$' | head -8"
    )
    rc |= run("echo")
    rc |= run('echo "=== ResourceManager Web UI (http://localhost:8088) ==="')
    rc |= run(
        "curl -s -L -o /tmp/rm.html "
        '-w "final URL: %{url_effective}\\nHTTP %{http_code}  bytes=%{size_download}\\n" '
        "http://localhost:8088/"
    )
    rc |= run(
        "echo \"title:\"; "
        "/usr/bin/perl -ne 'print \"$1\\n\" if /<title>(.*?)<\\/title>/i' /tmp/rm.html | head -1"
    )
    rc |= run("echo")
    rc |= run('echo "=== Listening TCP ports of Hadoop daemons ==="')
    rc |= run(
        "lsof -iTCP -sTCP:LISTEN -n -P 2>/dev/null | grep -E 'java' "
        "| grep -E ':9870|:8088|:9000|:9864|:9866|:9867|:8040|:8042|:8030|:8031|:8032|:8033' "
        "| awk '{print $1, $2, $9}' | sort -u"
    )
    return rc


if __name__ == "__main__":
    sys.exit(main())
