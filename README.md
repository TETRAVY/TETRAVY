# TETRAVY Alpha 1.0.8 — Defensive Edition
**New independent source implementation, not a recovered 1.0.7 binary.**

This project uses the original 1.0.6 desktop concept as a design reference.
The original archives have not been modified or decompiled. This new project
does not import any legacy core modules. It is a deliberately narrower
baseline for local defensive workflows.

## Included
- Dark green desktop workspace; local CPU, RAM, disk capacity and CPU frequency.
- Blue Sentinel: local resource-pressure indicators, CPU history, and the recovered Sentinel 2.0 development sensor with coverage, alerts and incidents views.
- Validation Lab: offline synthetic fixture checks, repeatable bounded runs, in-process timing, sampled process memory and optional JSON export.
- Purple Intel: manually entered advisory notes and user-selected severity.
- Geo Intelligence: city clocks using the system timezone database.
- Quantum Lab: local SHA-256 file integrity (conventional hashing only).
- Explicitly saved local notes, with deletion and no automatic conversational memory.
- Local text-to-speech for system status when the optional speech engine works.
- Minesweeper game.
- Balanced / Eco sampling and pause controls.
- Windows build script, installer project, unit tests.

## Recovered Sentinel 2.0
The sensor derives from the saved December 17 Sentinel 2.0 development kit;
the legacy installer and desktop patching scripts are not included. It is
integrated directly into this independently implemented defensive desktop.
Open Blue Sentinel and explicitly start the sensor to read selected Security,
System, Microsoft Defender and Sysmon Windows event channels. Stop requests
end collection after the current bounded query finishes. Sysmon is optional;
neither it nor any auditing configuration is installed or changed.

The sensor reports authentication anomalies, account/group changes,
service installation, security-log and protection changes, suspicious
process activity, unusual network activity and correlated local incidents.
A finding is a review signal, not proof of compromise. Channel availability
and permissions vary; Windows access errors and bounded-query warnings are
displayed in Coverage. Polling can miss events; no auto-remediation,
privilege elevation, firewall changes or external data transfer is included.

The local session summary stores a bounded number of alerts/incidents and
is overwritten on later cycles. It is located under the separate
TETRAVY-Defensive profile data directory; it is unencrypted and is not
a durable or tamper-resistant forensic record. No raw command lines,
account names or addresses are written to the session file. Session
identifiers are salted; process connection identifiers are also
pseudonymized in memory. Closing the application requests the sensor stop;
an interrupted last poll may not persist.

## Validation Lab
The separate Validation Lab workspace is idle until Run fixtures is selected.
It exercises seven fixed invented event cases covering routine activity,
authentication anomalies and correlation, endpoint protection findings,
system changes, audit integrity and duplicate evidence. Each scenario uses
a fresh detector independent of the live Sentinel session. It never queries
Windows event logs, executes system commands or performs network actions.

Choose 1, 10 or 25 repetitions; the report compares expected and observed
findings, incident counts and unique records. Export JSON writes derived
synthetic results only, requires a selected file, and will not silently
overwrite an existing file. Timing is in-process fixture ingestion;
the measured CPU time is process CPU time, and sampled RSS includes the
entire app. The results cannot estimate real-world detection accuracy,
actual Windows alert delivery latency, or live sensor resource impact.
No attack simulation framework is included.

An example 25-repeat result from the headless Linux environment is included
under reports/; actual hardware may differ.

## Not present yet
Generative AI chat, original avatar animation, live globe, external intel/news,
weather, automatic screen capture, microphone input, and chess are not restored
in this baseline. No automated offensive tools, external host discovery, or remote actions.

## Run source on Windows
Install 64-bit Python 3.12 with Tk. In a terminal in this project, create a
virtual environment, install the reviewed requirements, and run main.py:

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe main.py

The application itself makes no network calls; dependency installation
requires network access. Notes are unencrypted, stored in a separate
TETRAVY-Defensive directory under LOCALAPPDATA, and saved only when requested.
Do not place sensitive data in notes.

## Build and installer
On a Windows x64 machine, review the source and requirements before running
build-windows.ps1. The script builds a one-folder application and runs the
unit tests. Launch the executable with all supporting files retained.
After the clean Windows launch test succeeds, use Inno Setup 6 to compile
installer.iss. The resulting installer is written to release/ and adds
Start Menu and optional desktop shortcuts, with an uninstaller. It installs
only the new defensive app, not the original application or an external
AI model. Confirm licenses and dependency versions, sign the final
installer, generate its SHA-256 checksum, and test clean install, upgrade
and uninstall before public release. Retain the reviewed source and build
environment as separate backups.

## Verification status
All 20 included tests (9 core, 8 recovered synthetic sensor tests and 3 validation tests) passed, and Python syntax was checked in Linux. The legacy desktop routing test was removed because this project uses direct GUI controls instead. No live Windows event log or Decepticon engagement was performed.
Neither the graphical desktop nor optional Windows speech integration
was tested in this headless environment. The Windows application and
installer have NOT been compiled or launch-tested. This source archive
must not be described as a downloadable Windows executable.

## GitHub-hosted Windows build
This archive includes a manually triggered workflow at
.github/workflows/windows-build.yml. Extract the entire project into its own
reviewed source repository; do not overwrite your existing release history.
Push to the default branch, open Actions, select Build TETRAVY Defensive
Windows x64, and choose Run workflow. The workflow uses a Windows runner,
runs the unit tests, compiles the defensive application, validates the PE
architecture, and invokes a frozen runtime self-check (not a GUI test).
It then packages the entire one-folder app and creates SHA-256SUMS.txt.
If the runner has Inno Setup, it also compiles the installer. Download the
TETRAVY-Defensive-1.0.8-Windows-Candidate artifact from a successful run.

This workflow only uploads a candidate artifact; it does not publish a
GitHub release, request signing keys, or overwrite older versions. The
source package itself is not an executable. Review dependency licenses and
perform Windows GUI and installer tests, sign appropriate binaries, and
regenerate checksums after signing before manually uploading release assets.
The workflow was inspected and YAML-parsed, but not executed here.
