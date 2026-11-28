# Deployment guide

Run the included Python log checker natively on macOS. For actual deployment select a compatible Linux host and matching free5GC release, GTP-U kernel module and UERANSIM version using upstream instructions at https://free5gc.org/ and https://github.com/aligungr/UERANSIM. Configure PLMN, TAC, AMF address, subscriber SUPI, authentication values, DNN and S-NSSAI consistently. The supplied UE YAML is an illustrative fragment, not a complete deployable config.

```bash
python3 validate.py sample.txt
```

Record OS, dependency versions and actual results. Run one VM lab at a time on the M1 16 GB Mac.
