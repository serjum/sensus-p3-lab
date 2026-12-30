# Navigation HMI resource formats

## Scope and evidence

Read-only static analysis of a privately held, lawfully supplied seven-file navigation resource group. The file sizes reconcile with a logical donor inventory, and two repeated specimens are byte-identical to the earlier copies. This is not independent restoration or verification of the original archive bytes. The associated version history names UI_NaviView(MCA); it is resource metadata, not the installed head-unit firmware version.

## Observed structures

| Format | Direct structural observation | Interpretation limit |
|---|---|---|
| `.scrn` | Eight contiguous bounded sections; ten nested spans in the largest section; three named resource references | Consistent with a screen-description resource; record semantics and renderer are unverified |
| `.symb` | Three sparse symbol containers with 8,184 index slots and 1,192 active records; active offsets are bounded, unique and aligned | BMP-labelled records are not necessarily standard BMP files or distinct graphics across containers |
| `.iarc` | 1,664 image index slots, including 760 active entries; 706 PNG and 54 GIF records | All PNG chunk CRCs and end boundaries passed; all GIF records passed format/verify checks; no display or runtime validation |
| `.tbl` | 31 localization blocks, each with 2,106 string offsets; all 65,286 offsets are valid and the referenced UTF-16LE strings terminate and decode; 2,106 unique ASCII identifiers | Language-to-locale mapping and use at runtime remain unverified |

The screen resource's named image-reference section contains the same slot count as the image archive. The mutually consistent indices support an architecture in which a binary screen resource refers to separate symbol, image and localization resources. This does not identify the binary interpreting them.

## Implications for application research

Localization identifiers include navigation and weather-related categories; these are not evidence of a separately installed Weather app. This resource group does not establish an application manifest, executable loader, independent cloud app package, supported SDK, or vehicle-data API.

The ordinary navigation-resource classification is complete for the inspected group. The next useful evidence is revision-specific head-unit identification, authorized documentation for a matching runtime or host interface, and a supported application distribution method.

## Reproducibility and publication boundary

Only aggregate structural observations and generic format descriptions are reported. No OEM files, image assets, translation content, original code, private identifiers, extraction instructions or security-control details are distributed. These observations cannot be independently reproduced from this repository alone; neither rendering, installation nor empirical vehicle behavior has been tested.
