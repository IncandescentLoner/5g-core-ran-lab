# Private 5G Core and RAN Lab

Reconstructed educational portfolio project; not original employer or university code.

## Architecture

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

## Quick start

```bash
python3 validate.py sample.txt
```

## Engineering documentation

- [Architecture](docs/architecture.md)
- [Detailed deployment guide](docs/deployment.md)
- [Validation and troubleshooting](docs/validation.md)

## Implementation status

Log checker and example subscriber fragment implemented; core/RAN deployment and ARM64 compatibility unverified.

Use only authorized lab environments. No production or measured performance claims.
