# Related work and platform boundaries

| Project | Main scope | Relevance to P3 |
|---|---|---|
| [retroIHU / OpenMoose](retroihu-research.md) | Community-reported NR-1V P3 emulation | Direct P3 research lead; source release and exact variant compatibility not verified |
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
