# Tetravy Desktop

Tetravy is a personal cybersecurity assistant with local chat and a desktop companion. On Windows, ask “What’s my DNS?”, check Defender status or watch CPU and memory use while a model runs.

## Download 1.0.10 Preview 16

Both desktop downloads include the local chat model. The preview is free. [Release notes](https://github.com/TETRAVY/TETRAVY/releases/tag/1.0.10-preview.16) · [Pricing and license status](https://tetravy.com/pricing)

| Platform | Download | Before you start |
| --- | --- | --- |
| Windows 11 x64 with AVX2 | [Tetravy.exe](https://github.com/TETRAVY/TETRAVY/releases/download/1.0.10-preview.16/Tetravy.exe) | Unsigned standalone app. The version inside the app may still say Preview 15. |
| Mac with Apple silicon | [Mac ZIP](https://github.com/TETRAVY/TETRAVY/releases/download/1.0.10-preview.16/Tetravy-1.0.10-Mac-Preview-arm64.zip) | Extract the ZIP to find `Tetravy.app`. Intel Macs are unsupported. |
| iPhone | [Open Tetravy Mini](https://tetravy-mini-pocket.nifty-wand-6372.chatgpt.site/) | Separate web app. Pair it with your desktop over the same home Wi-Fi. |

[Verify your download](#verifying-the-download) before opening it. GitHub’s automatic source archives don’t include the app. For the earlier Windows EXE or ZIP, see [1.0.10 standalone](https://github.com/TETRAVY/TETRAVY/releases/tag/1.0.10-preview.16) and use that release’s checksums.

**First Mac preview.** The app has an ad hoc signature and lacks Apple Developer ID signing and notarization. macOS may block it. Some Windows tools are unavailable on Mac. Audio, screen capture, pairing and desktop behavior still need testing on physical Macs.

## Meet the desktop companion

Minimize the dashboard to let Tetravy walk across your desktop. Click her to park, then right-click to change gear or choose **Link to Mini**.

To pair an iPhone, open Mini and compare the certificate fingerprint and pairing code on both devices. Approve only if both match. Choose what to share and review any captured text first. Pairing can resume when you reopen Tetravy. Select **Forget phone** to revoke access.

## Windows walkthrough

[![The Tetravy holographic assistant, local chat, session counts and city globe on Windows](https://tetravy.com/winter.webp)](https://tetravy.com/winter.webp)

*Earlier preview (1.0.9). After a local chat, the center panel shows “chat request finished.” The globe shows Los Angeles with weather off.* [Enlarge the screenshot](https://tetravy.com/winter.webp)

<!-- Insert only real, redacted 1.0.9 captures here. Label the relevant field in each image.
Blue: Defender status after checking Windows Security. Caption the actual protection state.
Red: “my DNS” result. Mask IPs and hostnames. Caption which adapter was checked.
Resource: CPU history before and after starting a local model. Caption the measured change.
-->

- Type `network info` to check this PC’s IP addresses and DNS settings.
- Compare CPU history before and after you start a local model to see whether it coincides with a slowdown.
- Voice and captions are available. Online speech requires internet access.

[Release notes](https://github.com/TETRAVY/TETRAVY/releases/tag/1.0.10) · [All releases](https://github.com/TETRAVY/TETRAVY/releases)

## 🧠 Core Architecture

- 🔵 **Blue** — Seeing “Threat service has stopped”? Check whether Defender is running before trying another fix. Review recent errors after a crash.
- 🔴 **Red** — Ask “my DNS” to check whether your PC uses the DNS servers you expected on your home network.
- 🟣 **Purple** — Look up a vulnerability and check which versions the vendor says are affected.
- ⚙️ **Resource** — Watch CPU, RAM and disk use. Open Task Manager for GPU status.
- 🌎 **Geo** — Select a city to see local time or request weather and news.
- 🧠 **Cognitive** — Check what chat remembers or clear your local history.
- ⚛️ **Quantum** — Explore a two-qubit simulation on a regular PC.

## Windows requirements

- **Windows 11 x64** with an AVX2-capable CPU.
- **Local chat.** Python and the model are included. No separate Ollama installation is required.
- **Hardware.** The built-in checks run on the CPU without a dedicated GPU. Minimum RAM hasn’t been established.
- **Microphone.** Optional local speech recognition requires a separate Vosk model.

## Verifying the download

Open [Preview 16 SHA256SUMS.txt](https://github.com/TETRAVY/TETRAVY/releases/download/1.0.10-preview.16/SHA256SUMS.txt). In the folder where you saved the download, run the command for your platform.

**Windows PowerShell**

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\Tetravy.exe'
```

**Mac Terminal**

```sh
shasum -a 256 "Tetravy-1.0.10-Mac-Preview-arm64.zip"
```

Compare the result with the entry for the same filename. Stop if they differ. A match checks file integrity only. If you’re unsure about a Windows SmartScreen warning, choose **Don’t run**. [Security notes and Windows warnings](https://tetravy.com/security)

## Privacy

Monitoring reads a selected screen area and requires Screen Recording permission on Mac. Ava sends reply text online for speech. Right-click **Voice** to switch to your system voice.

Local checks work offline. Keep online features off and review what each one sends before enabling it.

- **Read locally** — Defender status, local IP addresses, DNS settings and resource use. Network checks read this PC only.
- **Stay local** — Typed chat and optional saved history. Leave online voice off to keep replies on the PC.
- **Sent on request** — Speech sends reply text to Microsoft, weather sends city coordinates to Open-Meteo, and advisory or news lookups query NVD or Google News. [Data details](https://tetravy.com/#privacy)

## Which Windows tool should I use?

Worried about an infostealer? Scan the file with Windows Security. Tetravy checks Defender status and DNS settings. It can’t run a second-opinion scan for malware. For outbound connections by process, use Windows Resource Monitor.

| Windows preview or subscription | Price |
| --- | --- |
| Tetravy 1.0.10, all included features | $0 |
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
Tried the preview? [Tell us what you checked and what changed](https://github.com/TETRAVY/TETRAVY/issues/new?title=My+Tetravy+preview+experience&body=This+issue+is+public.+Leave+out+logs%2C+addresses%2C+screenshots+with+private+data+and+contact+details.%0A%0ADevice+and+Tetravy+versions%3A%0A%0AOne+sentence+in+your+own+words+%E2%80%94+what+did+you+check+and+what+changed%3F%0A%0AFirst+name+and+role+for+attribution+%28optional%29%3A%0A%0AMay+Tetravy+publish+your+sentence+with+that+name+and+role+on+GitHub+and+tetravy.com%3F+No%2C+unless+I+change+this+answer+to+Yes.). One sentence is enough. GitHub issues are public. Leave out logs and private details. We’ll ask for your permission before quoting you.

## FAQ

**Does anything leave my machine?**

Mini receives what you choose to share when paired. Local checks run on this PC. Online voice sends replies to Microsoft. Weather sends city coordinates to Open-Meteo. Advisory and news searches send queries to NVD and Google News.

**What hardware do I need?**

The built-in engine runs on the CPU. You don’t need a dedicated GPU, Ollama or Python. A minimum RAM figure hasn’t been established.

**Is this a paid trial?**

No. All preview features are free. There’s no subscription to cancel.

**Can I modify or redistribute the desktop app?**

No desktop app license has been published. [Ask the developer](https://github.com/TETRAVY/TETRAVY/issues) before modifying or redistributing the preview.
<!-- Link the approved license here when the owner confirms usage and redistribution terms. -->

**Which Windows version should I use?**

Use Windows 11 x64 with AVX2 support. Preview 16 runs directly from the EXE.

**When will the Windows build be signed?**

There’s no confirmed release date for a signed build. Check the [release notes](https://github.com/TETRAVY/TETRAVY/releases) for signing status before you download.

**How do I uninstall it on Windows?**

To erase saved chat first, use `clear native memory` in the app. Close Tetravy and delete the downloaded EXE or extracted folder. Deleting that folder alone leaves separately stored chat history on your PC.

[More questions about Windows security and setup](https://tetravy.com/#docs)

[Website](https://tetravy.com/) · [Documentation index](https://tetravy.com/llms.txt) · [Releases](https://github.com/TETRAVY/TETRAVY/releases) · [Installation guide](https://tetravy.com/install) · [Issues](https://github.com/TETRAVY/TETRAVY/issues) · [Roadmap](https://tetravy.com/#roadmap)
