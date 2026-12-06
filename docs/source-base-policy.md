# Source/base policy — Redmi Note 11 4G (spes)

## Mandatory rule

Use the kernel base already pinned by this repository's CI workflow:
`b8463e4b9111517f89da970d1e1145b851ce8d48`.

Do not replace this base with another kernel tree or borrow code, patches,
Device Tree files, register values, GPIO assignments, regulator settings,
memory maps, panel definitions, or peripheral wiring from another device.

## Allowed inputs

- The pinned SM6225 kernel source archive named by `KERNEL_COMMIT` in
  `.github/workflows/kernel-build.yml`.
- This repository's own Spes DTS candidate and configuration fragments.
- Redmi Note 11 4G (`spes`)-specific Android source files, strictly as
  hardware-discovery evidence.
- Upstream Linux documentation and bindings for interface validation.
- Build/test output produced by this repository against the pinned base.

## Prohibited inputs

- Tapas, AuPad, or any other device's board DTS/DTSI or patch series.
- Other-device GPIO, PMIC, regulator, memory, framebuffer, panel, camera,
  audio, charger, or peripheral wiring.
- A shared SoC name as the sole justification for copying board data.
- Unpinned or silently substituted kernel bases.

## Acceptance gate

Every implementation change must record its exact source file and revision,
why it applies to Redmi spes, and whether it has been built or tested. If a
hardware value is not supported by Spes-specific evidence, leave it unresolved
rather than copying a value from another device.

The CI workflow must compile the Spes candidate directly against the pinned
base. It must not apply patches from another device before compiling Spes DTS.
