# Hardware and runtime evidence

Scope: factory P3 Sensus Connect, typified by MY2016 V40/V60-family units. This is distinct from earlier pre-Sensus/RTI, Connected Touch, SPA/CMA and Google-based infotainment.

The MY2016 manufacturer manual and regulatory material identify Mitsubishi Electric NR-1V. Public regulatory photographs show multiple assemblies and a separate storage arrangement. The published hardware family does not establish the precise part number, revision or firmware of any particular car. A logical-data donor is not a complete disk image or a basis for replacement firmware.

A period service-manual reproduction describes NetFront 4.2 and IHU integration with MS-CAN and MOST. A directly inspected navigation component in a logical donor has a PE32 SH-4 header and Windows CE target fields. This supports that component's target ABI, not a definitive statement about the complete unit, every CPU, or the browser process. The presence of a file alone is not proof it ran on the donor.

A December 2026 independent P3 community report describes an NR204 test unit with a dual SH-4A SoC and Windows Embedded Compact 7, alongside a custom QEMU emulator. See [retroIHU research](docs/retroihu-research.md) for the reported identity, independent component/catalog corroboration and reproduction limits. This does not yet confirm the exact installed V60 D6 runtime.

OpenIHU and SPAppstore target SPA/CMA, with ARM/Windows CE and Qt/QML-specific integrations. Shared manufacturer/product naming does not establish compatibility.

Next: identify the exact revision through ordinary documentation or labels obtained with permission; seek official runtime/API reference; independently qualify a representative isolated bench environment before proposing hardware work.

Sources: [MY2016 manual and public regulatory sources](SOURCES.md).

## Television module: separate Linux platform

The MY2016 Sensus Connect [license notice (TP19203)](https://ldgsvccassets.blob.core.windows.net/pdfs/b72f4ba789500d93e721bcaad955a32303757c6d/SensusConnectInfotainment_MY16_en-GB_tp19203.pdf) points to a GPL/LGPL source distribution; [Volvo's TV Open Source notice](https://www.volvocars.com/ro/support/car/v60/19w17/article/e31dfd53c7f6879bc0a81f6f4c0e7fd1/b7429632c7f78f3dc0a81f6f43e38d81/8d6de1ad8c28c62ec0a8cc72412db169/f5684076b5f15caec0a80151688466a8/) explicitly associates the distribution with television. A V60 [TVM system overview](https://workshop-manuals.com/volvo/v60_2011_factory/0_administration/09_miscellaneous/design_and_function/television_module_tvm_system_overview/) and [IHU system overview (2014–2016)](https://workshop-manuals.com/volvo/v60_2011_factory/0_administration/09_miscellaneous/design_and_function/infotainment_head_unit_ihu_system_overview/) distinguish the two control modules.

Static inspection of a privately supplied source bundle identified Linux 2.6.35.7, a Telechips TCC88xx/TCC8800-family ARMv7 board-support target, and Mitsubishi WWDTV digital-television changes. The outer compressed archive and all eleven nested compressed streams passed integrity checks. Vendor-original bytes and the exact production hardware/build were not independently authenticated; no original material or code is distributed here.

This supports a separate television-module Linux platform; it does not identify the main NR-1V IHU operating system, a browser or DataServer implementation, an installable application format, or SPA compatibility. License references to clib2 and Prex likewise do not prove the IHU kernel. No code was executed and no vehicle testing was undertaken.
