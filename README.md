<div align="center">

<img width="100%" alt="Eliza Pears — Reverse Engineering · Malware Analysis · Detection Engineering" src="https://capsule-render.vercel.app/api?type=waving&color=0:0b1220,45:123a6b,100:2f81f7&height=200&section=header&text=Eliza%20Pears&fontSize=54&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=Reverse%20Engineering%20%C2%B7%20Malware%20Analysis%20%C2%B7%20Detection%20Engineering&descAlignY=58&descSize=18" />

<a href="https://github.com/ArchLinuxAddict">
  <img alt="Focus areas" src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=18&duration=2800&pause=1200&color=7AB4FF&center=true&vCenter=true&width=760&lines=Android+%2F+native+reverse+engineering;Packers%2C+VMPs+and+Dex2C%2FJNI+recovery;Malware+analysis+and+detection+engineering" />
</a>

<br/>

<a href="https://github.com/ArchLinuxAddict?tab=followers">
  <img alt="GitHub followers" src="https://img.shields.io/github/followers/ArchLinuxAddict?label=Followers&style=flat-square&color=2F81F7&labelColor=0D1117&logo=github" />
</a>
<img alt="FG Teams — Security Research" src="https://img.shields.io/badge/FG_Teams-Security_Research-8957E5?style=flat-square&labelColor=0D1117" />
<img alt="Arch Linux" src="https://img.shields.io/badge/Platform-Arch_Linux-1793D1?style=flat-square&labelColor=0D1117&logo=archlinux&logoColor=white" />

</div>

## About

Reverse engineer and malware analyst at **FG_Teams — Security Research**. I work on Android and native internals, application protectors (packers, virtualization-based obfuscation, Dex2C/JNI), and malware analysis — turning findings into reproducible tooling, detection content, and removal guidance. Everything published here is independent, sanitized, and evidence-backed.

## Focus

| Area | Work |
| --- | --- |
| **Android / native RE** | DEX internals, JNI (`JNI_OnLoad`, `RegisterNatives`), ELF analysis, cross-ABI behavior |
| **Protection research** | Packers, virtualization-based protection, Dex2C-style native transformation, detector logic |
| **Malware analysis** | RATs, stealers, clipboard hijackers — kill chains, C2 infrastructure, IOCs, YARA, removal runbooks |
| **Tooling** | Python analysis pipelines, Ghidra scripting, Frida instrumentation, deterministic reports |

## Featured research

<table>
<tr>
<td width="50%" valign="top">

### [sckit-vmp-research](https://github.com/ArchLinuxAddict/sckit-vmp-research)

Static reconstruction of the SckitVMP Android VM protector: string encoding, method-record layout, managed/native dispatch bridge, and **159 mapped VM opcodes** (116 unique handlers).

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Android](https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white)
![Ghidra](https://img.shields.io/badge/Ghidra-FF6A00?style=flat-square)

</td>
<td width="50%" valign="top">

### [dex2c-recovery-toolkit](https://github.com/ArchLinuxAddict/dex2c-recovery-toolkit)

Evidence-driven recovery for Dex2C-protected APKs: DEX/ELF inventory, transformed-method discovery, `RegisterNatives` / JNI mapping, validation, and SHA-256 provenance manifests. Methodology in [dex2c-recovery-lab](https://github.com/ArchLinuxAddict/dex2c-recovery-lab).

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Android](https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white)
![JNI](https://img.shields.io/badge/JNI-8957E5?style=flat-square)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [android-shazhudao-rat](https://github.com/ArchLinuxAddict/android-shazhudao-rat)

End-to-end analysis of the Shazhudao / Zhuque commercial Android RAT shipped as a fake "TikTok Pro" APK: payload decryptor, C2 infrastructure, IOCs, YARA rules, and a removal runbook.

![YARA](https://img.shields.io/badge/YARA-8957E5?style=flat-square)
![Android](https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white)
![Threat Intel](https://img.shields.io/badge/Threat_Intel-2F81F7?style=flat-square)

</td>
<td width="50%" valign="top">

### [windows-webview2-clipboard-hijacker](https://github.com/ArchLinuxAddict/windows-webview2-clipboard-hijacker)

Field report on a Windows crypto clipboard hijacker impersonating `msedgeview.dll` via a `WPDShServiceObj` COM hijack: API-hash recovery, IOC checker, canary test, and removal script.

![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=flat-square)
![Windows](https://img.shields.io/badge/Windows-0078D6?style=flat-square)
![Detection](https://img.shields.io/badge/Detection-2F81F7?style=flat-square)

</td>
</tr>
</table>

### More repositories

- **[nexus-bi](https://github.com/ArchLinuxAddict/nexus-bi)** — Binary reconstruction pipeline combining Ghidra, JADX, and CFR with a residual JNI/Java repair model (`residual-v15-joint`, 16.4M parameters).
- **[oppo-a79-rbx-adware-teardown](https://github.com/ArchLinuxAddict/oppo-a79-rbx-adware-teardown)** — Static analysis and on-device removal of a HOME-role hijacking adware launcher and fake cleaner on an OPPO A79 5G (Android 15).
- **[android-carrier-lock-field-kit](https://github.com/ArchLinuxAddict/android-carrier-lock-field-kit)** — Read-only ADB audit scripts and post-unlock cleanup procedures for carrier-subsidized POCO/Redmi devices. No exploit or lock bypass.
- **[fgcam](https://github.com/ArchLinuxAddict/fgcam)** — Xposed virtual camera module (Camera1/Camera2 preview and capture replacement) for Android 7–17; LSPosed, Vector, and LSPatch compatible.
- **[RePairip](https://github.com/ArchLinuxAddict/RePairip)** (fork) — VMRunner snapshot dumping and APK repacking for Google 加固, with Frida-based capture support and Android 15 logging fixes.

## Toolbox

<div align="center">

<img alt="Languages and platforms" src="https://skillicons.dev/icons?i=py,c,cpp,java,kotlin,bash,powershell,linux,androidstudio,windows,git,github&theme=dark&perline=12" />

<br/>

**Reverse engineering:** Ghidra · IDA Pro · radare2 · Frida · x64dbg  
**Android internals:** JADX · apktool · smali/baksmali · ADB · Android NDK  
**Detection & network:** YARA · Wireshark · Burp Suite

</div>

## GitHub activity

<div align="center">

<img width="400" alt="GitHub stats for ArchLinuxAddict" src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=ArchLinuxAddict&theme=github_dark" />
<img width="400" alt="Most used languages by commit" src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=ArchLinuxAddict&theme=github_dark" />

</div>

## Contact

- **Questions, corrections, collaboration:** open an issue on the relevant repository.
- **Disclosure:** all published research is sanitized; third-party binaries, proprietary code, and personal data are excluded.

<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=0:0b1220,45:123a6b,100:2f81f7&height=110&section=footer" />
