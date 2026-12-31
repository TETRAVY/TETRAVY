# Tetravy Desktop for macOS and Windows

Tetravy is a free personal cybersecurity assistant for **Apple silicon Macs** and **Windows 11 x64 PCs with AVX2**. Chat with a local AI model, explore security questions and let Tetravy walk across your desktop while you work.

[Watch the walking demo](https://tetravy.com/walk.mp4) · [Explore seven interactive demos](https://tetravy.com/#capabilities) · [Try Tetravy Mini in your browser](https://mini.tetravy.com/)

## Download Tetravy Desktop 1.1.0 · December 31, 2026

Both builds include the local model. No account or API key is required. [Release notes](https://github.com/TETRAVY/TETRAVY/releases/tag/1.1.0) · [Pricing and license status](https://tetravy.com/pricing)

| Platform | Download | Before you start |
| --- | --- | --- |
| Mac with Apple silicon | [Mac ZIP](https://github.com/TETRAVY/TETRAVY/releases/download/1.1.0/Tetravy-1.1.0-Mac-arm64.zip) | Ad hoc signed and unnotarized. Intel Macs are unsupported. |
| Windows 11 x64 with AVX2 | [Tetravy.exe](https://github.com/TETRAVY/TETRAVY/releases/download/1.1.0/Tetravy.exe) | Unsigned standalone app. |

[Verify your download](#verifying-the-download) before opening it. GitHub’s automatic source archives don’t include the app. [Check system requirements](https://tetravy.com/requirements).

**Before you open the app:** Neither build has a verified publisher. macOS Gatekeeper blocked the Mac build in our test. It has no Apple Developer ID signature and hasn’t been submitted for notarization. Windows SmartScreen may warn about the unsigned EXE. If you’re unsure, keep your protections enabled and use [Mini](https://mini.tetravy.com/) instead.

## Meet the desktop companion

Minimize the dashboard to let Tetravy walk across your desktop. Click her to park, then right-click to change gear.

## Getting started on Mac and Windows

On either platform, try asking “What does DNS do?” in local chat. You can explore the concept without sharing any network details.

### macOS · Apple silicon

- Follow the [Mac installation guide](https://tetravy.com/install#mac) to check the ZIP in Terminal before extracting `Tetravy.app`.
- To see what’s using your Mac’s CPU or memory, open Activity Monitor. Compare usage before and after a local chat.
- Screen monitoring needs macOS Screen Recording permission. Audio, screen capture and desktop behavior still need more testing on physical Macs.

### Windows 11 · x64 with AVX2

- Follow the [Windows installation guide](https://tetravy.com/install#windows) to check `Tetravy.exe` in PowerShell.
- Type `network info` in Tetravy to see this computer’s IP addresses and DNS settings.
- Check Defender status in Blue Core. Use Task Manager to compare CPU and memory use before and after a local chat.

<details>
<summary>Earlier Windows screenshot</summary>

[![The Tetravy holographic assistant, local chat, session counts and city globe on Windows](https://tetravy.com/winter.webp)](https://tetravy.com/winter.webp)

*Earlier version (1.0.9). After a local chat, the center panel shows “chat request finished.” The globe shows Los Angeles with weather off.* [Enlarge the screenshot](https://tetravy.com/winter.webp)

<!-- Insert only real, redacted 1.0.9 captures here. Label the relevant field in each image.
Blue: Defender status after checking Windows Security. Caption the actual protection state.
Red: “my DNS” result. Mask IPs and hostnames. Caption which adapter was checked.
Resource: CPU history before and after starting a local model. Caption the measured change.
-->

</details>

[Release notes](https://github.com/TETRAVY/TETRAVY/releases/tag/1.1.0) · [All releases](https://github.com/TETRAVY/TETRAVY/releases)

## 🧠 Core Architecture

- 🔵 **Blue (Windows)** — Seeing “Threat service has stopped”? Check whether Defender is running before trying another fix. Review recent errors after a crash.
- 🔴 **Red (Windows DNS example)** — Ask “my DNS” to check whether your PC uses the DNS servers you expected on your home network.
- 🟣 **Purple** — Look up a vulnerability and check which versions the vendor says are affected.
- ⚙️ **Resource** — Explore CPU, RAM and disk usage. For per-app details, use Activity Monitor on macOS or Task Manager on Windows.
- 🌎 **Geo** — Select a city to see local time or request weather and news.
- 🧠 **Cognitive** — Check what chat remembers or clear your local history.
- ⚛️ **Quantum** — Explore a two-qubit simulation on a regular PC.

## System requirements

- **macOS** on an Apple silicon Mac (M-series). Intel Macs are unsupported.
- **Windows 11 x64** with an AVX2-capable CPU.
- **Local chat.** Python and the model are included. No separate Ollama installation is required.
- **Hardware.** The built-in checks run on the CPU without a dedicated GPU. Minimum RAM hasn’t been established.
- **Windows microphone.** Optional local speech recognition requires a separate Vosk model.

## Verifying the download

Open [1.1.0 SHA256SUMS.txt](https://github.com/TETRAVY/TETRAVY/releases/download/1.1.0/SHA256SUMS.txt). In the folder where you saved the download, run the command for your platform.

**Windows PowerShell**

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\Tetravy.exe'
```

**Mac Terminal**

```sh
shasum -a 256 "Tetravy-1.1.0-Mac-arm64.zip"
```

Compare the result with the entry for the same filename. Stop if they differ. A match confirms file integrity only. [Compare your checksum in the browser](https://tetravy.com/install) or [read the security notes](https://tetravy.com/security).

## Privacy

Monitoring reads a selected screen area and requires Screen Recording permission on Mac. Ava sends reply text online for speech. Right-click **Voice** to switch to your system voice.

Local checks work offline. Keep online features off and review what each one sends before enabling it.

- **Windows checks** — Defender status, local IP addresses, DNS settings and resource use. Network checks read this computer only.
- **Stay local** — Typed chat and optional saved history. Leave online voice off to keep replies on your Mac or PC.
- **Sent on request** — Speech sends reply text to Microsoft, weather sends city coordinates to Open-Meteo, and advisory or news lookups query NVD or Google News. [Data details](https://tetravy.com/#privacy)

## Which tool should I use on Mac or Windows?

On macOS, open **System Settings → Network** and select a network service, then **Details → DNS**. On Windows, ask Tetravy `my dns`. [Compare tools for both platforms](https://tetravy.com/#compare).

**Windows security:** Worried about an infostealer? Scan the file with Windows Security. Tetravy checks Defender status and DNS settings. It can’t run a second-opinion scan for malware. For outbound connections by process, use Windows Resource Monitor.

| Windows software | Price |
| --- | --- |
| Tetravy 1.1.0, all included features | $0 |
| [CyberAssistant.AI monthly plan](https://www.cyberassistant.ai/pricing/) | £4/month |

[Compare CyberAssistant.AI](https://tetravy.com/vs/cyberassistant)

[Compare Windows Defender](https://tetravy.com/vs/defender)

[Compare PowerShell and netstat](https://tetravy.com/vs/powershell)

For the earlier Windows EXE or ZIP, see [1.0.10 standalone](https://github.com/TETRAVY/TETRAVY/releases/tag/1.0.10) and use that release’s checksums.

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

<!-- Replace the invitation with three approved one-sentence accounts from users. Link the dated source for each and confirm permission to publish both name and role.
1. First name, role: “What I checked and what changed.”
2. First name, role: “What I checked and what changed.”
3. First name, role: “What I checked and what changed.”
-->
[Read or write a Mac, Windows or Mini review](https://tetravy.com/reviews). Reviews are public. Leave out personal information, network addresses and logs.

Tried Tetravy? [Tell us what you checked and what changed](https://github.com/TETRAVY/TETRAVY/issues/new?title=My+Tetravy+experience&body=This+issue+is+public.+Leave+out+logs%2C+addresses%2C+screenshots+with+private+data+and+contact+details.%0A%0ADevice+and+Tetravy+versions%3A%0A%0AOne+sentence+in+your+own+words+%E2%80%94+what+did+you+check+and+what+changed%3F%0A%0AFirst+name+and+role+for+attribution+%28optional%29%3A%0A%0AMay+Tetravy+publish+your+sentence+with+that+name+and+role+on+GitHub+and+tetravy.com%3F+No%2C+unless+I+change+this+answer+to+Yes.). One sentence is enough. GitHub issues are public. Leave out logs and private details. We’ll ask for your permission before quoting you.

## FAQ

**Does anything leave my machine?**

If you previously paired a device, select **Forget phone** to revoke its access. Local checks run on your Mac or PC. Online voice sends replies to Microsoft. Weather sends city coordinates to Open-Meteo. Advisory and news searches send queries to NVD and Google News.

**What hardware do I need?**

The built-in engine runs on the CPU. You don’t need a dedicated GPU, Ollama or Python. A minimum RAM figure hasn’t been established.

**Is this a paid trial?**

No. All included features are free. There’s no subscription to cancel.

**Can I modify or redistribute the desktop app?**

No desktop app license has been published. [Ask the developer](https://github.com/TETRAVY/TETRAVY/issues) before modifying or redistributing the app.
<!-- Link the approved license here when the owner confirms usage and redistribution terms. -->

**Which Mac version should I use?**

Choose the Apple silicon arm64 ZIP. Windows-only checks such as Microsoft Defender status aren’t available on macOS.

**Which Windows version should I use?**

Use Windows 11 x64 with AVX2 support. Tetravy 1.1.0 runs directly from the EXE.

**When will the Windows build be signed?**

There’s no confirmed release date for a signed build. Check the [release notes](https://github.com/TETRAVY/TETRAVY/releases) for signing status before you download.

**How do I uninstall Tetravy on Mac or Windows?**

To erase saved chat first, use `clear native memory` in the app. Close Tetravy, then remove `Tetravy.app` on Mac or `Tetravy.exe` on Windows. Deleting the app alone leaves separately stored chat history on your computer.

[More questions about Mac and Windows setup](https://tetravy.com/#docs)

[Website](https://tetravy.com/) · [Documentation index](https://tetravy.com/llms.txt) · [Releases](https://github.com/TETRAVY/TETRAVY/releases) · [Installation guide](https://tetravy.com/install) · [Issues](https://github.com/TETRAVY/TETRAVY/issues) · [Roadmap](https://tetravy.com/#roadmap)
