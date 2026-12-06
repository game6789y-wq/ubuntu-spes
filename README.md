# Ubuntu on Xiaomi Redmi Note 11 (spes)

> **Work in progress — mainline Linux bring-up. Not ready to boot or flash.**

This repository tracks an experimental native Linux port for the Xiaomi Redmi Note 11 4G (**spes**, Qualcomm Snapdragon 680 / SM6225). The goal is to bring up a mainline Linux kernel, validate device-specific hardware support, and then add an Ubuntu ARM64 root filesystem.

This is **not** Ubuntu running inside Android, Termux, or a proot container.

## Current status

| Area | Status |
|---|---|
| Repository and Spes-only GitHub Actions CI | Passed clean-base run #63 |
| SM6225 baseline kernel build | Passed clean-base run #63 |
| Spes DTS candidate compilation | Passed on pinned base in run #63; compile-only |
| Spes DTB candidate in CI artifact | Included in smoke artifact #63; not hardware-validated |
| Advisory Devicetree schema validation | Completed in run #63; inherited binding warnings remain |
| Boot chain / boot image format | Not verified on the target handset |
| Live stock DTB / DTBO comparison | Pending |
| PM6125 regulator values and board revision | Pending verification |
| UFS, display, touchscreen, USB, Wi-Fi, audio | Not tested on device |
| Ubuntu ARM64 root filesystem | Not started |
| Physical-device boot | Not tested |

### Latest CI result

[Run #63 — clean-base Spes Mainline kernel CI](https://github.com/game6789y-wq/ubuntu-spes/actions/runs/47609245032) completed successfully on 2026-12-06 for commit `798b3205c05b2876d4d578190976bf5dc1289ae2`. All steps passed: source fetch, ARM64 kernel Image build, FT5452/config checks, Spes DTS compilation directly on the pinned base without external-device patches, reserved-memory audit, advisory schema validation, and smoke-artifact upload.

Artifact: `spes-mainline-kernel-smoke-63` (available until 2026-12-13). It is a temporary smoke-build artifact, not a verified flashable image.

The schema-validation command completed, but inherited SM6225/PM6125 binding warnings remain advisory. These must not be resolved by guessing hardware values.

Run #57 is legacy evidence only because its workflow applied a Tapas reference patch set before compiling the Spes DTS. Run #63 supersedes it for clean-base validation.

[Run #57 — legacy Mainline kernel CI](https://github.com/game6789y-wq/ubuntu-spes/actions/runs/44726549638) completed on 2026-11-20 for commit `9853c7265fe61856eaa0f17b7c311bfa5dabf3d8`. It is historical evidence only: that workflow applied a Tapas reference patch set before compiling the Spes DTS. It does not satisfy the new Spes-only build policy.

The job passed its build and collection steps, including:
- Pinned SM6225 Mainline kernel source fetch and ARM64 kernel Image compilation.
- Upstream FT5452 touchscreen driver and kernel-config checks.
- (Removed in the updated workflow) Tapas reference DTB compilation and Tapas-only patch application.
- Reserved-memory source audit.
- Compile-only Spes DTS candidate compilation.
- Advisory `dt-validate` execution and smoke-artifact collection.

The schema-validation command exited with status 0, but its log still reports inherited SM6225/PM6125 binding mismatches. These warnings are not automatically Spes-specific defects and must not be “fixed” by guessing. The advisory step is intentionally non-blocking while the candidate is being reconciled with the exact handset.

Artifact: `spes-mainline-kernel-smoke-57` ([run artifacts](https://github.com/game6789y-wq/ubuntu-spes/actions/runs/44726549638)). The artifact expired on 2026-11-27 under its seven-day retention policy.

Run #63 has now validated the clean-base path: the Spes DTS compiled directly against the pinned kernel base without applying another device's patch series.

The workflow is a compile/smoke check, not a device-image or release pipeline. A successful compile proves build-time syntax and dependency integration only. It does **not** establish correct regulator voltages, memory layout, bootloader DTB hand-off, device compatibility, or physical boot. The artifact contained no initramfs, verified boot image, firmware bundle, or tested recovery procedure. **Do not flash any artifact from this repository.**

## Hardware target

- Device: Xiaomi Redmi Note 11 4G (`spes`)
- Model supplied for this project: `2201117TG`
- SoC: Qualcomm Snapdragon 680 (SM6225)
- CPU architecture: ARM64
- GPU: Qualcomm Adreno 610
- RAM / storage supplied for this project: 6 GB / 128 GB
- Reported stock software: HyperOS `OS1.0.8.0.TGCMIXM`, Android 13

The model and configuration above are project-provided device details, not a substitute for reading the exact board revision and live hardware description. Keep `spes` distinct from Redmi Note 12 4G (`tapas`). Do not assume that a Tapas device tree, boot shim, memory map, or board-specific regulator configuration is interchangeable with Spes. Different regional variants and board revisions may also require different data.

## Research and bring-up documents

- [Source/base policy — Spes only](docs/source-base-policy.md)
- [Mainline DTS research for SM6225 / spes](docs/mainline-dts-research.md)
- [Spes hardware reference matrix](docs/spes-hardware-reference-matrix.md)
- [SM6225 Mainline implementation and porting plan](docs/sm6225-mainline-porting-plan.md)
- [Selected Shaddowalker-26 Android Spes tree audit (Android reference only)](docs/android-spes-reference-audit.md)
- [Spes Android BoardConfig and DTB audit (reference only)](docs/spes-boardconfig-audit.md)
- [Additional SM6225 reference ports](docs/sm6225-reference-ports.md)
- [Bring-up checklist and release gate](docs/bringup-status.md)
- [Device inventory and read-only evidence collection](docs/device-inventory.md)

## Build

The GitHub Actions workflow builds the pinned SM6225 kernel base with the repository's configuration, checks the upstream FT5452 driver/configuration, compiles the Spes DTS candidate directly against that same pinned base, audits reserved-memory source definitions, and runs an advisory schema validation. It must not apply patches or DTS files from other devices.

To run it:
1. Open **Actions** in this repository.
2. Select **Mainline kernel CI**.
3. Choose **Run workflow**.
4. After a successful run, open its summary and download the smoke artifact.

The workflow is a smoke-build and DTS compile check, not a device image/release pipeline.

## Next blockers

1. Confirm the exact board revision and RAM variant from the target handset; the reported model and 6 GB configuration are not yet backed by a live hardware inventory.
2. Obtain the live stock FDT and DTBO read-only; compare their nodes and overlays with the candidate.
3. Resolve the PM6125 L4/L18 rail mapping and voltages against the exact firmware and board revision. Public downstream Spes and Tapas reference sources disagree, so current candidate declarations remain provisional.
4. Verify memory/reserved-memory, framebuffer and ramoops addresses from the live device tree.
5. Separate inherited schema warnings from Spes-specific schema issues using the exact pinned kernel binding set and a minimized/diffed candidate tree.
6. Verify boot/vendor_boot header, DTB hand-off, partition layout and a safe non-persistent test-boot method.
7. Only then proceed to storage, display, touch, networking and Ubuntu userspace bring-up.

For phone-only evidence collection, see [docs/device-inventory.md](docs/device-inventory.md) and the read-only script [scripts/collect-spes-device-info.sh](scripts/collect-spes-device-info.sh). Review generated reports for personal identifiers before sharing them.

## Safety

- Do not flash artifacts from this repository.
- Do not overwrite `boot`, `vendor_boot`, `dtbo`, `vbmeta`, UFS, or other partitions.
- Do not use a `tapas` DTB on `spes`.
- Do not treat the current PMIC rail values, memory map, framebuffer, or ramoops addresses as verified.
- No flashable image or GitHub Release should be published until the boot chain, exact-device tree, partition layout, and recovery procedure have been verified on the target handset.

## References

- [SM6225 Mainline kernel project](https://gitlab.postmarketos.org/sm6225-mainline)
- [postmarketOS SM6225 kernel package](https://pkgs.postmarketos.org/package/edge/postmarketos/aarch64/linux-postmarketos-qcom-sm6225)
- [Selected Android device tree: Shaddowalker-26 (branch `sixteen-qpr2`)](https://github.com/Shaddowalker-26/android_device_xiaomi_spes/tree/sixteen-qpr2) — hardware/boot metadata reference only; not a mainline Linux DTS.
- [Additional Android device tree reference for Xiaomi Redmi Note 11](https://github.com/Jabiyeff/android_device_xiaomi_spes)
- [Related SM6225 bring-up for Redmi Note 12 4G (`tapas`)](https://github.com/Sype0/pmos-tapas) — reference only, not a drop-in Spes port.

## License

No license has been selected yet. Until one is added, all rights are reserved by default.
