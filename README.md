# Eliza Pears

Reverse engineer and malware analyst (`FG_Teams`), focusing on Android and native internals, application protectors (packers, VM-based obfuscation, Dex2C/JNI), and malware analysis with deployable detection and remediation artifacts.

## Malware Analysis & Field Reports

| Repository | Scope |
| --- | --- |
| [android-shazhudao-rat](https://github.com/ArchLinuxAddict/android-shazhudao-rat) | Analysis of the Shazhudao / Zhuque commercial Android RAT distributed via Instagram ads as a fake "TikTok Pro" APK. Includes payload decryptor, C2 infrastructure, IOCs, YARA rules, and removal runbook. |
| [windows-webview2-clipboard-hijacker](https://github.com/ArchLinuxAddict/windows-webview2-clipboard-hijacker) | Field report on a Windows cryptocurrency clipboard hijacker masquerading as `msedgeview.dll` via a `WPDShServiceObj` COM hijack. Covers 43 resolved API hashes, recovered wallet replacement pool, IOC checker, canary test, and removal script. |
| [oppo-a79-rbx-adware-teardown](https://github.com/ArchLinuxAddict/oppo-a79-rbx-adware-teardown) | Static analysis and on-device removal of a HOME-role hijacking adware launcher and fake cleaner app recovered from an OPPO A79 5G (Android 15). |
| [android-carrier-lock-field-kit](https://github.com/ArchLinuxAddict/android-carrier-lock-field-kit) | Read-only ADB audit scripts and post-unlock cleanup procedures for carrier-subsidized POCO/Redmi devices (no exploit or lock bypass). |

## Reverse Engineering & Tooling

| Repository | Scope |
| --- | --- |
| [dex2c-recovery-toolkit](https://github.com/ArchLinuxAddict/dex2c-recovery-toolkit) | Analysis and recovery pipeline for Dex2C-protected APKs: DEX/ELF inventory, transformed-method discovery, `RegisterNatives` / JNI mapping, validation, and SHA-256 provenance manifests. Companion methodology in [dex2c-recovery-lab](https://github.com/ArchLinuxAddict/dex2c-recovery-lab). |
| [sckit-vmp-research](https://github.com/ArchLinuxAddict/sckit-vmp-research) | Static reconstruction of the SckitVMP Android VM protector: string encoding, method-record layout, managed/native dispatch bridge, and 159 mapped VM opcodes (116 unique handlers). |
| [nexus-bi](https://github.com/ArchLinuxAddict/nexus-bi) | Binary reconstruction pipeline combining Ghidra, JADX, and CFR with a 16.4M-parameter residual transformer (`residual-v15-joint`) for JNI/Java decompilation repair. |
| [fgcam](https://github.com/ArchLinuxAddict/fgcam) | Xposed virtual camera module (Camera1/Camera2 preview and capture replacement) for Android 7–17; compatible with LSPosed, Vector, and LSPatch. |

Upstream contributions include Frida-based capture support (without CorePatch) and Android 15 logging fixes for [RePairip](https://github.com/ArchLinuxAddict/RePairip) (VMRunner snapshot dumping).

## Stack

- **Binary & Dynamic Analysis:** Ghidra, IDA Pro, radare2, Frida, x64dbg
- **Android Internals:** JADX, apktool, smali/baksmali, ADB, Android NDK
- **Detection & Network:** YARA, Wireshark, Burp Suite
- **Languages:** Python, C, C++, Java, Kotlin, PowerShell, Bash

## Disclosure & Contact

All published research is sanitized; third-party binaries, proprietary code, and personal data are excluded. For technical questions, corrections, or collaboration, open an issue in the relevant repository.
