# Research status — 2026-12-31

## Result

There is positive evidence of two distinct original application integration mechanisms on the P3 family: a local embedded web-content runtime with a host interface, and a native navigation component with Lua message handling. The original network-mediated app ecosystem forms a third route. No supported third-party deployment mechanism or live custom-app vehicle-data interface is established.

| Evidence | Finding | Limit |
|---|---|---|
| Public OEM documentation and regulatory material | Mitsubishi NR-1V family and original browser-backed Connected Services | Exact hardware/software revision must be established per unit |
| Workshop-manual reproduction | NetFront 4.2; MS-CAN and MOST integration | Not proof of all processor/OS identities |
| Lawfully supplied logical donor inventory | 55,374 files; distinct local manual and native navigation assets | Not a raw disk image, not a verified match to every P3 car |
| Selected local web sample | 20/20 ZIP CRC and inventory sizes matched; seven pages reference an OEM host object | Original bytes not redistributed; no third-party privilege inferred |
| Manual configuration | 85 model/locale combinations; 54,241 file count reconciled | Content metadata, not a general application manifest |
| Native component | Embedded PE version metadata identifies MCA Internet Map and HERE; PE32 SH-4 DLL, CE-target 5.0; 189/189 structurally parsed Lua chunks | Embedded self-identification, not independent vendor verification or a live interface |
| Host and message evidence | 11 matching OEM object declarations; 189/189 Lua relative path/size matches; 44 message-category labels predominantly constants | No host implementation, callable API or real-car data established |
| Navigation assets | Resource-index and image/container observations, SQLite integrity checks; a seven-file navigation resource group structurally reconciled | Original archive bytes and runtime not independently verified |
| [Navigation HMI containers](docs/navigation-resource-formats.md) | 1,192 active symbol records, 760/760 indexed images validated, 31 localization blocks with 2,106 identifiers | Resource architecture, not an executable, app loader or public API |
| [Shared localization](docs/navigation-resource-formats.md#shared-localization-material) | 727/989 common Internet Maps IDs; 8,673/9,451 best-match translation cells | Shared content, not a demonstrated shared executable or SDK |
| Original app connectivity | Stock online radio observed in scoped normal use; browser limitations; encrypted communication | No payload inspection or backend authorization inferred |
| Original MCA map package | 7,273 source records reconciled against fragments and 281 data targets | Data-only evidence, no executable deployment demonstrated |
| Static desktop prototype | Original HTML4-first dashboard and membership-only capability checks | Fabricated values; not a NetFront or hardware validation |

## Confidence

Direct structural observations are stronger than inferences about loader behavior, hardware variant, runtime context or authorization. Findings from privately held samples are reported in aggregate and cannot be independently reproduced from this repository alone. Third-party studies are labeled as comparators rather than transferred results.

## Working hypothesis

A documented and authorized OEM web-content host interface is the highest-priority research lead. A separate native navigation messaging interface is useful background for understanding data semantics. The routes must not be assumed interchangeable. The ordinary browser is not equivalent to the privileged OEM runtime.

The project has not demonstrated a custom app reading battery SOC, diesel/energy consumption, DPF, vehicle speed or GPS. OEM UI visibility is not permission or a documented third-party API.

See [architecture](docs/application-architecture.md), [storage](docs/storage-and-updates.md), [connectivity](docs/connectivity-and-data.md), and [roadmap](ROADMAP.md).
