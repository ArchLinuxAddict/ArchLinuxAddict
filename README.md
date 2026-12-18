# Eliza Pears

**Reverse engineer & malware analyst**
Android / native internals · application protectors (packers, VMPs, Dex2C/JNI) · detection engineering

I reverse-engineer obfuscated Android and native code, document how protectors and malware work, and publish reproducible tooling, detection rules, and removal guidance. Research published here is independent, sanitized, and evidence-backed.

`FG_Teams — Security Research` · `Russia` · `Arch Linux`

## What I work on

- **Android / native reverse engineering** — DEX internals, JNI (`JNI_OnLoad`, `RegisterNatives`), ELF analysis, cross-ABI behavior
- **Protector research** — packers, virtualization-based protection, Dex2C-style native transformation, detector logic
- **Malware analysis** — RATs, stealers, clipboard hijackers: kill chains, C2 infrastructure, IOCs, YARA, removal runbooks
- **Tooling** — Python analysis pipelines, Ghidra scripting, Frida instrumentation, reproducible reports

## Selected work

### Reverse engineering & protection research

- **[sckit-vmp-research](https://github.com/ArchLinuxAddict/sckit-vmp-research)** — Static reconstruction of the SckitVMP Android VM protector: string encoding, method-record layout, managed/native dispatch bridge, and 159 mapped VM opcodes (116 unique handlers).
- **[dex2c-recovery-toolkit](https://github.com/ArchLinuxAddict/dex2c-recovery-toolkit)** — Analysis and recovery pipeline for Dex2C-protected APKs: DEX/ELF inventory, transformed-method discovery, `RegisterNatives` / JNI mapping, validation, and SHA-256 provenance manifests. Companion methodology in [dex2c-recovery-lab](https://github.com/ArchLinuxAddict/dex2c-recovery-lab).
- **[nexus-bi](https://github.com/ArchLinuxAddict/nexus-bi)** — Tool-first binary reconstruction pipeline combining Ghidra, JADX, and CFR with a compact residual model (`residual-v15-joint`, 16.4M parameters) for JNI/Java decompilation repair.

### Malware analysis & field reports

- **[android-shazhudao-rat](https://github.com/ArchLinuxAddict/android-shazhudao-rat)** — Analysis of the Shazhudao / Zhuque commercial Android RAT distributed as a fake "TikTok Pro" APK: payload decryptor, C2 infrastructure, IOCs, YARA rules, and removal runbook.
- **[windows-webview2-clipboard-hijacker](https://github.com/ArchLinuxAddict/windows-webview2-clipboard-hijacker)** — Windows cryptocurrency clipboard hijacker impersonating `msedgeview.dll` via a `WPDShServiceObj` COM hijack: API-hash recovery, IOC checker, canary test, and removal script.
- **[oppo-a79-rbx-adware-teardown](https://github.com/ArchLinuxAddict/oppo-a79-rbx-adware-teardown)** — Static analysis and on-device removal of a HOME-role hijacking adware launcher ("Roblox skins") and fake cleaner recovered from an OPPO A79 5G (Android 15).
- **[android-carrier-lock-field-kit](https://github.com/ArchLinuxAddict/android-carrier-lock-field-kit)** — Read-only ADB audit scripts and post-unlock cleanup procedures for carrier-subsidized POCO/Redmi devices. No exploit or lock bypass.

### Other projects

- **[fgcam](https://github.com/ArchLinuxAddict/fgcam)** — Xposed virtual camera module (Camera1/Camera2 preview and capture replacement) for Android 7–17; compatible with LSPosed, Vector, and LSPatch.
- **[RePairip](https://github.com/ArchLinuxAddict/RePairip)** (fork) — VMRunner snapshot dumping and APK repacking for Google 加固; includes Frida-based capture support and Android 15 logging fixes.

## Toolbox

- **Reverse engineering:** Ghidra, IDA Pro, radare2, Frida, x64dbg
- **Android:** JADX, apktool, smali/baksmali, ADB, Android NDK
- **Detection & network:** YARA, Wireshark, Burp Suite
- **Languages:** Python, C, C++, Java, Kotlin, PowerShell, Bash

## Contact

- Technical questions, corrections, or collaboration: open an issue on the relevant repository.
- All published research is sanitized; third-party binaries, proprietary code, and personal data are excluded.
