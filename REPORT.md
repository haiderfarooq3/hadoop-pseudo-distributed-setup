# Lab 02 — Hadoop Installation and Basic Running

- **Student:** i221943 (Haider)
- **Class:** DL2004 — Fundamentals of Big Data Analytics Lab, FAST NUCES
- **Platform:** macOS 15 (darwin, zsh) on Apple Silicon
- **Java:** OpenJDK 11.0.30 (Homebrew — `/opt/homebrew/opt/openjdk@11`)
- **Hadoop:** 3.4.2 (Homebrew — `/opt/homebrew/opt/hadoop/libexec`)
- **Mode:** Pseudo-distributed (single-node cluster on localhost)

The PDF lab manual targets Windows 10/11. macOS adaptations are documented both inline in each `task_NN_cmd.sh` header and in the **Platform adaptations** section below.

## Task matrix

| # | Task | Command | Status | Output file |
|---|---|---|---|---|
| 01 | Install JDK | `brew install openjdk@11` (verified, not reinstalled) | PASS | `task_01_output.txt` |
| 02 | Set `JAVA_HOME` | `export JAVA_HOME=/opt/homebrew/opt/openjdk@11` | PASS | `task_02_output.txt` |
| 03 | Update PATH with JDK bin | `export PATH="$JAVA_HOME/bin:$PATH"` | PASS | `task_03_output.txt` |
| 04 | Verify Java | `java -version` | PASS (openjdk 11.0.30) | `task_04_output.txt` |
| 05 | Install Hadoop | `brew install hadoop` (Homebrew ships 3.4.2) | PASS | `task_05_output.txt` |
| 06 | Windows native binaries (`winutils.exe`, `hadoop.dll`) | N/A on macOS | SKIPPED (documented) | `task_06_output.txt` |
| 07 | Set `HADOOP_HOME` | `export HADOOP_HOME=/opt/homebrew/opt/hadoop/libexec` | PASS | `task_07_output.txt` |
| 08 | Update PATH with Hadoop bin/sbin | `export PATH="$HADOOP_HOME/bin:$HADOOP_HOME/sbin:$PATH"` | PASS | `task_08_output.txt` |
| 09 | Configure `hadoop-env.sh` | `grep JAVA_HOME hadoop-env.sh` (already set by Homebrew) | PASS | `task_09_output.txt` |
| 10 | Configure `core-site.xml` | copy lab `core-site.xml` into Hadoop conf dir | PASS | `task_10_output.txt` |
| 11 | Configure `hdfs-site.xml` | copy lab `hdfs-site.xml` into Hadoop conf dir | PASS | `task_11_output.txt` |
| 12 | Configure `mapred-site.xml` | copy lab `mapred-site.xml` into Hadoop conf dir | PASS | `task_12_output.txt` |
| 13 | Configure `yarn-site.xml` | copy lab `yarn-site.xml` into Hadoop conf dir | PASS | `task_13_output.txt` |
| 14 | Format the namenode | `hdfs namenode -format -force` | PASS (storage dir successfully formatted) | `task_14_output.txt` |
| 15 | Start HDFS | `start-dfs.sh` | PASS (NameNode + DataNode + SecondaryNameNode) | `task_15_output.txt` |
| 16 | Start YARN | `start-yarn.sh` | PASS (ResourceManager + NodeManager) | `task_16_output.txt` |
| 17 | Verify via `jps` | `jps` | PASS (5 Hadoop daemons visible) | `task_17_output.txt` |
| 18 | Verify via Web UIs | `curl http://localhost:9870/`, `curl http://localhost:8088/` | PASS (HTTP 200 on both) | `task_18_output.txt` |
| 19 | Create local test file | `echo ... > /Users/haider/hadoop-data/test.txt` | PASS | `task_19_output.txt` |
| 20 | Create HDFS dirs `/user`, `/input` | `hdfs dfs -mkdir -p /user /input` | PASS | `task_20_output.txt` |
| 21 | Upload file to HDFS | `hdfs dfs -put test.txt /input/test.txt` | PASS (57 B in HDFS) | `task_21_output.txt` |
| 22 | Run WordCount | `hadoop jar hadoop-mapreduce-examples-3.4.2.jar wordcount /input /output` | PASS (job completed) | `task_22_output.txt` |
| 23 | View results | `hdfs dfs -cat /output/part-r-00000` | PASS (9 word-count lines) | `task_23_output.txt` |
| 24 | Additional commands (`-ls /`, `dfsadmin -report`, `-rm -r`) | as stated | PASS | `task_24_output.txt` |
| 25 | Stop Hadoop services | `stop-yarn.sh && stop-dfs.sh` | PASS (clean shutdown) | `task_25_output.txt` |

Screenshots: `task_NN_screenshot.png` next to each `_output.txt` (24 PNGs total — task_06 has no PNG because it is N/A on macOS, per the executor brief).

## WordCount output (final)

```
Hadoop	2
Hello	1
This	1
World	1
a	1
file	1
is	2
test	1
working	1
```

This matches the word-count example shown in the PDF (`Hadoop 2 Hello 1 This 1 World 1 a 1 file 1 is 2 test 1 working 1`).

## `jps` while cluster was up

```
74637 NameNode
75185 DataNode
75472 SecondaryNameNode
75832 ResourceManager
75974 NodeManager
(+ Jps itself)
```

## HDFS cluster health (from `hdfs dfsadmin -report`)

- Live datanodes: 1 (`127.0.0.1:9866 (localhost)`)
- Configured Capacity: 926.35 GB
- DFS Used: 973.91 KB, DFS Remaining: 682.20 GB
- Under-replicated / missing / corrupt blocks: 0 across the board

## Platform adaptations (Windows -> macOS)

| PDF (Windows) | This submission (macOS) |
|---|---|
| Download Oracle JDK 8 Windows x64 installer, accept license | `brew install openjdk@11` (JDK 8 is EoL; Hadoop 3.4.x is tested on JDK 11) |
| `C:\Program Files\Java\jdk1.8.0_XXX` | `/opt/homebrew/opt/openjdk@11` (symlink to `/opt/homebrew/Cellar/openjdk@11/11.0.30`) |
| `%JAVA_HOME%`, `%HADOOP_HOME%` (cmd-style env refs) | `$JAVA_HOME`, `$HADOOP_HOME` (POSIX env refs) |
| Environment Variables GUI (System Properties -> Advanced -> Environment Variables) | Shell `export`; for persistence add to `~/.zshrc` |
| `hadoop-env.cmd` with `set JAVA_HOME=...` | `hadoop-env.sh` with `export JAVA_HOME=...` (pre-written by Homebrew) |
| `C:\hadoop\hadoop-3.x.x\` | `/opt/homebrew/opt/hadoop/libexec` (same Apache tarball layout) |
| `C:\hadoop\hadoop-3.x.x\etc\hadoop\` (conf dir) | `/opt/homebrew/Cellar/hadoop/3.4.2/libexec/etc/hadoop/` |
| `C:/hadoop/data/namenode`, `C:/hadoop/data/datanode` | `/Users/haider/hadoop-data/namenode`, `/Users/haider/hadoop-data/datanode` (user-owned, outside the lab submission dir) |
| `winutils.exe`, `hadoop.dll` (Windows POSIX shims) | NOT APPLICABLE — Hadoop has native POSIX support on macOS/Linux. Nothing to install. |
| `start-dfs.cmd`, `start-yarn.cmd`, `stop-dfs.cmd`, `stop-yarn.cmd` | `start-dfs.sh`, `start-yarn.sh`, `stop-dfs.sh`, `stop-yarn.sh` (require passwordless SSH to `localhost`, which succeeded) |
| `mapreduce.application.classpath` using `%HADOOP_HOME%/...` | `$HADOOP_MAPRED_HOME/share/hadoop/mapreduce/*:$HADOOP_MAPRED_HOME/share/hadoop/mapreduce/lib/*` (colon-separated, Unix style) |
| `Jps` (Windows capitalization used in PDF) | `jps` (POSIX case-sensitive) |
| `netstat -ano \| findstr :PORT` (troubleshooting) | `lsof -iTCP:PORT -sTCP:LISTEN -n -P` (shown in `task_18_output.txt`) |
| Administrator cmd prompt (privilege elevation) | Not needed — user owns `/Users/haider/hadoop-data/` and the Homebrew Cellar |

## Files checked into the lab directory

- `BigData Lab Manual 2.pdf` — original manual (not modified)
- `core-site.xml`, `hdfs-site.xml`, `mapred-site.xml`, `yarn-site.xml` — the configs actually installed to `$HADOOP_HOME/etc/hadoop/`
- `hadoop-env.sh.snippet` — the live `export JAVA_HOME=` line from `hadoop-env.sh`
- `_original_configs/*.orig` — backups of the pre-change config files (safety net)
- `task_01.py` .. `task_25.py` — exact commands run for every task
- `task_01_output.txt` .. `task_25_output.txt` — captured stdout+stderr for each task
- `task_NN_screenshot.png` — terminal-style PNG screenshot (24 files; task_06 omitted per the N/A rule)
- `REPORT.md` — this report

## Cleanup performed

- Ran `stop-yarn.sh && stop-dfs.sh` in task_25; verified with `jps` (no Hadoop daemons left).
- No daemons linger, no port 3000 touched, and no files were placed inside any other lab directory (`i221943_lab06/09/10/11/12`).
