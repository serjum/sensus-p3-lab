# Publication review

This is a curated research preview rather than a mirror of an internal project. The initial source inventory covered the following distinct lines of work. The public-facing summaries intentionally report original findings without distributing source artifacts or private provenance.

| Research area | Preview coverage |
|---|---|
| Platform identity, regulatory photographs, runtime and storage hardware | [Hardware](../HARDWARE.md) |
| OEM application distribution, Mitsubishi/COMAND comparisons, DiBA and native navigation | [Application architecture](application-architecture.md), [comparative research](comparative-research.md) |
| Map package, logical storage and VIDA/service media | [Storage and updates](storage-and-updates.md) |
| Network observations and vehicle-data feasibility | [Connectivity and data](connectivity-and-data.md) |
| Source survey and current decision gates | [Sources](../SOURCES.md), [roadmap](../ROADMAP.md) |
| Synthetic HTML4 lab, capability probes and initial verification | [README](../README.md), [offline tools](../tools/README.md) |

## Release boundary

- The initial tools are self-contained desktop experiments and offline file/CSV readers. Advanced archive-specific lookup, capture, forwarding and live USB-session tooling are withheld pending a separate review of their scope, output privacy and safety properties.
- A follow-up review separated a generic Lua 5.1 structural parser from donor-specific catalog/runtime tooling. The public-preview variant emits only aggregate counts, not source names, string values or individual identifiers. Archive-specific selectors, detailed symbol reports, and image extraction remain withheld; this avoids propagating private provenance and unnecessary collection surfaces. No new donor or vehicle test was performed.
- No original evidence, identifying metadata, third-party firmware, application source, private links or previous repository history is included.
- Check the complete tracked tree (including history), documentation links, test results, third-party rights and licensing before changing visibility. Automated scans are screening aids, not a guarantee of safe disclosure.
- The maintainer selected MIT for original project code and documentation on 2026-12-30. Keep the research disclaimer separate; third-party rights remain unaffected. The final public release still requires a separate maintainer approval. A private staging repository is not approval to publish it.
