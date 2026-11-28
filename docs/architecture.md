# Architecture

```mermaid
flowchart LR
 UE[Simulated UE] <-->|Simulated radio| G[gNodeB]
 G <-->|N2 NGAP SCTP| A[AMF]
 A <-->|N11 service interface| S[SMF]
 S <-->|N4 PFCP| U[UPF]
 G <-->|N3 GTP-U| U
 U <-->|N6 IP| D[Data network]
 A --- F[AUSF / UDM]
 A --- N[NRF]
```

Log checker and example subscriber fragment implemented; core/RAN deployment and ARM64 compatibility unverified.
