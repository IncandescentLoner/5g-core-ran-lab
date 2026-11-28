# 5G core and RAN validation starter

Reconstructed portfolio lab; not original employer or university code.

On macOS run:
```sh
python3 validate.py sample.txt
```
The sample is synthetic; the checker searches for log evidence and does not prove successful registration or connectivity.

For a real lab use https://free5gc.org/ and https://github.com/aligungr/UERANSIM (simulated UE/gNB rather than srsRAN). Use a compatible Linux host with matching GTP-U kernel module; configure AMF address, PLMN, TAC, slice, DNN and subscriber credentials consistently. Example keys are public lab values only. Validate registration, PDU session and actual user-plane ping. ARM64 support is not verified; a remote x86 Linux host may be necessary. This is not a complete 5G deployment.
