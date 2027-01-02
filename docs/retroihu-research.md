# Independent P3 emulator research: retroIHU

A [public community report dated 2026-12-27](https://www.drive2.ru/l/751399925304003850/) describes an emulator for a Mitsubishi Electric NR-1V Sensus Connect P3 unit. The author reports booting original Windows Embedded Compact 7 and the factory HMI on a PC, with modified SuperH QEMU and models of companion controllers. This is a project-author report, not an independently reproduced result or a supported Volvo development environment.

| Reported test-unit characteristic | Value |
| --- | --- |
| Model | NR-1VU321-2 |
| Platform | NR204 Turquoise |
| Volvo product / hardware identifiers | 31421874 AB / 31382427 AD |
| SoC | Renesas SH7776 (SH-Navi3), dual SH-4A at 533 MHz |
| Graphics | 2D accelerator / PowerVR SGX530 |
| Memory | 1 GiB DDR3L (author's estimate) |
| Runtime | Windows Embedded Compact 7; firmware 32247648AA |

The 2009 [Hitachi SH-Navi3 technical presentation](https://old.hotchips.org/wp-content/uploads/hc_archives/hc21/3_tues/HC21.25.600.SoC-Clocking-Epub/HC21.25.630.Kido-Hitachi-SOC-For-Car-Navigation.pdf) and [Renesas announcement](https://www.design-reuse.com/news/202516183-renesas-technology-to-release-dual-core-soc-with-built-in-image-recognition-processing-function-for-automotive-applications/) corroborate general SoC characteristics, not their presence in every IHU or the reported emulator's behavior. The [NR-1V regulatory record](https://fccid.io/UJHNR1V) identifies the hardware family. A [public catalog reproduction](https://7zap.com/en/catalog/cars/volvo/v40-p1-parts-catalog/infotainment-head-unit-ihu/) lists the reported product/hardware pair among several variants. These independent references strengthen the model-specific hypothesis but do not identify a particular installed V60 D6.

The same report mentions a factory MirrorLink implementation with video projection and audio transport. This is a distinct research hypothesis for off-board computation, not evidence of an available feature, compatible phone, documented activation path, authorized app loader or native vehicle-data contract. The emulator is described as incomplete and slow. An open-source release was announced at [OpenMoose](https://github.com/OpenMoose); a matching public repository/release could not be verified on 2027-01-02. No original firmware is included here.

Priority: monitor for openly licensed source, documentation and reproducible tests; establish matching hardware/software scope and independently validate a purely offline synthetic development environment before considering any separately approved physical work. Distinguish P3 from SPA/CMA OpenIHU and the separate TVM Linux platform. No app installer, native D6 vehicle-data API, permission to access protected content, or vehicle experiment is established.
