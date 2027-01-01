# Related work and platform boundaries

| Project | Main scope | Relevance to P3 |
|---|---|---|
| [OpenIHU](https://github.com/x119/OpenIHU) | SPA/CMA app SDK and community | General SDK/test architecture, not a compatible runtime |
| [SPAppstore](https://github.com/aaayd/SPAppstore) | SPA app manager | Catalog, integrity and rollback design; no P3 port |
| [Android Auto+](https://github.com/aaayd/SensusAndroidAutoPlus) | Unofficial phone projection application for SPA-generation IHU revisions | Useful interface design comparator, not a P3 port |
| [SensusCarPlay-Source](https://github.com/klusekP/SensusCarPlay-Source) | Unofficial CarPlay receiver for later Sensus IHU | Separate hardware and software target |
| [vbf-usb-pack](https://github.com/madboydwg/vbf-usb-pack) | Community VBF container tooling for SPA-era IHU | Container-analysis comparator only; no P3 MCA compatibility |
| [aoihu](https://github.com/venraij/aoihu) | SPA update, app and emulation research | Comparable offline methodology; different update/ABI |
| [IHU eMMC Dump](https://github.com/elliotnash/ihu-emmc-dump) | SPA IHU 3.2 acquisition tool | Documentation of observed read failures and verification; not a P3 acquisition tool |
| [SensusHome](https://github.com/nis057489/sensushome) | SPA home-automation app | UI/provider abstraction only |
| [VolvoP3NavRetrofit](https://github.com/c360e5f1/VolvoP3NavRetrofit) | Earlier pre-Sensus P3 retrofit using external compute | Distinct from native factory Sensus Connect |
| [melco-nav-emu](https://github.com/salakis/melco-nav-emu) | Older Mitsubishi navigation emulation | Research methodology, not a matching P3 emulation target |

A follow-up public README review on 2026-12-31 confirms that OpenIHU explicitly targets SPA/CMA. SPAppstore now claims support for revisions 3.0, 3.1 and 3.2 of that later platform. These are project-author claims, not independent validation or evidence for P3.

The initial survey considered other Mitsubishi navigation and Mercedes COMAND references, contemporary OEM cloud-app architecture, and public app-development discussions. These are comparative leads; cross-model runtime compatibility has not been shown. As of the research snapshot, no publicly verified matching P3 native custom-app SDK or app with live D6 data was identified. Absence from the search is not proof none exists.

## Follow-up survey (2027-01-01)

- [RetrofitP3, August 2024](https://www.retrofitp3.se/2024/08/22/installera-ihu-xc60-2012-med-park-assist/): the author describes testing several IHU units on a V60 bench and reports different software groupings across P3 models. This is an independent practitioner report supporting model/software verification, not a compatibility guarantee from a shared part number.
- [Ridgelauncher, revision 481a229](https://github.com/espenhalsen/ridgelauncher/commit/481a229d1148237dd905fde8dc6c2e15daa13549): the project reports testing on a 2020 V90 with IHU 3.2. Even with the version 1.0.0 release, no P3 MCA runtime compatibility is established.
- [Mitsubishi Electric ADVANCE, March 2008](https://www.mitsubishielectric.com/advance-magazine/earlierissues/pdf/vol121.pdf#page=28): describes an automotive HMI development environment with a PC simulator, state and interface editors, and C++ generation. It is a useful methodological comparator, but its use in this P3 donor is not established.
- [Mitsubishi Electric GIHO, May 2019](https://www.giho.mitsubishielectric.co.jp/giho/pdf/2019/1905109.pdf#page=2): describes a later ARM-based multimedia platform and resource management. The vehicle manufacturer is not identified; the paper must not be treated as identification of the SH-4 Windows CE component or of the installed IHU.

No additional public demonstration of a matching P3 native custom-app runtime was identified in this bounded survey. Forum search coverage is incomplete, and none of the comparative reports constitutes vehicle-specific validation.
