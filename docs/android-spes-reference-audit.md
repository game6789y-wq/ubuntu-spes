# Android Spes Device Tree — Linux Porting Reference Audit

## Selected upstream reference

The project now uses the following repository as its primary Android-side Spes hardware/configuration reference:

- Repository: [Shaddowalker-26/android_device_xiaomi_spes](https://github.com/Shaddowalker-26/android_device_xiaomi_spes)
- Branch inspected: `sixteen-qpr2`
- Branch tip inspected: `b5d7c2f5030e289e5b9f0d8342850edda96d08b2`
- Branch-tip commit date: 2026-08-06
- Description: modified Angelo/LineageOS device tree for Xiaomi Redmi Note 11.
- Device identifiers in the project: `spes` / `spesn`
- SoC: Qualcomm SM6225 / Snapdragon 680
- Repository README lists 4/6 GB RAM and 64/128 GB UFS 2.2 variants.

This is an **Android build/device configuration tree**, not a ready-made upstream Linux Device Tree source. It does not provide a directly reusable mainline `.dts` / `.dtsi` board description in the inspected repository tree. It is selected as a hardware and boot-chain evidence source to guide the Linux DTS work, not as a file to copy wholesale into the Linux kernel.

## Findings from the inspected source

### BoardConfig.mk

The inspected `BoardConfig.mk` declares:

- `TARGET_ARCH := arm64` and `TARGET_BOARD_PLATFORM := bengal`.
- Android boot image header version 3.
- `BOARD_KERNEL_SEPARATED_DTBO := true`.
- `BOARD_INCLUDE_DTB_IN_BOOTIMG := true`.
- A prebuilt DTB path ending in `dtb/khaje.dtb`.
- A separate prebuilt `dtbo.img`.
- Android kernel command-line entries including `console=ttyMSM0,115200n8` and `earlycon=msm_geni_serial,0x4a90000`.
- Android partition sizing and Android Verified Boot configuration.

These are valuable leads for later read-only boot-chain and console research. They are **not** sufficient to define a Linux boot image, partition layout, memory map, or safe boot procedure. In particular, do not copy Android partition sizes, AVB keys, boot image arguments, or command-line options directly into the Ubuntu/Linux build.

### device.mk and init configuration

The inspected `device.mk` references Android vendor components and Android init/fstab configuration, including Qualcomm display, audio, Wi-Fi, radio, sensors, fingerprint and power services. These entries identify areas where the Android device relies on vendor-specific support, but they are not Linux drivers and must not be treated as proof that equivalent mainline Linux support exists.

The tree contains Android init and fstab files, but those are Android userspace configuration. They are not a substitute for Linux kernel DTS, kernel drivers, or an Ubuntu root filesystem.

### Hardware identity

The repository README identifies the device family as `spes/spesn` and lists Snapdragon 680 / SM6225, Adreno 610, 4/6 GB RAM, and 64/128 GB storage. The project target remains the user-reported Redmi Note 11 4G model `2201117TG`, 6 GB / 128 GB. The Android reference README describes a device family and does not prove the exact board revision, RAM population, PMIC wiring, or variant-specific overlay for this individual handset.

## Porting rules for ubuntu-spes

1. Keep the Linux target as `spes`; do not substitute the Redmi Note 12 4G `tapas` DTS.
2. Use this Android tree to identify candidate hardware names, console clues, DTB/DTBO packaging clues, and Android-vendor dependencies.
3. Compare the Android-side `khaje.dtb` and DTBO overlays against the current mainline Spes DTS only after obtaining the actual referenced binary artifacts and confirming their provenance.
4. Treat the boot-header-v3 and separate-DTBO declarations as Android build metadata, not as proof of the Linux boot path or the target handset's current bootloader behavior.
5. Do not copy PMIC rail voltages, regulator constraints, GPIO assignments, reserved-memory ranges, framebuffer addresses, or partition offsets from a different build/variant without corroboration.
6. Convert hardware descriptions into mainline DTS only when each property has an identifiable source and binding; keep uncertain nodes disabled or explicitly provisional.
7. Keep Android HALs, proprietary blobs, init scripts, sepolicy, and product makefiles out of the native Ubuntu root filesystem unless a separately justified compatibility layer is designed.

## Work items updated by this audit

- [x] Select the Shaddowalker-26 Android Spes tree as an additional reference source.
- [x] Record inspected branch and commit.
- [x] Audit BoardConfig boot/DTB/DTBO declarations and Android kernel console clues.
- [x] Distinguish Android device configuration from mainline Linux DTS and Linux driver support.
- [ ] Obtain and inspect the exact binary `khaje.dtb` and `dtbo.img` referenced by the matching source build.
- [ ] Compare those artifacts with a live stock FDT/DTBO from the target handset.
- [ ] Reconcile candidate Spes DTS nodes against mainline bindings and exact board evidence.
- [ ] Verify boot chain and non-persistent test boot before producing any flashable image.

## Safety and evidence status

No Android boot image or partition should be modified based on this source audit. The repository's Android metadata is secondary evidence only. The current Linux Spes DTS remains a compile-only candidate until its hardware-specific values are corroborated. No physical-device boot is claimed.

## Source links

- [Selected Android device tree](https://github.com/Shaddowalker-26/android_device_xiaomi_spes/tree/sixteen-qpr2)
- [BoardConfig.mk](https://github.com/Shaddowalker-26/android_device_xiaomi_spes/blob/sixteen-qpr2/BoardConfig.mk)
- [device.mk](https://github.com/Shaddowalker-26/android_device_xiaomi_spes/blob/sixteen-qpr2/device.mk)
- [README.md](https://github.com/Shaddowalker-26/android_device_xiaomi_spes/blob/sixteen-qpr2/README.md)
