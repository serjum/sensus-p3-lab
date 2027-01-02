# Embedded automotive development: toolchain boundaries

The [Microsoft Compact 7 evaluation page](https://www.microsoft.com/en-us/download/details.aspx?id=38794) lists ARM, x86 and MIPS targets and an evaluation workflow based on Visual Studio 2008 SP1 and Platform Builder. This is not a P3 SDK. No installer, license key or matching target environment has been validated.

Microsoft's [Technical Companion to Windows Embedded Automotive 7](https://download.microsoft.com/download/0/A/1/0A1E07D6-7562-4566-AACF-E04DF4FF8879/A%20Technical%20Companion%20to%20Windows%20Embedded%20Automotive%207%20%28final%29.pdf), sections on platform development and the hardware appendix, establishes a narrower research lead: the automotive platform development kit adds SH-4 support and reference BSPs. It identifies the Renesas Pilsner/Weisse reference design as SH7786; this is not the SH7776 SoC discussed in P3 research. The [Renesas 2010 announcement](https://www.renesas.com/ja/about/newsroom/renesas-electronics-america-announces-support-microsoft-windows-embedded-automotive-7-platform-its-r) independently documents automotive platform support for its SH-4A devices. Neither document identifies a Volvo IHU firmware image or demonstrates that it implements Microsoft's automotive middleware.

The technical companion distinguishes an OEM platform-development kit from an application SDK exported for a specific target. It also describes OEM-controlled installation and vehicle networking supplied outside the generic automotive stack. Therefore an SDK, a reference board, a compatible CPU, a signed content update and a read-only vehicle-data contract are separate requirements. No matching Mitsubishi/Volvo SDK, authorized application distribution interface or native signal API has been located.

## Offline emulation

- Microsoft's [virtual CEPC guide](https://download.microsoft.com/download/B/6/E/B6E9F252-404C-4D74-BCEB-2AAE4814D071/Getting%20Started%20with%20Virtual%20CEPC.pdf) describes an x86 reference virtual machine, not a SuperH IHU emulator.
- Upstream [QEMU v10.2.0 R2D machine source](https://github.com/qemu/qemu/blob/v10.2.0/hw/sh4/r2d.c) models the SH7751R R2D-PLUS board, not an NR-1V/SH7776 board. A SuperH CPU emulator alone does not establish compatible peripherals, operating system, drivers or application ABI.
- A reported P3 emulator remains a candidate pending a matching publicly released implementation, license and reproducible offline tests. Existing public repositories with similar names may target unrelated vehicle systems.

These are documentary and source-metadata findings only. No emulator or SDK was installed, no target firmware was obtained or booted, and no vehicle connection was performed. The next legitimate milestone is to verify the relevant released development tools or matching SDK and an isolated synthetic application test; the OEM-specific deployment and read-only API remain unresolved.
