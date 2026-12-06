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

Evidence: [CI run #64](https://github.com/game6789y-wq/ubuntu-spes/actions/runs/47617379035),
completed successfully on 2026-12-06 for workflow commit
`64f5b0286bf50b1a309567f9bd82221fb11cea35`. Run #64 also executed the source-policy tests.

Artifact: `spes-mainline-kernel-smoke-64`, uploaded successfully (18,355,685 bytes)
and retained until 2026-12-13. SHA-256: `e130ec3827800fd2b05a98779f2399a45627481ae094b5c663d5e50d01d8f8d0`.
It contains compile outputs for inspection; it is not a flashable image.

The schema-validation command completed, but inherited SM6225/PM6125 binding
warnings remain. The schema step is advisory and does not prove the candidate
is hardware-correct.

## DTS candidate audit (2026-12-06)

The existing candidate was reviewed after clean-base CI #64. Its PM6125 L4/L18
voltage override block was removed because the existing approved project inputs
do not establish safe board-specific rail ranges. No guessed regulator voltage
is now programmed by this DTS. The touchscreen candidate remains disabled,
and its IRQ/power sequencing are not treated as verified. The framebuffer and
ramoops ranges, MSM/board IDs, and bootargs remain provisional candidate data;
they are not proof of the target handset's live memory map or bootloader hand-off.

Automated source-policy tests now check that the workflow uses the pinned
kernel base, does not apply external-device patch series, does not program
unverified PM6125 rail ranges, and keeps the touchscreen candidate disabled.
CI #66 attempted the latest DTS and policy tests. Kernel Image compilation and source-policy tests passed, but Spes DTB compilation failed because the pinned base contains unresolved PM6125 supply phandles: `pm6125_l9` in the touchscreen candidate and `pm6125_l4` / `pm6125_l18` in the inherited `sm6225.dtsi`. This is a real DTS compile failure; no DTB was produced. CI #67 confirmed that the initial label grep returned no PM6125 regulator definitions from the pinned `pm6125.dtsi`; the DTB still fails because `pm6125_l9` is referenced by the disabled touchscreen candidate and `pm6125_l4` / `pm6125_l18` are referenced by the inherited `sm6225.dtsi`. Do not add guessed regulator nodes or voltage ranges.

## Latest CI diagnosis

- [x] Confirmed CI #66 failure is isolated to Spes DTB phandle resolution; Kernel Image and policy tests passed.
- [x] Confirmed CI #67 still fails at DTS phandle resolution after the diagnostic grep found no definitions for the three referenced PM6125 labels.
- [x] Expanded the next CI diagnostic to print the pinned `pm6125.dtsi`, PMIC include relationships, and every PM6125 regulator label found in the pinned Qualcomm DTS directory.
- [ ] Resolve the missing PM6125 labels using only definitions supported by the pinned SM6225/PM6125 base and Spes-specific evidence.
- [ ] Re-run DTS compile and advisory schema validation after a source-supported correction.

CI #66: [workflow run](https://github.com/game6789y-wq/ubuntu-spes/actions/runs/47637168470) — failed at DTS compile. CI #67: [workflow run](https://github.com/game6789y-wq/ubuntu-spes/actions/runs/47640408782) — failed at DTS compile. The expanded diagnostic is queued by the workflow update and will run as the next CI.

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

1. Continue auditing the existing DTS candidate and configuration against the pinned base.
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
