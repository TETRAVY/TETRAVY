# TETRAVY — Your Personal Cybersecurity AI Assistant for Windows

On your own PC, ask “What’s my DNS?”, check whether Defender is on and see what’s happening to CPU and RAM while your model runs. You can do all three without juggling tools or uploading private logs.

[![Download free for Windows x64](https://img.shields.io/badge/Download_free_for_Windows_x64-14634f?style=for-the-badge)](https://github.com/TETRAVY/TETRAVY/releases/tag/1.0.9)

**Free download · $0 for every feature in preview 1.0.9.** No account, no card, no subscription and no API key. [Pricing and license status](https://tetravy.com/pricing)

**Unsigned alpha.** [Verify before opening](#verifying-the-download).

**What stays on my PC?** Local checks read your settings on this machine. Typed chat and saved history stay here. Online speech and weather are off by default. [See what optional features send](#privacy).

## ❄️ Latest release — v1.0.9 Winter Edition

[Direct ZIP](https://github.com/TETRAVY/TETRAVY/releases/download/1.0.9/TETRAVY-1.0.9-Winter-Edition-Windows-x64.zip) · [Install guide](https://tetravy.com/install) · [Requirements](#requirements) · [FAQ](#faq)

[![The Tetravy holographic assistant, local chat, session counts and city globe on Windows](https://tetravy.com/winter.webp)](https://tetravy.com/winter.webp)

*After a local chat, the center panel shows “chat request finished.” The globe shows Los Angeles with weather off.* [Enlarge the screenshot](https://tetravy.com/winter.webp)

<!-- Insert only real, redacted 1.0.9 captures here. Label the relevant field in each image.
Blue: Defender status after checking Windows Security. Caption the actual protection state.
Red: “my DNS” result. Mask IPs and hostnames. Caption which adapter was checked.
Resource: CPU history before and after starting a local model. Caption the measured change.
-->

- Type `network info` to check this PC’s IP addresses and DNS settings.
- Compare CPU history before and after you start a local model to see whether it coincides with a slowdown.
- Voice and captions are available. Voice is off by default and online speech requires internet access.
- The seasonal Santa Tracker is a simulation with 24 destinations.

**GitHub activity · December 28, 2026**

<!-- Add a verified independent listing or review here as [Publication — article title](source URL) · publication date. -->

**4 Windows ZIP downloads** · [3 releases](https://github.com/TETRAVY/TETRAVY/releases) · [1 contributor](https://github.com/TETRAVY/TETRAVY/graphs/contributors) · [1 star](https://github.com/TETRAVY/TETRAVY/stargazers)

One download of 1.0.9 and three of 1.0.5. These counts exclude checksum files and can include repeat downloads.

[Latest entry](https://tetravy.com/changelog#v109) · [CHANGELOG.md](https://tetravy.com/CHANGELOG.md) · [Read the changelog](https://tetravy.com/changelog) · [Release notes](https://github.com/TETRAVY/TETRAVY/releases/tag/1.0.9)

## 🧠 Core Architecture

- 🔵 **Blue** — Seeing “Threat service has stopped”? Check whether Defender is running before trying another fix. Review recent errors after a crash.
- 🔴 **Red** — Ask “my DNS” to check whether your PC uses the DNS servers you expected on your home network.
- 🟣 **Purple** — Look up a vulnerability and check which versions the vendor says are affected.
- ⚙️ **Resource** — Watch CPU, RAM and disk use. Open Task Manager for GPU status.
- 🌎 **Geo** — Select a city to see local time or request weather and news.
- 🧠 **Cognitive** — Check what chat remembers or clear your local history.
- ⚛️ **Quantum** — Explore a two-qubit simulation on a regular PC.

## Requirements

- **Windows 11 x64.** Extract the entire folder before opening the app.
- **Local chat.** Version 1.0.9 has a built-in rule-based engine. Ollama isn’t required.
- **Hardware.** The built-in checks run on the CPU without a dedicated GPU. Minimum RAM hasn’t been established.
- **Microphone.** Optional local speech recognition requires a separate Vosk model.

## Verifying the download

Open PowerShell in the download folder and run the following command.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\TETRAVY-1.0.9-Winter-Edition-Windows-x64.zip'
```

Compare the result with this SHA-256 from GitHub.

```text
a6dc54ae2688bc858258b1002aae58d5aad4eab8c01a640333aa94cd8f9509be
```

[Checksums for all published assets](https://tetravy.com/SHA256SUMS.txt)

Stop on mismatch. A match confirms file integrity only. There is no publisher signature. If SmartScreen warns you, inspect **More info** and choose **Don’t run** if unsure. If you trust the release, extract the entire ZIP and keep `_internal` next to `TETRAVY-1.0.9.exe`.

A code signature would let Windows verify who signed the app and whether it changed after signing. The 1.0.9 executable is unsigned. If you need a verified publisher, wait for a signed release. [Security notes and Windows warnings](https://tetravy.com/security)

<!-- Add the confirmed reason and target release for signing here and in the FAQ. -->

## Privacy

Need a zero-telemetry setup? Local checks work offline. Keep online features off and review what each one sends before enabling it.

- **Read locally** — Defender status, local IP addresses, DNS settings and resource use. Network checks read this PC only.
- **Stay local** — Typed chat and optional saved history. Leave online voice off to keep replies on the PC.
- **Sent on request** — Speech sends reply text to Microsoft, weather sends city coordinates to Open-Meteo, and advisory or news lookups query NVD or Google News. [Data details](https://tetravy.com/#privacy)

## Which Windows tool should I use?

Worried about an infostealer? Scan the file with Windows Security. Tetravy checks Defender status and DNS settings. It can’t run a second-opinion scan for malware. For outbound connections by process, use Windows Resource Monitor.

| Windows preview or subscription | Price |
| --- | --- |
| Tetravy 1.0.9, all included features | $0 |
| [CyberAssistant.AI monthly plan](https://www.cyberassistant.ai/pricing/) | £4/month |

[Compare CyberAssistant.AI](https://tetravy.com/vs/cyberassistant)

[Compare Windows Defender](https://tetravy.com/vs/defender)

[Compare PowerShell and netstat](https://tetravy.com/vs/powershell)

## 🚀 Development roadmap

- Make it easier to spot changes in Windows security status.
- Reduce CPU use while monitoring a PC.
- Expand the questions local chat can answer.

## 🛡️ Our mission

TETRAVY is for individual users who run their own machine. It is not an enterprise security platform and does not ship a signed installer.

<!-- Link Joshua's name to a confirmed public founder profile when available. -->
I’m **Joshua Avina**. I built Tetravy for capture-the-flag challenges and bug bounty work because I wanted to check my own PC without juggling separate tools or sharing private logs.

[Project activity](https://github.com/TETRAVY/TETRAVY/commits/main/) · [Contact me through GitHub Issues](https://github.com/TETRAVY/TETRAVY/issues)

## What users say

<!-- Replace the invitation with three approved one-sentence accounts from preview users. Link the dated source for each and confirm permission to publish both name and role.
1. First name, role: “What I checked and what changed.”
2. First name, role: “What I checked and what changed.”
3. First name, role: “What I checked and what changed.”
-->
Tried the preview? [Tell us what you checked and what changed](https://github.com/TETRAVY/TETRAVY/issues/new?title=My+Tetravy+preview+experience&body=This+issue+is+public.+Leave+out+logs%2C+addresses%2C+screenshots+with+private+data+and+contact+details.%0A%0AWindows+and+Tetravy+versions%3A%0A%0AOne+sentence+in+your+own+words+%E2%80%94+what+did+you+check+and+what+changed%3F%0A%0AFirst+name+and+role+for+attribution+%28optional%29%3A%0A%0AMay+Tetravy+publish+your+sentence+with+that+name+and+role+on+GitHub+and+tetravy.com%3F+No%2C+unless+I+change+this+answer+to+Yes.). One sentence is enough. GitHub issues are public. Leave out logs and private details. We’ll ask for your permission before quoting you.

## FAQ

**Does anything leave my machine?**

Local checks run on this PC. Online voice sends replies to Microsoft. Weather sends city coordinates to Open-Meteo. Advisory and news searches send queries to NVD and Google News.

**What hardware do I need?**

The built-in engine runs on the CPU. You don’t need a dedicated GPU, Ollama or Python. A minimum RAM figure hasn’t been established.

**Is this a paid trial?**

No. All preview features are free. There’s no subscription to cancel.

**Can I modify or redistribute the desktop app?**

No desktop app license has been published. [Ask the developer](https://github.com/TETRAVY/TETRAVY/issues) before modifying or redistributing the preview.
<!-- Link the approved license here when the owner confirms usage and redistribution terms. -->

**Which Windows version should I use?**

Use Windows 11 x64 for the 1.0.9 preview. Extract the whole ZIP before opening the app.

**When will the Windows build be signed?**

There’s no confirmed release date for a signed build. Check the [release notes](https://github.com/TETRAVY/TETRAVY/releases) for signing status before you download.

**How do I uninstall it?**

To erase saved chat first, use `clear native memory` in the app. Close Tetravy and delete the extracted folder. Deleting that folder alone leaves separately stored chat history on your PC.

[More questions about Windows security and setup](https://tetravy.com/#docs)

[Website](https://tetravy.com/) · [Documentation index](https://tetravy.com/llms.txt) · [Releases](https://github.com/TETRAVY/TETRAVY/releases) · [Installation guide](https://tetravy.com/install) · [Issues](https://github.com/TETRAVY/TETRAVY/issues) · [Roadmap](https://tetravy.com/#roadmap)
