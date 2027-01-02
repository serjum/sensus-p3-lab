# Sensus P3 Lab

Independent research into Volvo P3 Sensus Connect infotainment, with a focus on the Mitsubishi NR-1V family, legacy embedded web applications, and authorized read-only vehicle-data interfaces.

**Research preview — no installable P3 application, SDK, or native telemetry API has been established.** This project is not an Android Auto retrofit, a firmware replacement, or a port of SPA/CMA Homebrew.

## Start here
- [Research findings](RESEARCH.md): evidence and limitations
- [Hardware and runtime](HARDWARE.md)
- [Embedded automotive development and emulation](docs/embedded-automotive-development.md)
- [Application architecture](docs/application-architecture.md)
- [Storage, updates and service media](docs/storage-and-updates.md)
- [Connectivity and vehicle data](docs/connectivity-and-data.md)
- [Comparable projects](docs/comparative-research.md)
- [Roadmap](ROADMAP.md), [sources](SOURCES.md), [contribution policy](CONTRIBUTING.md)
- [Disclaimer](DISCLAIMER.md) and [security reporting](SECURITY.md)
- [Publication review](docs/publication-review.md): coverage and remaining release gates

## Offline desktop tools

Requirements: Python 3, Node.js and Make; Linux is the supported inventory-tool environment. No vendor binaries, credentials, or real vehicle data are needed.

```sh
make verify
python3 lab/lab.py /tmp/sensus-p3-demo
python3 lab/preview.py /tmp/sensus-p3-demo
```

Open http://127.0.0.1:8765 on the same PC. The dashboard contains fabricated values only and is not a real-car integration. The capability probe checks standard object-name membership only, without invoking any API.

Other tools inspect bounded local files or aggregate existing offline CSV data. See [tools guide](tools/README.md). Keep all real inputs and outputs outside the repository.

## Current status

Research snapshot: 2026-12-30. Community review is welcome. No installation or vehicle experiment is proposed by this repository.

## License and disclaimer

The original project code and documentation are available under the [MIT License](LICENSE). Third-party products, trademarks and referenced materials are not licensed by this project; no third-party source or proprietary firmware is distributed.

The separate [research disclaimer](DISCLAIMER.md) explains the project's limitations and safety context; it does not add conditions to the MIT License. Public release remains subject to separate maintainer approval.
