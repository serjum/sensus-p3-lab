# Connectivity and vehicle data

## Normal-use observation

A prior scoped, parked normal-use observation found functioning stock online radio and limited app availability; the ordinary browser did not successfully display selected sites. Offline metadata reconciliation counted 6,462 frames. TLS 1.0 handshakes and client-authentication sequences were visible in the metadata; application contents remained encrypted. These results do not show backend authorization, a catalog payload, a private API, or a supported deployment path. No addresses, endpoints, timestamps, packet contents, identifiers or raw logs are included.

A further offline CSV-metadata check found 98 client/server hello pairs; 65 starts fall in the two planned radio-use windows and 80 of the 98 observed flows last from one to under three seconds. These are stage-level observations, not independently timed user actions or decoded application requests. Repeated handshakes do not prove catalog delivery, successful application responses or a retry mechanism. No private endpoints or traffic payloads are included.

The included offline DNS summarizer works on an existing local CSV, emits only aggregate counts and leaves stage attribution unknown unless a measured clock offset is supplied. It does not capture, intercept, replay or decrypt traffic.

## External service dependencies

Volvo's [V60 model-year 2015 description](https://news.cision.com/de/volvo-car-germany-presse/r/volvo-v60-langfassung--my-2015,c4188657) describes integrated TuneIn radio alongside conventional radio. Individual provider lifecycles differ: a [2015 regulatory filing](https://www.sec.gov/Archives/edgar/data/1230276/000110465915086419/a15-25418_1ex99d1.htm) documents the wind-down of Rdio, and the UK's [digital radio and audio review](https://www.gov.uk/government/publications/digital-radio-and-audio-review/digital-radio-and-audio-review) discusses licensing restrictions affecting online radio distribution. These are historical context, not an explanation of a particular P3 connectivity failure. Working stock radio does not establish that an OEM app catalogue or every other service is available.

Volvo's [technical journal TJ 35058](https://static.nhtsa.gov/odi/tsbs/2019/MC-10169026-9999.pdf#page=6) distinguishes online Internet Maps from separately updated onboard map data. Its description of online map updates does not establish any third-party application installation mechanism.

## Data goals

OEM documentation shows hybrid power-flow presentation and separate fuel and net-electricity trip history in supported variants. Static navigation source has position/speed/gear-related references. This establishes candidate semantics, not availability to a custom app.

Candidate fields for an original research dashboard include battery SOC, trip fuel/electricity and DPF soot estimate. The synthetic UI never presents these fields as real values. Missing/stale inputs are distinguished from zero. The prototype has no native, cloud, home automation, CAN or diagnostic connector.

A public V60 DBC inventory had 32 message declarations and 101 signal declarations in two identical-source forks, without named D6 HV/DPF candidates in the inspected set. It is separate from the IHU route; no mappings or physical reads were enabled.

## Acceptance

Native feasibility requires at least one documented, permitted, vehicle-originated field with provenance, units, freshness and variant validation in a separately approved context. A browser page displaying external data, an OEM screen, or a mock does not meet this requirement.
