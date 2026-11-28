# Validation and troubleshooting

Expected checks only; no measured results claimed.

| Scenario | Expected evidence | Verification |
|---|---|---|
| Registration | Registration Accept in actual trace | Inspect UE and AMF logs |
| Session | PDU Session Establishment Accept | Inspect UE and SMF logs |
| User plane | Real ping via UE tunnel | ip addr; ping -I UE_TUNNEL DESTINATION |
| Packet capture | N2/N3/N4 protocol evidence | Wireshark: ngap or gtp or pfcp |

## Troubleshooting

For registration reject compare PLMN, SUPI, authentication and TAC. For session reject compare DNN and slice. For no data check UPF routes, GTP-U tunnel, forwarding and firewall. Do not infer live connectivity from keyword matching alone. No RF transmission is required for UERANSIM.

## Evidence template

- Date and environment:
- Software versions:
- Command and actual output:
- Pass/fail and reason:
- Remediation and retest:
