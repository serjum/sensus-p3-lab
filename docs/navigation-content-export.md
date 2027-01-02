# Navigation content and route exports

This note concerns factory P3 Sensus Navigation and Internet Map as documented for MY2016 V60 Plug-in Hybrid. It describes supported content classes, not a custom application installer or a vehicle experiment. Equipment and market availability vary.

## Distinct documented data flows

| Feature | Documented role | Boundary |
| --- | --- | --- |
| Internet Map | Online basic routing and traffic information | Not equivalent to full HDD-based navigation |
| Sensus Navigation | HDD-based maps, route guidance and map updates | OEM software activation is distinct from map datasets |
| Stored navigation locations and routes | USB import/export; GPX is documented specifically for POI import | Not a general file loader; route-export format is not established |
| Recorded route | Save a route in navigation memory; export the recorded file to USB | Offline transfer, not a live vehicle API or a demonstrated GPS sampling contract |
| Travel Guide | Optional USB-resident themed destinations, routes and associated text, photos or audio | Content presentation by the stock navigation system; no executable format established |
| Send to Car | Historical service for delivering a destination to navigation | Curated data transfer, not application deployment; current availability not established |

Primary references: [MY2016 V60 Plug-in Hybrid route](https://www.volvocars.com/in/support/car/v60-plug-in-hybrid/2016/article/2b15c34ae1407a08c0a8015135fc532f/), [stored locations](https://www.volvocars.com/is/support/car/v60-plug-in-hybrid/2016/article/ed99b179e1ad2ec1c0a801516331c706/), [destinations and Travel Guide](https://www.volvocars.com/is/support/car/v60-plug-in-hybrid/2016/article/8bb288d322d60bafc0a801513ce192a0/db74a7c022df8e5cc0a801515fc2f6bb/4de91117e13e8ac5c0a801511d3ae15a/). The [MY2016 navigation manual](https://ldgsvccassets.blob.core.windows.net/pdfs/78bdf8ad2bd0c1189bf2f6413bad9d1e11eb7823/SensusNavigation_MY16_en-GB_tp19271.pdf), printed pp. 6, 15–18, 21–24 and 31, corroborates the feature descriptions. Volvo's [D6 MY2016 announcement](https://www.volvocars.com/de/media/press-releases/4E4CF6F3D0018F9C/) independently identifies HERE-based Internet Map for the High Performance Sound configuration. The [retailer description of original Sensus Navigation](https://www.bilia.se/biltillbehor/bilteknik/forarstod/volvo-original-sensus-navigation--p-vo_31414939/vo_31414939/) separately describes workshop software and USB map data; it is not a Volvo package specification or proof of particular vehicle applicability.

## Research implications

The documented route and point-of-interest functions are consistent with separate managed navigation-content databases. File and directory names alone cannot identify the native provider, establish which implementation uses those databases, or imply access to other vehicle networks. An authorized existing owner-exported route could be examined offline for its format and field presence; no real export specimen was analyzed here. The manual specifies WGS84 for navigation positions, but does not specify the recorded file's representation, point precision, sampling interval, timestamp or speed fields. No fuel, battery SOC, energy or DPF data interface is documented by these features.

Keep any real route samples outside the repository: they can contain precise locations and identifying times. Only a sanitized structural summary is appropriate for publication. A route export cannot satisfy the project's aim of a custom application accessing live vehicle-originated data. This result does not change the app, map-media, service-media or physical-test gates in the [roadmap](../ROADMAP.md).
