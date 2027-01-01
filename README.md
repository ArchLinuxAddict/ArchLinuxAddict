<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img width="100%" alt="Eliza Pears — Reverse Engineer and Malware Analyst at FG_Teams Security Research" src="./assets/hero-dark.svg" />
</picture>

<h3 align="center">Reverse Engineer &amp; Malware Analyst · FG_Teams — Security Research</h3>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/typing-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/typing-light.svg" />
  <img alt="Focus areas: Android and native reverse engineering, packers and VMPs, malware analysis and detection engineering" src="./assets/typing-dark.svg" />
</picture>

<br/>

<a href="https://github.com/ArchLinuxAddict?tab=followers">
  <img alt="GitHub followers" src="https://img.shields.io/github/followers/ArchLinuxAddict?label=Followers&style=flat-square&color=2F81F7&logo=github" />
</a>
<a href="https://github.com/ArchLinuxAddict?tab=repositories">
  <img alt="Total GitHub stars" src="https://img.shields.io/github/stars/ArchLinuxAddict?affiliations=OWNER&label=Stars&style=flat-square&color=2F81F7&logo=github" />
</a>
<img alt="FG Teams — Security Research" src="https://img.shields.io/badge/FG_Teams-Security_Research-8957E5?style=flat-square" />
<img alt="Platform: Arch Linux" src="https://img.shields.io/badge/Platform-Arch_Linux-1793D1?style=flat-square&logo=archlinux&logoColor=white" />

</div>

## Overview

Reverse engineer and malware analyst at **FG_Teams — Security Research**. I work on Android and native internals, application protectors (packers, virtualization-based obfuscation, Dex2C/JNI, PairIP), malware analysis, and Android tooling — from LSPosed modules and native unpackers to YARA rules, IOC packages, and removal runbooks. Everything published here is independent and evidence-backed.

## Focus

- **Android & native RE** — DEX internals, JNI (`JNI_OnLoad`, `RegisterNatives`), ELF analysis, cross-ABI behavior
- **Protectors & packers** — VMPs, Dex2C native transforms, APKEditor/Blood protection, PairIP / startup-VM research
- **Malware analysis & detection** — Android RATs, adware, Windows clippers: kill chains, C2, IOCs, YARA, removal runbooks
- **Tooling** — Python reconstruction pipelines, Ghidra scripting, Frida instrumentation, LSPosed / Xposed modules

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" />
  <img width="100%" alt="" src="./assets/divider-dark.svg" />
</picture>

## Featured Projects

<table>
<tr>
<td width="50%" valign="top">

### [fgcam](https://github.com/ArchLinuxAddict/fgcam)

Xposed virtual camera module replacing Camera1/Camera2 preview and photo capture on Android 7.0+ (built and tested on Android 16/17). Supports LSPosed, Vector, and LSPatch with per-app media profiles, GL preview renderer, and no internet permission or telemetry.

<sub><strong>Java</strong> · MIT · v1.5.0 · 10★ · 7 releases</sub>

</td>
<td width="50%" valign="top">

### [fg-unpack](https://github.com/ArchLinuxAddict/fg-unpack)

Native Blood CLI that repairs APKs protected with APKEditor 1.4.9 `p -dex-level 1` at the byte level: invalid DEX payloads, fake manifest chunks, renamed resource types, and ZIP tampering. Ships Linux x86-64 and Android arm64 (Termux) binaries with SHA-256 checksums.

<sub><strong>Blood 0.0.30</strong> · MIT · v0.1.0 · 65 unit tests</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [repairipfix](https://github.com/ArchLinuxAddict/repairipfix)

LSPosed module that bypasses Google PairIP licensing checks and the startup anti-tamper VM for supported apps, with built-in profiles for Checkmate, Location Changer, and GPS Map Camera.

<sub><strong>Kotlin</strong> · Apache-2.0 · v1.0.0 · 3★</sub>

</td>
<td width="50%" valign="top">

### [recklesshook](https://github.com/ArchLinuxAddict/recklesshook)

LSPosed/Xposed module that overlays Reckless chess engine analysis on Chess.com and Checkmate boards: best-move and MultiPV arrows, eval bar, depth/PV badges, and a bundled arm64 UCI engine.

<sub><strong>Kotlin</strong> · AGPL-3.0 · v1.0.0 · 2★</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [dex2c-recovery-toolkit](https://github.com/ArchLinuxAddict/dex2c-recovery-toolkit)

Evidence-driven Python toolkit for Dex2C-protected APKs: DEX/ELF inventory, transformed-method discovery, `JNI_OnLoad` / `RegisterNatives` mapping, validation, and SHA-256 provenance manifests. Methodology and synthetic fixtures live in [dex2c-recovery-lab](https://github.com/ArchLinuxAddict/dex2c-recovery-lab).

<sub><strong>Python</strong> · MIT · v1.0.0 beta · 5★</sub>
<a href="https://github.com/ArchLinuxAddict/dex2c-recovery-toolkit/actions/workflows/tests.yml"><img alt="Dex2C Recovery Toolkit tests" src="https://img.shields.io/github/actions/workflow/status/ArchLinuxAddict/dex2c-recovery-toolkit/tests.yml?branch=main&label=tests&style=flat-square&logo=github" /></a>

</td>
<td width="50%" valign="top">

### [android-shazhudao-rat](https://github.com/ArchLinuxAddict/android-shazhudao-rat)

End-to-end teardown of the 杀猪刀 / 朱雀 commercial Android RAT spread via Instagram ads as a fake "TikTok Pro" APK: V8 XOR shell, nmmp VM, Go RAT engine (`libdxs.so`), C2 infrastructure, IOCs, 3 YARA rules, payload decryptor, and removal runbook.

<sub><strong>YARA</strong> · <strong>Python</strong> · 4★ · IOCs + removal runbook</sub>

</td>
</tr>
</table>

## More Research & Field Work

| Repository | Area | Highlights |
| --- | --- | --- |
| **[sckit-vmp-research](https://github.com/ArchLinuxAddict/sckit-vmp-research)** | Android VMP research | Static reconstruction of the SckitVMP container: 1,845 method records, 6,004 strings, 159 mapped opcodes across 116 unique handlers. |
| **[windows-webview2-clipboard-hijacker](https://github.com/ArchLinuxAddict/windows-webview2-clipboard-hijacker)** | Windows malware analysis | HKCU `WPDShServiceObj` COM hijack posing as `msedgeview.dll`; recovered 23-address / 23-chain wallet pool, on-chain tracing, IOC checker, canary test, and removal script. |
| **[dex2c-recovery-lab](https://github.com/ArchLinuxAddict/dex2c-recovery-lab)** | RE methodology lab | Evidence classes, sanitized campaign findings, and reproducible synthetic fixtures for the Dex2C Recovery Toolkit. |
| **[oppo-a79-rbx-adware-teardown](https://github.com/ArchLinuxAddict/oppo-a79-rbx-adware-teardown)** | Mobile adware teardown | Two Google Play adware apps on OPPO A79 5G (Android 15): HOME-role launcher hijacker and fake "Delete Apps" cleaner, with YARA/IOCs and ADB removal. |
| **[android-carrier-lock-field-kit](https://github.com/ArchLinuxAddict/android-carrier-lock-field-kit)** | Device field kit | Airtel Exclusive POCO/Redmi field kit: read-only ADB audit, official-unlock cleanup, reset/FRP notes, and CVE-2022-38694 BootROM failure signature. No exploit or bypass. |
| **[RePairip](https://github.com/ArchLinuxAddict/RePairip)** *(fork / upstream)* | Packer research & contributions | 4 merged PRs to [ispointer/RePairip](https://github.com/ispointer/RePairip) ([#8](https://github.com/ispointer/RePairip/pull/8), [#12](https://github.com/ispointer/RePairip/pull/12), [#13](https://github.com/ispointer/RePairip/pull/13), [#14](https://github.com/ispointer/RePairip/pull/14)): Frida-based capture without CorePatch, release-JAR support, Android 15 logging fix, and README updates. |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg" />
  <img width="100%" alt="" src="./assets/divider-dark.svg" />
</picture>

## Toolchain

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py%2Cc%2Ccpp%2Cjava%2Ckotlin%2Cbash%2Cpowershell%2Clinux%2Candroidstudio%2Cwindows%2Cgit%2Cgithub&theme=dark&perline=12" />
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=py%2Cc%2Ccpp%2Cjava%2Ckotlin%2Cbash%2Cpowershell%2Clinux%2Candroidstudio%2Cwindows%2Cgit%2Cgithub&theme=light&perline=12" />
  <img alt="Languages and platforms: Python, C, C++, Java, Kotlin, Bash, PowerShell, Linux, Android Studio, Windows, Git, GitHub" src="https://skillicons.dev/icons?i=py%2Cc%2Ccpp%2Cjava%2Ckotlin%2Cbash%2Cpowershell%2Clinux%2Candroidstudio%2Cwindows%2Cgit%2Cgithub&theme=dark&perline=12" />
</picture>

</div>

- **Binary & dynamic analysis:** Ghidra, IDA Pro, radare2, Frida, x64dbg
- **Android internals:** JADX, CFR, apktool, smali/baksmali, ADB, Android NDK, LSPosed / Xposed, LSPatch
- **Detection & network:** YARA, Wireshark, Burp Suite
- **Languages:** Python, Java, Kotlin, C / C++, PowerShell, Bash, Blood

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
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ArchLinuxAddict/ArchLinuxAddict/refs/heads/output/stats-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ArchLinuxAddict/ArchLinuxAddict/refs/heads/output/stats-light.svg" />
  <img width="400" alt="GitHub snapshot: public projects, stars, forks, releases, release downloads, and followers" src="https://raw.githubusercontent.com/ArchLinuxAddict/ArchLinuxAddict/refs/heads/output/stats-dark.svg" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ArchLinuxAddict/ArchLinuxAddict/refs/heads/output/langs-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ArchLinuxAddict/ArchLinuxAddict/refs/heads/output/langs-light.svg" />
  <img width="400" alt="Language mix by repository bytes across public projects" src="https://raw.githubusercontent.com/ArchLinuxAddict/ArchLinuxAddict/refs/heads/output/langs-dark.svg" />
</picture>

</div>

## Responsible Research & Contact

- **Scope & disclosure:** each research repository states its own scope, limitations, and responsible-use terms; do not use released tooling against systems or apps you are not authorized to test or modify.
- **Questions, corrections, collaboration:** open an issue on the relevant repository.

<br/>

<p align="center"><sub>Evidence-first security research · FG_Teams · Arch Linux</sub></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
  <img width="100%" alt="" src="./assets/footer-dark.svg" />
</picture>
