# Redmi Note 11 4G (spes) — bring-up status

Reviewed: 2026-12-06

## Source boundary

Implementation is restricted to:
- The exact kernel source commit pinned in this repository's workflow:
  `b8463e4b9111517f89da970d1e1145b851ce8d48`.
- The existing Spes DTS candidate and configuration files already in this repository.
- Build output produced by this repository against that pinned base.

Do not import or adapt code, patches, DTS/DTSI, GPIO, PMIC, regulator, memory,
panel, or peripheral values from another device. If an existing value cannot
be justified from the approved Spes project inputs, keep it explicitly
provisional or unresolved. Do not request or assume new data from the physical
handset for this source-only development phase.

## Verified build milestones

- [x] Fetch the pinned SM6225 Mainline kernel source.
- [x] Configure ARM64 kernel using the repository's base config and Spes fragment.
- [x] Build the ARM64 kernel `Image`.
- [x] Verify the configured upstream FT5452 driver and selected bring-up options.
- [x] Compile `dts/sm6225-xiaomi-spes.dts` directly against the pinned base,
      without applying another device's patch series.
- [x] Complete the pinned-source reserved-memory text audit.
- [x] Run advisory Devicetree schema validation.
- [x] Upload the smoke-build artifact.

Evidence: [CI run #63](https://github.com/game6789y-wq/ubuntu-spes/actions/runs/47609245032),
completed successfully on 2026-12-06 for workflow commit
`798b3205c05b2876d4d578190976bf5dc1289ae2`.

Artifact: `spes-mainline-kernel-smoke-63`, uploaded successfully and retained
for seven days (until 2026-12-13). It contains compile outputs for inspection;
it is not a flashable image.

The schema-validation command completed, but inherited SM6225/PM6125 binding
warnings remain. The schema step is advisory and does not prove the candidate
is hardware-correct.

## Not yet verified

- [ ] Board-specific PMIC/regulator values.
- [ ] Memory and reserved-memory correctness for the handset.
- [ ] Bootloader DTB hand-off and boot-image format.
- [ ] Physical-device boot.
- [ ] UFS, display, touchscreen, USB, Wi-Fi, Bluetooth, audio, cameras, sensors.
- [ ] Ubuntu ARM64 root filesystem and userspace.

A successful CI build proves only that the current source/configuration and
DTS candidate pass the recorded build checks. It does not prove that the
phone can boot the kernel or that any hardware subsystem works.

## Next source-only engineering tasks

1. Audit the existing DTS candidate and configuration against the pinned base.
2. Identify which candidate values are not justified by the approved project
   inputs; do not replace them with values from another device.
3. Keep unsupported or uncertain nodes disabled and unknown values unresolved.
4. Improve schema validation by isolating inherited warnings without importing
   external-device definitions.
5. Continue compile-only checks on the same pinned source commit.
6. Update this checklist only when a reproducible CI result is available.

## Release gate

Do not publish a flashable image or instruct installation based only on CI
success. Physical boot, board-specific correctness, and a tested recovery path
remain unverified.
