# Hardware and runtime evidence

Scope: factory P3 Sensus Connect, typified by MY2016 V40/V60-family units. This is distinct from earlier pre-Sensus/RTI, Connected Touch, SPA/CMA and Google-based infotainment.

The MY2016 manufacturer manual and regulatory material identify Mitsubishi Electric NR-1V. Public regulatory photographs show multiple assemblies and a separate storage arrangement. The published hardware family does not establish the precise part number, revision or firmware of any particular car. A logical-data donor is not a complete disk image or a basis for replacement firmware.

A period service-manual reproduction describes NetFront 4.2 and IHU integration with MS-CAN and MOST. A directly inspected navigation component in a logical donor has a PE32 SH-4 header and Windows CE target fields. This supports that component's target ABI, not a definitive statement about the complete unit, every CPU, or the browser process. The presence of a file alone is not proof it ran on the donor.

OpenIHU and SPAppstore target SPA/CMA, with ARM/Windows CE and Qt/QML-specific integrations. Shared manufacturer/product naming does not establish compatibility.

Next: identify the exact revision through ordinary documentation or labels obtained with permission; seek official runtime/API reference; independently qualify a representative isolated bench environment before proposing hardware work.

Sources: [MY2016 manual and public regulatory sources](SOURCES.md).
