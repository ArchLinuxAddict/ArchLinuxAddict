# Eliza Pears

Reverse engineer and malware analyst at FG_Teams. I work mostly on Android and native code: packers, VM-based protection, Dex2C/JNI recovery, and turning malware teardowns into detection rules people can actually deploy.

## Projects

**Tooling**

| Project | Description |
| --- | --- |
| [dex2c-recovery-toolkit](https://github.com/ArchLinuxAddict/dex2c-recovery-toolkit) | Recovery pipeline for Dex2C-protected APKs: DEX/ELF inventory, transformed-method discovery, `RegisterNatives` mapping, SHA-256 provenance manifests. |
| [nexus-bi](https://github.com/ArchLinuxAddict/nexus-bi) | Binary reconstruction built on Ghidra, JADX and CFR, with a small model that repairs JNI/Java output the tools leave broken (12% → 33% token accuracy on held-out data). |
| [fgcam](https://github.com/ArchLinuxAddict/fgcam) | Xposed virtual camera module (Camera1/Camera2) for Android 7–17. Works with LSPosed, Vector and LSPatch. |
| [android-carrier-lock-field-kit](https://github.com/ArchLinuxAddict/android-carrier-lock-field-kit) | ADB audit and cleanup notes for carrier-locked POCO/Redmi devices. |

**Research and malware reports**

| Report | Description |
| --- | --- |
| [sckit-vmp-research](https://github.com/ArchLinuxAddict/sckit-vmp-research) | Static reconstruction of an Android VM protector: string encoding, method records, native dispatch, 159 mapped opcodes. |
| [android-shazhudao-rat](https://github.com/ArchLinuxAddict/android-shazhudao-rat) | Commercial Android RAT distributed as a fake "TikTok Pro" via Instagram ads. Payload decryptor, C2, IOCs, YARA, removal steps. |
| [windows-webview2-clipboard-hijacker](https://github.com/ArchLinuxAddict/windows-webview2-clipboard-hijacker) | Crypto clipboard hijacker persisting via a COM hijack. All 43 API hashes resolved, full address pool recovered, detection and removal scripts. |
| [oppo-a79-rbx-adware-teardown](https://github.com/ArchLinuxAddict/oppo-a79-rbx-adware-teardown) | HOME-role hijacking adware launcher and fake cleaner app found on an OPPO A79 5G. |
| [dex2c-recovery-lab](https://github.com/ArchLinuxAddict/dex2c-recovery-lab) | Methodology and reproducible examples behind the Dex2C toolkit, including where it fails. |

## Tools I use

Ghidra, IDA Pro, radare2, Frida, x64dbg, JADX, apktool, smali, Android NDK, YARA, Wireshark, Burp Suite. Code mostly in Python, C/C++, Java/Kotlin and PowerShell.

## Notes

Published samples are sanitized: no redistributed third-party binaries or personal data. For questions or collaboration, open an issue on the relevant repository.
