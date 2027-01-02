# Application architecture

Three evidence-backed paths must be kept separate.

## Local digital owner's manual (DiBA)

An inspected logical donor contains a substantial HTML/XHTML, JS and CSS content domain covering five model families and 17 locales. A selected 20-member unencrypted ZIP was verified by member CRC and logical inventory size; three additional ordinary dependencies were inspected. The ordinary library included jQuery 1.8.3 and a standard legacy load-event helper.

Seven sampled stock pages declare an OEM host object. The inspected stock source references a small set of fixed configuration categories (vehicle type, hybrid variant, market, gearbox configuration, navigation region and language) and UI callbacks. These are static configuration categories, not dynamic state of charge, gear or driving readings. The host implementation, access context and permitted interface contract are not established. No original source or native interface code is reproduced here.

The local content domain has distinct version and compatibility metadata. It is managed content, not an established app loader.

A subsequent inventory comparison found recurring entry pages across all 85 model/locale combinations. Direct offline comparison of four corresponding entry pages from V40 and V60 Plug-in Hybrid content in one locale found two byte-identical pairs. All four pairs have the same ordered JavaScript and CSS references, OEM host-object declarations and parsed event-handler attributes. This supports a shared stock UI shell with model-specific content, not a universal ABI or permission to invoke the host from custom pages. The remaining model/locale combinations were inventory-checked only. Development-named artifacts observed in the listing were not executed and do not establish a supported debug interface.

A follow-up comparison of eleven stock page declarations found the same named host-object form, without an external executable, class identifier or installation URL. The observed stock scripts have eleven configuration reads, eight keyboard-event callbacks and one HMI-bar reference. Static checks found no implementation in the supplied web content or in thirteen bounded binary/data specimens. This does not establish a custom-page bridge or a supported API.

Seven stock-specific JavaScript files use classic DOM access (all seven) and keyboard-event properties (five); fixed modern API and syntax markers were absent in this bounded sample. The general-purpose jQuery library was excluded. This supports a conservative HTML4-first prototype, not proof of browser support or incompatibility for any particular API.

A bounded static link audit of twelve ordinary pages and six stylesheets found 243 literal references: 236 resolved exactly against the logical inventory, two were intra-page fragments and five stylesheet assets did not resolve. All 85 desktop selector links resolve to inventoried model/locale entry pages. The inspected search index contains 527 distinct article identifiers that all match local filenames. The five missing stylesheet assets may be stale or optional references; this is not a rendering or completeness test. Across 17 matching locales, V40 and V60 Plug-in Hybrid main and splash pages have equal declared lengths; only the two directly sampled pairs establish byte identity. Their model-specific article identifiers overlap only partially.

## Native navigation

A separately inspected native navigation DLL is PE32 SH-4 and targets a Windows CE subsystem; it includes Lua 5.1-family markers. Its embedded standard version metadata identifies the product as MCA Internet Map and the company as HERE. This is embedded self-identification, not independent verification of vendor provenance or a standalone installable app. Structural inspection of 189 Lua modules completed successfully. Static references indicate categories of navigation/vehicle messages, including position, speed and gear-related names. They do not establish signal semantics, provenance, live readings, or a callable external interface.

A further classification distinguished table-key reads and assignments from mere strings. Gear-related and speed-related references occur in listener code; latitude and longitude each appear in 20 modules. These are stronger static data-use observations, but cannot establish live source, freshness, or authorization. A separate fixed-marker check of the navigation binary did not find the sampled browser-host interface references, with positive controls present. This negative evidence is limited to the inspected component and encodings; it does not rule out other modules, imports or runtime bindings.

A separate navigation HMI resource group is also internally coherent: the binary screen resource references indexed symbols, images and localization data; its image-reference count matches the companion image index. See [navigation resource formats](navigation-resource-formats.md). These resources are not evidence of an executable loader or a shared runtime with DiBA or the native navigation DLL.

All 189 catalogued Lua modules reconcile individually by relative path and declared size against the logical inventory. Of 44 message-category labels, 43 occur in one module each; the aggregate references are 45 constants, 44 loaded constants and one table-key read. These labels are not 44 demonstrated callable APIs. The native DLL has three named exports with executable targets, none matching the checked standard NPAPI/COM entry names; this does not exclude proprietary bindings. The previously identified field reads support navigation-internal data use only.

A second bounded PE import-table check reconciled 395 import slots in six libraries: 44 named network-related imports and 351 ordinal-only imports (283 core platform and 68 graphics). This supports a native component with graphics and networking dependencies. Neither live communication nor a running local service, a shared browser interface or an authorized external API is established by the import table.

An aggregate review of the existing structural Lua catalog found 42 of 42 screen modules with message-receiver assignments and subscription-method references; the corresponding widget counts are 35 of 38 and 34 of 38. Screen and widget groups contain 258 of 397 send-method references and 177 of 216 subscription-method references. Of 122 combined latitude/longitude table-key reads, 66 occur in screen modules. Speed and gear reads remain confined to listener modules. This supports a message-oriented navigation UI, without establishing a call graph, live values or an external data contract.

Five of seven fixed Internet Maps resource/configuration basenames occur as terminated string literals in the native binary's read-only data section; six checked native MCA HMI resource basenames do not occur. This is component-level linkage, not a file-open trace. A separate logical inventory contains 15 DataServer-domain entries with no exact basename duplicates outside that subtree; the provider and relationship to vehicle data remain unresolved.

## Cloud apps and browser

Manufacturer documentation establishes internet-delivered OEM apps and an embedded browser engine used by those apps. Contemporary reporting describes a curated partner ecosystem and backend delivery. The ordinary browser is limited, and it is not established that a page opened through it has the same privileges as an OEM app. No public P3 SDK or supported sideload path was identified.

## Official remote-data alternative (not an IHU app)

[Volvo's Location API documentation](https://developer.volvocars.com/apis/location/v1/overview/) describes eligibility for Volvo On Call-equipped model years 2010–2024 and end-of-trip location updates, not continuous position. The indexed manufacturer documentation was accessible in search; direct reopening returned a sign-in notice. Separate Connected Vehicle and Energy API endpoint eligibility must be checked individually.

[Home Assistant's Volvo integration](https://www.home-assistant.io/integrations/volvo) documents vehicle support starting with model year 2010, conditional on model, year and region, and periodic cloud polling. Candidate read-only data include fuel quantity, odometer, battery state and estimated range where supported. This does not establish availability on a particular P3 hybrid, high-rate telemetry, a native IHU signal contract or custom application execution. The integration also offers controls; these are outside this project's read-only scope. Volvo's [connected-services retirement notice](https://www.volvocars.com/uk/support/topic/3dfde34564514717c0a8015113d79a83/) specifically warns of connected-service loss for affected model years 2016 and earlier after the cellular network phase-out. A usable infotainment Wi-Fi connection does not itself establish remote telematics availability. No account, cloud request, integration installation or vehicle test was performed for this research.

## Research boundary

The local manual runtime, native navigation and cloud apps may have different privilege contexts, ABIs, loaders and policies. No test of package acceptance, host access, or security controls is presented. The desktop prototype is a separate original implementation.
