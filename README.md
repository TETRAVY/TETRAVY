# TETRAVY

## Your Personal Cybersecurity AI Assistant

One local assistant for security, network and system checks on Windows. Ask “What’s my DNS?”, check whether Defender is on and see what’s happening to CPU and RAM while your model runs. You can do all three without juggling tools or uploading private logs.

[![Download free for Windows x64](https://img.shields.io/badge/Download_free_for_Windows_x64-14634f?style=for-the-badge)](https://github.com/TETRAVY/TETRAVY/releases/tag/1.0.9)

**Free download · $0 for every feature in preview 1.0.9.** No account, no card, no subscription and no API key. [Pricing and license status](https://tetravy.com/#pricing)

**Unsigned alpha.** [Direct ZIP](https://github.com/TETRAVY/TETRAVY/releases/download/1.0.9/TETRAVY-1.0.9-Winter-Edition-Windows-x64.zip) · [Verify before opening](#verifying-the-download) · [Requirements](#requirements) · [FAQ](#faq)

**What stays on my PC?** Local checks read your settings on this machine. Typed chat and saved history stay here. Online speech and weather are off by default. [See what optional features send](#privacy).

## ❄️ Latest release — v1.0.9 Winter Edition

[![The Tetravy holographic assistant, local chat, session counts and city globe on Windows](https://tetravy.com/winter.webp)](https://tetravy.com/winter.webp)

<!-- Add approved screenshots of Local Network, Resource Monitor and Purple Intel here. Remove personal identifiers before publishing. -->

- Type `network info` to check this PC’s IP addresses and DNS settings.
- Watch CPU history while you run a local model.
- Voice and captions are available. Voice is off by default and online speech requires internet access.
- The seasonal Santa Tracker is a simulation with 24 destinations.

As of December 28, 2026, GitHub lists 3 releases, 1 contributor and 1 star. The Windows ZIPs have 4 downloads across two versions. This count excludes checksum files.

[Latest entry](https://tetravy.com/changelog#v109) · [CHANGELOG.md](https://tetravy.com/CHANGELOG.md) · [Read the changelog](https://tetravy.com/changelog) · [Release notes](https://github.com/TETRAVY/TETRAVY/releases/tag/1.0.9)

## 🧠 Core Architecture

- 🔵 **Blue** — Check Defender and firewall status or review recent errors after a crash.
- 🔴 **Red** — Ask “my DNS” to see which servers your PC uses on your home network.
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

[Security notes and Windows warnings](https://tetravy.com/security) · No signing date has been announced.

## Privacy

- **Read locally** — Defender status, local IP addresses, DNS settings and resource use. Network checks read this PC only.
- **Stay local** — Typed chat and optional saved history. Leave online voice off to keep replies on the PC.
- **Sent on request** — Speech sends reply text to Microsoft, weather sends city coordinates to Open-Meteo, and advisory or news lookups query NVD or Google News. [Data details](https://tetravy.com/#privacy)

## Which Windows tool should I use?

If an app looks suspicious, scan it with Windows Security. Use Tetravy to check Defender status and DNS settings. For outbound connections by process, use Windows Resource Monitor.

| Windows preview or subscription | Price |
| --- | --- |
| Tetravy 1.0.9, all included features | $0 |
| [CyberAssistant.AI monthly plan](https://www.cyberassistant.ai/pricing/) | £4/month |

[Compare CyberAssistant.AI](https://tetravy.com/vs/cyberassistant) · [Compare Windows Defender](https://tetravy.com/vs/defender)

## 🚀 Development roadmap

- Make it easier to spot changes in Windows security status.
- Reduce CPU use while monitoring a PC.
- Expand the questions local chat can answer.

## 🛡️ Our mission

TETRAVY is for individual users who run their own machine. It is not an enterprise security platform and does not ship a signed installer.

I’m **Joshua Avina**. I built Tetravy for capture-the-flag challenges and bug bounty work because I wanted to check my own PC without juggling separate tools or sharing private logs.

[Project activity](https://github.com/TETRAVY/TETRAVY/commits/main/) · [Contact me through GitHub Issues](https://github.com/TETRAVY/TETRAVY/issues)

## What users say

Tried the preview? Share one sentence about your setup, what you checked and what changed. Include a first name and role you’re comfortable sharing and say whether we may quote you.

[Describe your setup and what you checked](https://github.com/TETRAVY/TETRAVY/issues/new?title=My+Tetravy+setup&body=Windows+version+and+Tetravy+version%3A%0A%0AWhat+I+wanted+to+check%3A%0A%0AWhat+I+tried+and+what+I+learned%3A%0A%0AMay+Tetravy+quote+this+publicly%3F+No%2C+unless+I+change+this+answer.%0A%0APlease+remove+IP+addresses%2C+hostnames%2C+logs+and+personal+details+before+posting.). This is public. Leave out personal details and logs.

<!-- Repeat for three approved stories: “What changed” — First name, role, date. Confirm permission before publishing each quote or avatar. -->

## FAQ

**Does anything leave my machine?**

Local checks run on this PC. Online voice sends replies to Microsoft. Weather sends city coordinates to Open-Meteo. Advisory and news searches send queries to NVD and Google News.

**What hardware do I need?**

The built-in engine runs on the CPU. You don’t need a dedicated GPU, Ollama or Python. A minimum RAM figure hasn’t been established.

**Is this a paid trial?**

No. All preview features are free. There’s no subscription to cancel.
<!-- Link the approved license here when the owner confirms usage and redistribution terms. -->

**Which Windows version should I use?**

Use Windows 11 x64 for the 1.0.9 preview. Extract the whole ZIP before opening the app.

**How do I uninstall it?**

To erase saved chat first, use `clear native memory` in the app. Close Tetravy and delete the extracted folder. Deleting that folder alone leaves separately stored chat history on your PC.

[More questions about Windows security and setup](https://tetravy.com/#docs)

[Website](https://tetravy.com/) · [Releases](https://github.com/TETRAVY/TETRAVY/releases) · [Installation guide](https://tetravy.com/#install) · [Issues](https://github.com/TETRAVY/TETRAVY/issues) · [Roadmap](https://tetravy.com/#roadmap)
