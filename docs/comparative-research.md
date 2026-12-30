# Related work and platform boundaries

| Project | Main scope | Relevance to P3 |
|---|---|---|
| [OpenIHU](https://github.com/x119/OpenIHU) | SPA/CMA app SDK and community | General SDK/test architecture, not a compatible runtime |
| [SPAppstore](https://github.com/aaayd/SPAppstore) | SPA app manager | Catalog, integrity and rollback design; no P3 port |
| [aoihu](https://github.com/venraij/aoihu) | SPA update, app and emulation research | Comparable offline methodology; different update/ABI |
| [IHU eMMC Dump](https://github.com/elliotnash/ihu-emmc-dump) | SPA IHU 3.2 acquisition tool | Documentation of observed read failures and verification; not a P3 acquisition tool |
| [SensusHome](https://github.com/nis057489/sensushome) | SPA home-automation app | UI/provider abstraction only |
| [VolvoP3NavRetrofit](https://github.com/c360e5f1/VolvoP3NavRetrofit) | Earlier pre-Sensus P3 retrofit using external compute | Distinct from native factory Sensus Connect |
| [melco-nav-emu](https://github.com/salakis/melco-nav-emu) | Older Mitsubishi navigation emulation | Research methodology, not a matching P3 emulation target |

The initial survey considered other Mitsubishi navigation and Mercedes COMAND references, contemporary OEM cloud-app architecture, and public app-development discussions. These are comparative leads; cross-model runtime compatibility has not been shown. As of the research snapshot, no publicly verified matching P3 native custom-app SDK or app with live D6 data was identified. Absence from the search is not proof none exists.
