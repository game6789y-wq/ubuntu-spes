# Ubuntu on Xiaomi Redmi Note 11 4G (spes)

> **Experimental project — not ready to boot or flash.**

This repository tracks a native ARM64 Linux bring-up for the Xiaomi Redmi Note 11 4G (`spes`, Qualcomm SM6225 / Snapdragon 680), with the eventual goal of running an Ubuntu ARM64 userspace.

This is not Ubuntu inside Android, Termux, or proot.

## Source policy

Development is restricted to the existing pinned SM6225 Mainline kernel base and the Spes-specific files already maintained in this repository.

- Kernel source commit: `b8463e4b9111517f89da970d1e1145b851ce8d48`
- Kernel source archive: `linux-v.7.2.1`
- Device candidate DTS: `dts/sm6225-xiaomi-spes.dts`
- Config fragments: `config/sm6225-base.config`, `config/spes-candidate.config`

No code, patch, DTS/DTSI, GPIO, PMIC, regulator, memory, panel, or peripheral values from another device may be imported or adapted. If Spes-specific evidence is insufficient, leave the value unresolved and the affected node disabled.

See [source-base policy](docs/source-base-policy.md).

## Current verified build state

| Check | Result |
|---|---|
| Pinned kernel source fetch | Passed CI #64 |
| ARM64 kernel `Image` build | Passed CI #64 |
| Spes-only source policy tests | Passed CI #64 |
| FT5452 driver/config presence checks | Passed CI #64 |
| Spes DTS candidate compile on pinned base | Passed CI #64 |
| Reserved-memory source audit | Passed CI #64 |
| Advisory Devicetree schema validation | Completed; inherited warnings remain |
| Physical-device boot and hardware tests | Not performed |
| Ubuntu ARM64 root filesystem | Not started |

[CI run #64](https://github.com/game6789y-wq/ubuntu-spes/actions/runs/47617379035) completed successfully on 2026-12-06.

Artifact: `spes-mainline-kernel-smoke-64` (18,355,685 bytes), retained until 2026-12-13. SHA-256:

`e130ec3827800fd2b05a98779f2399a45627481ae094b5c663d5e50d01d8f8d0`

The artifact is a compile-only smoke output, not a flashable image. It contains no verified initramfs, boot image, firmware bundle, or recovery procedure.

## Latest DTS audit

After CI #64, the provisional PM6125 L4/L18 voltage override block was removed from the candidate DTS because the approved Spes project inputs do not establish safe board-specific rail ranges.

Current guardrails:
- No board-specific PM6125 voltage ranges are programmed by this candidate.
- The touchscreen candidate remains disabled pending exact IRQ and power-sequencing validation.
- Framebuffer/ramoops ranges, board IDs, and bootargs remain provisional and are not proof of the target handset's live memory map or bootloader hand-off.
- Automated tests check the pinned source, prohibit external-device patch application, prevent unverified PMIC rail overrides, and require the touchscreen candidate to remain disabled.

The latest DTS/test edits require a fresh CI run before they can be considered build-validated.

## Hardware target

- Device: Xiaomi Redmi Note 11 4G (`spes`)
- Model supplied for this project: `2201117TG`
- SoC: Qualcomm Snapdragon 680 (SM6225)
- Architecture: ARM64
- RAM / storage supplied for this project: 6 GB / 128 GB
- Reported stock software: HyperOS `OS1.0.8.0.TGCMIXM`, Android 13

These are project-provided target details. They do not establish the exact board revision, PMIC programming, live memory map, or bootloader DTB hand-off.

## Next engineering tasks

1. Re-run CI after the latest DTS and policy-test changes.
2. Continue auditing the existing Spes candidate against the pinned kernel source.
3. Keep unsupported or uncertain hardware nodes disabled; do not guess regulator, memory, GPIO, panel, or peripheral values.
4. Isolate inherited schema warnings without importing external-device definitions.
5. Continue compile-only checks on the same pinned kernel commit.
6. Treat boot-chain and physical-device validation as separate future milestones.

## Safety and release gate

Do not flash artifacts from this repository or overwrite device partitions. A successful compile does not prove that the phone can boot or that any hardware works. No flashable image or release should be published until exact-device board data, boot hand-off, hardware behavior, and a tested recovery path are verified.

## License

No license has been selected yet. Until one is added, all rights are reserved by default.
