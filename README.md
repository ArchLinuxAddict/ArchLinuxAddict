<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img width="100%" alt="Eliza Pears — Reverse Engineer and Malware Analyst at FG_Teams" src="./assets/hero-dark.svg" />
</picture>

<a href="https://github.com/ArchLinuxAddict">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=17&duration=3000&pause=1100&color=58A6FF&center=true&vCenter=true&width=720&lines=Android+%26+Native+Reverse+Engineering;Packers%2C+VMPs+%26+Dex2C%2FJNI+Recovery;Malware+Analysis+%26+Detection+Engineering" />
    <source media="(prefers-color-scheme: light)" srcset="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=17&duration=3000&pause=1100&color=0969DA&center=true&vCenter=true&width=720&lines=Android+%26+Native+Reverse+Engineering;Packers%2C+VMPs+%26+Dex2C%2FJNI+Recovery;Malware+Analysis+%26+Detection+Engineering" />
    <img alt="Focus areas: Android and native reverse engineering, packers/VMPs/Dex2C recovery, malware analysis and detection engineering" src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=17&duration=3000&pause=1100&color=58A6FF&center=true&vCenter=true&width=720&lines=Android+%26+Native+Reverse+Engineering;Packers%2C+VMPs+%26+Dex2C%2FJNI+Recovery;Malware+Analysis+%26+Detection+Engineering" />
  </picture>
</a>

<br/>

<a href="https://github.com/ArchLinuxAddict?tab=repositories">
  <img alt="Total GitHub stars" src="https://img.shields.io/github/stars/ArchLinuxAddict?affiliations=OWNER&label=Stars&style=flat-square&color=2F81F7&labelColor=0D1117&logo=github" />
</a>
<a href="https://github.com/ArchLinuxAddict?tab=followers">
  <img alt="GitHub followers" src="https://img.shields.io/github/followers/ArchLinuxAddict?label=Followers&style=flat-square&color=2F81F7&labelColor=0D1117&logo=github" />
</a>
<img alt="FG Teams — Security Research" src="https://img.shields.io/badge/FG_Teams-Security_Research-8957E5?style=flat-square&labelColor=0D1117" />
<img alt="Platform: Arch Linux" src="https://img.shields.io/badge/Platform-Arch_Linux-1793D1?style=flat-square&labelColor=0D1117&logo=archlinux&logoColor=white" />

</div>

<br/>

## Overview

Reverse engineer and malware analyst at **FG_Teams — Security Research**. I analyze obfuscated Android and native binaries, reverse-engineer application protectors (packers, VM-based obfuscation, Dex2C/JNI), and turn malware investigations into reproducible analysis tooling, YARA rules, IOC packages, and removal runbooks. Published work is independent, sanitized, and evidence-backed — deterministic tools remain authoritative.

## Core Focus

| Domain | Scope |
| --- | --- |
| **Android & Native RE** | DEX internals, JNI (`JNI_OnLoad`, `RegisterNatives`), ELF binary analysis, cross-ABI behavior |
| **Application Protectors** | Packers, virtualization-based protection (VMPs), Dex2C native transforms, runtime hooking |
| **Malware Analysis & Detection** | Android RATs, adware, Windows crypto hijackers — kill chains, C2, IOCs, YARA, remediation |
| **Analysis Tooling** | Python reconstruction pipelines, Ghidra scripting, Frida instrumentation, provenance manifests |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" />
  <img width="100%" alt="" src="./assets/divider-dark.svg" />
</picture>

## Featured Research & Tooling

<table>
<tr>
<td width="50%" valign="top">

### [dex2c-recovery-toolkit](https://github.com/ArchLinuxAddict/dex2c-recovery-toolkit)

Evidence-driven analysis and recovery pipeline for Dex2C-protected APKs: DEX/ELF inventory, transformed-method discovery, `JNI_OnLoad` / `RegisterNatives` mapping, validation, and SHA-256 provenance manifests. Companion methodology and synthetic fixtures in [dex2c-recovery-lab](https://github.com/ArchLinuxAddict/dex2c-recovery-lab).

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Android](https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white)
![JNI](https://img.shields.io/badge/JNI-8957E5?style=flat-square)
![CI](https://github.com/ArchLinuxAddict/dex2c-recovery-toolkit/actions/workflows/tests.yml/badge.svg)

</td>
<td width="50%" valign="top">

### [sckit-vmp-research](https://github.com/ArchLinuxAddict/sckit-vmp-research)

Sanitized static reconstruction of the SckitVMP Android VM protector: container layout, XOR/modified-UTF-8 string decoding, **1,845 method records**, managed-to-native bridge (`libsnehakimakichut.so`), and **159 mapped VM opcodes** across **116 unique handlers**.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Android](https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white)
![Ghidra](https://img.shields.io/badge/Ghidra-FF6A00?style=flat-square)
![VMP](https://img.shields.io/badge/VMP-8957E5?style=flat-square)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [android-shazhudao-rat](https://github.com/ArchLinuxAddict/android-shazhudao-rat)

End-to-end teardown of the 杀猪刀 (Shazhudao) / 朱雀 (Zhuque) commercial Android RAT distributed via Instagram ads as a fake "TikTok Pro" APK: V8 loader, `nmmp` VM, Go RAT engine (`libdxs.so`), payload decryptor, C2 infrastructure, IOCs, YARA rules, and removal runbook.

![YARA](https://img.shields.io/badge/YARA-8957E5?style=flat-square)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Android](https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white)
![Threat Intel](https://img.shields.io/badge/Threat_Intel-2F81F7?style=flat-square)

</td>
<td width="50%" valign="top">

### [windows-webview2-clipboard-hijacker](https://github.com/ArchLinuxAddict/windows-webview2-clipboard-hijacker)

Field report and detection toolkit for a Windows crypto clipper masquerading as `msedgeview.dll` via a `WPDShServiceObj` HKCU COM hijack: all **43 API hashes** cracked, encrypted **23-chain wallet pool** decrypted, on-chain tracing, canary test, IOC checker, and removal script.

![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=flat-square)
![Windows](https://img.shields.io/badge/Windows-0078D6?style=flat-square)
![Detection](https://img.shields.io/badge/Detection-2F81F7?style=flat-square)

</td>
</tr>
</table>

### Additional Projects & Upstream Work

| Repository | Focus | Summary |
| --- | --- | --- |
| **[nexus-bi](https://github.com/ArchLinuxAddict/nexus-bi)** | Binary Reconstruction | Tool-first pipeline (Ghidra, JADX, CFR) with a 16.4M-parameter residual transformer (`residual-v15-joint`, `v0.1.0`) improving held-out JNI/Java repair accuracy from 12.0% to 33.0%. |
| **[fgcam](https://github.com/ArchLinuxAddict/fgcam)** | Android / Xposed | Virtual camera module (`v1.5.0`) supporting Camera1/Camera2 preview & photo replacement for Android 7–17 across LSPosed, Vector, and LSPatch. |
| **[oppo-a79-rbx-adware-teardown](https://github.com/ArchLinuxAddict/oppo-a79-rbx-adware-teardown)** | Mobile Malware | Static teardown, YARA/ADB detection, and removal of a HOME-role hijacking adware launcher and fake cleaner on OPPO A79 5G (Android 15). |
| **[android-carrier-lock-field-kit](https://github.com/ArchLinuxAddict/android-carrier-lock-field-kit)** | Device Auditing | Read-only ADB audit scripts, official-unlock cleanup, FRP notes, and BootROM CVE-2022-38694 failure signature documentation (no exploit or lock bypass). |
| **[RePairip](https://github.com/ArchLinuxAddict/RePairip)** *(upstream PRs: [#8](https://github.com/ispointer/RePairip/pull/8), [#12](https://github.com/ispointer/RePairip/pull/12), [#13](https://github.com/ispointer/RePairip/pull/13), [#14](https://github.com/ispointer/RePairip/pull/14))* | Packer Research | Merged Frida-based capture support (no CorePatch), release-JAR support, script hardening, and Android 15 logging fixes into [ispointer/RePairip](https://github.com/ispointer/RePairip). |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" />
  <img width="100%" alt="" src="./assets/divider-dark.svg" />
</picture>

## Toolchain & Stack

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py,c,cpp,java,kotlin,bash,powershell,linux,androidstudio,windows,git,github&theme=dark&perline=12" />
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=py,c,cpp,java,kotlin,bash,powershell,linux,androidstudio,windows,git,github&theme=light&perline=12" />
  <img alt="Languages and platforms: Python, C, C++, Java, Kotlin, Bash, PowerShell, Linux, Android Studio, Windows, Git, GitHub" src="https://skillicons.dev/icons?i=py,c,cpp,java,kotlin,bash,powershell,linux,androidstudio,windows,git,github&theme=dark&perline=12" />
</picture>

</div>

- **Binary & Dynamic Analysis:** Ghidra, IDA Pro, radare2, Frida, x64dbg, llvm-objdump
- **Android Internals:** JADX, CFR, apktool, smali/baksmali, ADB, Android NDK, Xposed / LSPosed
- **Detection & Network:** YARA, Wireshark, Burp Suite

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" />
  <img width="100%" alt="" src="./assets/divider-dark.svg" />
</picture>

## GitHub Activity

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ArchLinuxAddict/ArchLinuxAddict/refs/heads/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ArchLinuxAddict/ArchLinuxAddict/refs/heads/output/github-contribution-grid-snake.svg" />
  <img width="100%" alt="Animated GitHub contribution graph for ArchLinuxAddict" src="https://raw.githubusercontent.com/ArchLinuxAddict/ArchLinuxAddict/refs/heads/output/github-contribution-grid-snake-dark.svg" />
</picture>

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=ArchLinuxAddict&theme=github_dark" />
  <source media="(prefers-color-scheme: light)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=ArchLinuxAddict&theme=default" />
  <img width="780" alt="GitHub contribution timeline and profile summary for ArchLinuxAddict" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=ArchLinuxAddict&theme=github_dark" />
</picture>

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=ArchLinuxAddict&theme=github_dark" />
  <source media="(prefers-color-scheme: light)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=ArchLinuxAddict&theme=default" />
  <img width="385" alt="GitHub statistics card for ArchLinuxAddict" src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=ArchLinuxAddict&theme=github_dark" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=ArchLinuxAddict&theme=github_dark" />
  <source media="(prefers-color-scheme: light)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=ArchLinuxAddict&theme=default" />
  <img width="385" alt="Most committed languages card for ArchLinuxAddict" src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=ArchLinuxAddict&theme=github_dark" />
</picture>

</div>

## Responsible Research & Contact

- **Sanitized by default:** published research excludes third-party binaries, proprietary code, and personal or environmental data.
- **Contact & collaboration:** open an issue in the relevant research repository for technical questions, corrections, reproducible artifacts, or collaboration.

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
  <img width="100%" alt="Evidence-first security research — Sanitized by default — FG_Teams — Arch Linux" src="./assets/footer-dark.svg" />
</picture>
