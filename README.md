# Hadoop Pseudo-Distributed Setup on macOS

This project installs Hadoop 3.4.2 on macOS via Homebrew, configures it for
pseudo-distributed (single-node) mode, formats the NameNode, starts HDFS and
YARN, runs the canonical WordCount MapReduce job on HDFS, and performs a clean
shutdown — all automated across 25 numbered Python task scripts that capture
live terminal output and screenshot evidence for each step.

![Hadoop](https://img.shields.io/badge/Hadoop-3.4.2-blue)
![Java](https://img.shields.io/badge/Java-OpenJDK_11-orange)
![Platform](https://img.shields.io/badge/Platform-macOS-lightgrey)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

---

## What's in here

Each task is a self-contained Python script that runs a shell command, captures
output, and documents the reasoning. Companion `task_NN_output.txt` and
`task_NN_screenshot.png` files provide verifiable evidence.

| Group | Tasks | What they cover |
|---|---|---|
| Environment | 01–04 | Install OpenJDK 11 via Homebrew, set `JAVA_HOME`, update `PATH`, verify `java -version` |
| Hadoop install & env | 05–08 | Install Hadoop 3.4.2 via Homebrew, set `HADOOP_HOME`, update `PATH` with bin/sbin |
| Config files | 09–13 | Edit `hadoop-env.sh`, deploy `core-site.xml`, `hdfs-site.xml`, `mapred-site.xml`, `yarn-site.xml` |
| Cluster bring-up | 14–18 | Format NameNode (`hdfs namenode -format`), start HDFS, start YARN, verify via `jps`, confirm Web UIs HTTP 200 |
| HDFS & WordCount | 19–23 | Create test file, make HDFS dirs, upload (`hdfs dfs -put`), run WordCount (`task_22.py`), view results (`task_23.py`) |
| Cleanup | 24–25 | Additional HDFS admin commands, clean `stop-yarn.sh && stop-dfs.sh` |

Other files committed:
- `core-site.xml`, `hdfs-site.xml`, `mapred-site.xml`, `yarn-site.xml` — the exact configs deployed to `$HADOOP_HOME/etc/hadoop/`
- `hadoop-env.sh.snippet` — the live `export JAVA_HOME=` line
- `_original_configs/` — backups of pre-change config files
- `REPORT.md` — task-by-task submission with full matrix
- `REVIEW.md` — independent verification pass

---

## Key results

- **Hadoop 3.4.2** installed at `/opt/homebrew/opt/hadoop/libexec` (Homebrew Cellar)
- **5 Hadoop daemons** confirmed running via `jps`: NameNode, DataNode, SecondaryNameNode, ResourceManager, NodeManager
- **Web UIs** responding HTTP 200: HDFS NameNode at `:9870`, YARN ResourceManager at `:8088`
- **WordCount output** (`hdfs dfs -cat /output/part-r-00000`):
  ```
  Hadoop  2
  Hello   1
  This    1
  World   1
  a       1
  file    1
  is      2
  test    1
  working 1
  ```
- **HDFS cluster health**: 1 live DataNode, 0 under-replicated/missing/corrupt blocks
- **Clean shutdown** confirmed — no Hadoop daemons remaining after `stop-yarn.sh && stop-dfs.sh`

---

## Platform adaptations (Windows -> macOS)

The PDF lab manual targets Windows 10/11. Every Windows step was translated for macOS:

| PDF (Windows) | This submission (macOS) |
|---|---|
| `winutils.exe`, `hadoop.dll` (POSIX shims) | Not applicable — Hadoop has native POSIX support on macOS/Linux |
| Environment Variables GUI (System Properties) | Shell `export`; persistence via `~/.zshrc` |
| `C:\hadoop\hadoop-3.x.x\` | `/opt/homebrew/opt/hadoop/libexec` |
| `C:\hadoop\...\etc\hadoop\` (conf dir) | `/opt/homebrew/Cellar/hadoop/3.4.2/libexec/etc/hadoop/` |
| `C:\tmp\hive` chmod 777 workaround | Not needed — user owns all paths under `~/hadoop-data/` |
| `start-dfs.cmd`, `start-yarn.cmd` | `start-dfs.sh`, `start-yarn.sh` (require passwordless `ssh localhost`) |
| `%JAVA_HOME%` / `%HADOOP_HOME%` (cmd-style) | `$JAVA_HOME` / `$HADOOP_HOME` (POSIX) |
| `Jps` (Windows capitalisation) | `jps` (POSIX case-sensitive) |

---

## How to reproduce

```bash
# 1. Install dependencies (macOS / Homebrew)
brew install hadoop openjdk@11

# 2. Set environment variables (add to ~/.zshrc for persistence)
export JAVA_HOME=/opt/homebrew/opt/openjdk@11
export HADOOP_HOME=/opt/homebrew/opt/hadoop/libexec
export PATH="$JAVA_HOME/bin:$HADOOP_HOME/bin:$HADOOP_HOME/sbin:$PATH"

# 3. Deploy config files from this repo into Hadoop's conf dir
CONF=$HADOOP_HOME/etc/hadoop
cp core-site.xml hdfs-site.xml mapred-site.xml yarn-site.xml "$CONF/"
# Also ensure hadoop-env.sh has: export JAVA_HOME=/opt/homebrew/opt/openjdk@11

# 4. Enable passwordless SSH to localhost (required by start-dfs.sh)
ssh-keygen -t rsa -P '' -f ~/.ssh/id_rsa
cat ~/.ssh/id_rsa.pub >> ~/.ssh/authorized_keys
chmod 0600 ~/.ssh/authorized_keys
ssh localhost   # accept the host key once

# 5. Format the NameNode (first time only)
hdfs namenode -format -force

# 6. Start the cluster
start-dfs.sh
start-yarn.sh

# 7. Verify daemons
jps
# Expected: NameNode DataNode SecondaryNameNode ResourceManager NodeManager

# 8. Run WordCount
echo "Hello World This is a Hadoop test file Hadoop is working" \
  > /tmp/test.txt
hdfs dfs -mkdir -p /user /input
hdfs dfs -put /tmp/test.txt /input/test.txt
hadoop jar \
  $HADOOP_HOME/share/hadoop/mapreduce/hadoop-mapreduce-examples-3.4.2.jar \
  wordcount /input /output
hdfs dfs -cat /output/part-r-00000

# 9. Stop the cluster
stop-yarn.sh
stop-dfs.sh
```

---

## Evidence

Every task ships with a `.py` driver, a `_output.txt` transcript, and a
`_screenshot.png`. Key screenshots:

![jps — 5 daemons running](task_17_screenshot.png)
*Task 17: `jps` output confirming all 5 Hadoop daemons are live*

![WordCount results](task_23_screenshot.png)
*Task 23: `hdfs dfs -cat /output/part-r-00000` — 9-line WordCount result*

![YARN Web UI HTTP 200](task_18_screenshot.png)
*Task 18: `curl` returning HTTP 200 for both Web UIs (:9870 and :8088)*

---

## Context

Coursework submission for **DL2004 — Fundamentals of Big Data Analytics Lab**,
FAST NUCES. See `REPORT.md` for the task-by-task submission and `REVIEW.md` for
an independent verification pass.

---

## License

Educational use — submitted as coursework. Reuse permitted for learning purposes.
