# Ubuntu on Xiaomi Redmi Note 11 4G (spes)

> **Experimental Mainline Linux bring-up. Not ready to boot or flash.**

This repository tracks a native ARM64 Linux port for the Xiaomi Redmi Note 11 4G
(`spes`, Qualcomm SM6225 / Snapdragon 680), with the eventual goal of running
an Ubuntu ARM64 userspace. This is not Ubuntu inside Android, Termux, or proot.

## Source policy

Use only the existing pinned SM6225 Mainline kernel base and the Spes-specific
project files already in this repository.

- Kernel source commit: `b8463e4b9111517f89da970d1e1145b851ce8d48`
- Kernel source line: `linux-v.7.2.1`
- Device candidate: `dts/sm6225-xiaomi-spes.dts`
- Configs: `config/sm6225-base.config`, `config/spes-candidate.config`

Do not import or adapt code, patches, DTS/DTSI, GPIO, PMIC, regulator, memory,
panel, or peripheral values from another device. If Spes-specific evidence is
insufficient, leave the value unresolved and the affected node disabled.

See [source-base policy](docs/source-base-policy.md).

## Verified CI

[CI run #64](https://github.com/game6789y-wq/ubuntu-spes/actions/runs/47617379035)
passed on 2026-12-06:
- Pinned kernel source fetch and ARM64 `Image` build.
- Source-policy tests.
- FT5452 driver/config presence checks.
- Spes DTS candidate compilation against the pinned base.
- Reserved-memory audit and advisory schema validation.

Artifact: `spes-mainline-kernel-smoke-64` (18,355,685 bytes), available until
2026-12-13. SHA-256:
`e130ec3827800fd2b05a98779f2399a45627481ae094b5c663d5e50d01d8f8d0`.

The artifact is compile-only, not flashable. It contains no verified initramfs,
boot image, firmware bundle, or tested recovery procedure.

## Latest source audit

After CI #64, the provisional PM6125 L4/L18 voltage overrides were removed
because the approved Spes project inputs do not establish safe board-specific
rail ranges. The touchscreen candidate remains disabled pending validation of
its IRQ and power sequencing. Automated tests now guard against reintroducing
unverified PMIC voltage overrides.

[CI run #66](https://github.com/game6789y-wq/ubuntu-spes/actions/runs/47637168470)
is validating the latest DTS and policy-test changes. Check its result before
treating the latest candidate as build-validated.

## Target

- Device: Xiaomi Redmi Note 11 4G (`spes`)
- Model supplied for this project: `2201117TG`
- SoC: Qualcomm Snapdragon 680 (SM6225)
- Architecture: ARM64
- RAM / storage supplied for this project: 6 GB / 128 GB
- Reported stock software: HyperOS `OS1.0.8.0.TGCMIXM`, Android 13

These project-provided details do not establish the exact board revision,
PMIC programming, live memory map, or bootloader DTB hand-off.

## Next steps

1. Complete CI #66 and fix only failures grounded in this repository and the
   pinned kernel base.
2. Continue auditing the Spes DTS candidate against the pinned source.
3. Keep uncertain hardware nodes disabled; do not guess regulator, memory,
   GPIO, panel, or peripheral values.
4. Isolate inherited schema warnings without importing external-device data.
5. Continue compile-only validation on the same pinned kernel commit.
6. Treat boot-chain and physical-device validation as separate future stages.

## Safety

Do not flash CI artifacts or overwrite device partitions. A successful compile
does not prove that the phone can boot or that hardware works. No flashable
image or release should be published until exact-device board data, boot
hand-off, hardware behavior, and a tested recovery path are verified.

## License

No license has been selected yet. Until one is added, all rights are reserved
by default.
