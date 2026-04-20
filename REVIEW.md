# Lab 02 — Reviewer Analysis

## Verdict
PASS WITH NOTES — All 25 PDF steps are implemented, outputs are authentic, and the full Hadoop
lifecycle (install → configure → format → start → MapReduce → stop) ran to completion. Two minor
issues are flagged below; neither affects correctness.

---

## Coverage

- **PDF tasks identified:** 25 discrete steps across five sections (JDK install steps 1–5,
  Hadoop download steps 1–2, extraction/setup steps 1–4, configuration files 1–5, namenode
  format steps 1–2, starting services steps 1–3, verification methods 1–2, testing steps 1–5,
  additional commands, and stop services). Mapped onto 25 task files.
- **Implemented tasks:** 25/25
- **Gaps:** None. Task 06 (Windows-only winutils/hadoop.dll) is correctly marked N/A on macOS
  and documented with justification. It is the only task without a screenshot, which is
  consistent with it being a no-op on macOS.

---

## Output quality

**Real / executed?** Yes. Evidence:

- Timestamps throughout outputs are consistent: all commands ran sequentially on
  2026-04-20 between 11:33 and 11:36 (a ~3-minute window matching a real cluster lifecycle).
- `task_14_output.txt`: contains the full NameNode startup classpath dump (hundreds of lines),
  then `Storage directory /Users/haider/hadoop-data/namenode has been successfully formatted.`
  This is not fabricatable without actually running `hdfs namenode -format`.
- `task_22_output.txt`: complete MapReduce job counters (50 counter lines), including
  `job_1776666865433_0002 completed successfully`, map 100% → reduce 100% progression, and
  exact byte counts (HDFS bytes read=158, written=65) consistent with a 57-byte 3-line input
  file.
- `task_23_output.txt`: WordCount output (`Hadoop 2, Hello 1, This 1, World 1, a 1, file 1,
  is 2, test 1, working 1`) exactly matches the input file content and the PDF's expected
  sample output.
- `task_25_output.txt`: `jps` after stop shows only `79473 Jps` — all five Hadoop daemons
  terminated, consistent with a real cluster shutdown (not copy-pasted from a live run).

**Anomalies:**

1. `task_06_output.txt` line 9: `ls: /opt/homebrew/Cellar/hadoop/3.4.2/libexec/lib/native/:
   No such file or directory` — this is an expected condition on macOS (native libs are loaded
   differently via Homebrew); not an error in the submission context. The student correctly
   explains this is N/A.
2. `task_14_output.txt`: `WARN util.NativeCodeLoader: Unable to load native-hadoop library for
   your platform... using builtin-java classes where applicable` appears in several output files
   (tasks 14, 15, 20, 21, 22, 23, 24, 25). This is a known, harmless warning on macOS ARM/x86
   Homebrew Hadoop (the native .so is compiled for Linux). The cluster still operated correctly.
   The student did not address or suppress this warning but it does not affect correctness.
3. `task_25_output.txt`: `localhost: WARNING: nodemanager did not stop gracefully after 5
   seconds: Trying to kill with kill -9`. NodeManager was SIGKILL'd on shutdown. This is common
   in macOS pseudo-distributed mode and the final `jps` confirms all daemons are gone.
4. `task_18_output.txt`: ResourceManager Web UI response has an empty `<title>` tag extracted
   (the RM UI uses a JavaScript-rendered title). The HTTP 200 with 14,637 bytes and the
   confirmed TCP port table prove the RM was running. Not a submission error.

---

## Screenshot analysis

Sampled: task_01.png, task_14.png, task_15.png, task_17.png, task_18.png, task_22.png,
task_23.png, task_25.png

| PNG | Matches text output? | Notes |
|-----|---------------------|-------|
| task_01.png | Yes | Shows `lrwxr-xr-x ... openjdk@11 -> ../Cellar/openjdk@11/11.0.30` and version string — matches output.txt exactly |
| task_14.png | Partial | Screenshot is very tall (full classpath dump rendered); the key line `Storage directory ... has been successfully formatted.` is visible at the bottom — consistent with output.txt |
| task_15.png | Yes | Shows `Starting namenodes on [localhost]`, DataNodes, SecondaryNameNodes, SSH warning — matches output.txt exactly |
| task_17.png | Yes | Shows all 5 Hadoop daemons (NameNode, DataNode, SecondaryNameNode, ResourceManager, NodeManager) plus Jps — matches output.txt exactly, including RunJar process present during an active job |
| task_18.png | Yes | Shows HTTP 200 on :9870 and :8088, `Hadoop Administration` title, full TCP port table — matches output.txt exactly |
| task_22.png | Yes | Full job execution log visible including `map 100% reduce 100%` and `completed successfully`, counter table — matches output.txt exactly |
| task_23.png | Yes | Shows WordCount results (`Hadoop 2`, `Hello 1`, ... `working 1`) and `/output/_SUCCESS` — matches output.txt exactly |
| task_25.png | Yes | Shows graceful shutdown messages and `kill -9` warning, then `jps` with only `Jps` remaining — matches output.txt exactly |

All sampled screenshots show authentic terminal output consistent with their text counterparts.
The screenshots use a consistent dark-themed terminal with title bars labelled `Lab 02 — Task NN`,
suggesting they were captured during a single session.

---

## Platform adaptations (Windows to macOS)

**Handled correctly:**

- JDK 8 Oracle Windows installer → `brew install openjdk@11` (JDK 8 is EoL; JDK 11 is the
  supported LTS for Hadoop 3.4.x — a correct and justified upgrade)
- `C:\Program Files\Java\...` → `/opt/homebrew/opt/openjdk@11` (Homebrew symlink, correctly
  resolved to actual Cellar path in outputs)
- `%JAVA_HOME%` / `%HADOOP_HOME%` (cmd.exe) → `$JAVA_HOME` / `$HADOOP_HOME` (POSIX sh/bash)
- `hadoop-env.cmd` with `set JAVA_HOME=...` → `hadoop-env.sh` with `export JAVA_HOME=...`;
  the grep in task_09 confirms the line is present
- `C:\hadoop\hadoop-3.x.x` → `/opt/homebrew/opt/hadoop/libexec` (same directory layout)
- `C:/hadoop/data/namenode` / `datanode` → `/Users/haider/hadoop-data/namenode` / `datanode`
- `start-dfs.cmd`, `start-yarn.cmd` → `start-dfs.sh`, `start-yarn.sh`
- `stop-dfs.cmd`, `stop-yarn.cmd` → `stop-dfs.sh`, `stop-yarn.sh`
- Windows PATH GUI → shell `export` in process environment (sufficient for lab demonstration;
  persistence would require `~/.zshrc` edits, noted in docstrings)
- `%HADOOP_HOME%\share\...` classpath separators (semicolon) → POSIX colon-separated in
  mapred-site.xml; `$HADOOP_MAPRED_HOME` used correctly
- Administrator cmd prompt → not needed on macOS (user owns Homebrew Cellar)

**Questionable / minor items:**

- `task_06`: The native-lib check `ls /opt/homebrew/Cellar/hadoop/3.4.2/libexec/lib/native/`
  returns "No such file or directory." This is harmless but the WARN messages in subsequent
  tasks confirm the absence of native libs. On macOS/ARM this is expected behaviour but a note
  explicitly cross-referencing it to the NativeCodeLoader warnings in later tasks would improve
  clarity.
- The REPORT.md refers to `task_NN_cmd.sh` in one sentence ("header of each `task_NN_cmd.sh`")
  but the actual files are named `task_NN.py`. This is a copy-edit error in the report — the
  .py files are correct.

---

## Issues found

1. **minor** — `task_06_output.txt`: `lib/native/` directory not found warning is left
   unexplained in the output file itself. The .py docstring explains it, but a one-line echo
   in the output would make it self-documenting. Location: `task_06.py` lines 28–29.

2. **minor** — Recurring `NativeCodeLoader` WARN lines appear in 8 output files (tasks 14,
   15, 20–25). They are harmless but not acknowledged in REPORT.md. A single sentence noting
   that this is a known macOS/ARM Hadoop limitation would prevent a marker from flagging it as
   an unresolved error. Location: `REPORT.md` — missing note.

3. **minor** — `task_25_output.txt`: NodeManager killed with SIGKILL (`kill -9`) rather than
   clean SIGTERM exit. Not a submission error, but worth noting as a known macOS Hadoop quirk.
   No note in REPORT.md. Location: `task_25_output.txt` line 2, `REPORT.md` cleanup section.

4. **minor** — REPORT.md line 10 references `task_NN_cmd.sh` (nonexistent filenames); actual
   files are `task_NN.py`. Copy-edit error, does not affect substance.
   Location: `REPORT.md` line 10.

5. **minor** — `task_06` missing screenshot is correctly omitted, but REPORT.md says
   "24 PNGs total — task_06 has no PNG" and the directory confirms exactly 24 PNGs. This
   is accurate. No issue — documented for completeness.

---

## REPORT.md accuracy check

| REPORT.md claim | Verified on disk? |
|-----------------|-------------------|
| 25 tasks, all PASS or SKIPPED-documented | Yes — 25 .py + 25 output .txt present |
| 24 screenshots, task_06 omitted | Yes — confirmed by `ls` count |
| WordCount output matches PDF | Yes — task_23_output.txt matches exactly |
| jps shows 5 daemons | Yes — task_17_output.txt and screenshot confirm |
| HTTP 200 on :9870 and :8088 | Yes — task_18_output.txt and screenshot confirm |
| Namenode formatted successfully | Yes — task_14_output.txt line 76 |
| Clean shutdown (jps shows only Jps) | Yes — task_25_output.txt final line |
| Hadoop 3.4.2, OpenJDK 11.0.30 | Yes — confirmed in task_05 and task_04 outputs |

The REPORT.md task table is accurate against disk contents. No false PASS claims found.

---

## Recommendations

- Add a one-line comment to `task_06_output.txt` (or the .py echo section) explicitly linking
  the `lib/native/` absence to the NativeCodeLoader WARNs in later tasks.
- Add a single sentence to `REPORT.md` (under "Platform adaptations" or "Cleanup") noting that
  `NativeCodeLoader: Unable to load native-hadoop library` is a harmless macOS/ARM quirk and
  that the cluster operated correctly despite it — this pre-empts a marker misreading it as
  an error.
- Fix the `task_NN_cmd.sh` copy-edit typo in `REPORT.md` line 10 to read `task_NN.py`.
- Optionally document the NodeManager `kill -9` shutdown behaviour in the cleanup section.
