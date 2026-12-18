# OK3588 5.10.66 Android 12 Wi-Fi Country Code Change Not Taking Effect

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/02/2025 | V1.0 | Initial release |

## Obtaining the Latest Wireless-Regdb (a Database Managing Wireless Spectrum Usage Licenses)

[https://mirrors.edge.kernel.org/pub/software/network/wireless-regdb/](https://mirrors.edge.kernel.org/pub/software/network/wireless-regdb/)

The `regulatory.db` file defines the radio spectrum management rules for different countries or regions, including allowed frequency bands, channels, maximum power limits, and whether Dynamic Frequency Selection (DFS) must be followed.

## Building the Private Key

Build to generate the private key (`.wireless-regdb-xxx.key.priv.pem`). In the `wireless-regdb` path, the public key of the previous user name (`xx.key.pub.pem` and `xxx.x509.pem`) and files such as `regulatory.bin`, `regulatory.db`, and `regulatory.db.p7s` are generated.

## Copy Paths

Put `regulatory.dh` and `regulatory.db.p7s` directly under `/lib/firmware/`; the Android system uses the path from which it obtains the firmware.

## Converting the Generated Private Key Format with a Command

```shell
 openssl asn1parse -out tmp.hex -i -inform PEM < wens.x509.pem
 hexdump -v -e '1/1 "0x%02x, "' tmp.hex | sed 's/, $//' > sforshee.hex(PS: Check whether the trailing data is complete,  sforshee.hexCorrected content with extra 0x values removed)   
```

## 5. Replace the Content of `sforshee.hex` in the Kernel Source at `net/wireless/certs/`

`sforshee.hex` is a certificate file used by wireless network device drivers, usually used to verify and encrypt communications to ensure security and compliance when devices connect to wireless networks.

## 6. Ensure the Following Kernel Configurations Are Enabled

- `CONFIG_CFG80211_REQUIRE_SIGNED_REGDB`
- `CONFIG_CFG80211_USE_KERNEL_REGDB_KEYS`

## 7. Verify the Country Code Change After `iw Reg Set CN`

```shell
console:/ # iw reg get 
global
country 00: DFS-UNSET
        (755 - 928 @ 2), (N/A, 20), (N/A), PASSIVE-SCAN
        (2402 - 2472 @ 40), (N/A, 20), (N/A)
        (2457 - 2482 @ 20), (N/A, 20), (N/A), AUTO-BW, PASSIVE-SCAN
        (2474 - 2494 @ 20), (N/A, 20), (N/A), NO-OFDM, PASSIVE-SCAN
        (5170 - 5250 @ 80), (N/A, 20), (N/A), AUTO-BW, PASSIVE-SCAN
        (5250 - 5330 @ 80), (N/A, 20), (0 ms), DFS, AUTO-BW, PASSIVE-SCAN
        (5490 - 5730 @ 160), (N/A, 20), (0 ms), DFS, PASSIVE-SCAN
        (5735 - 5835 @ 80), (N/A, 20), (N/A), PASSIVE-SCAN
        (57240 - 63720 @ 2160), (N/A, 0), (N/A)

console:/ # iw reg set CN                                                      
console:/ # iw reg get                                                         
global
country CN: DFS-FCC
        (2400 - 2483 @ 40), (N/A, 20), (N/A)
        (5150 - 5350 @ 80), (N/A, 20), (0 ms), NO-OUTDOOR, DFS, AUTO-BW
        (5725 - 5850 @ 80), (N/A, 33), (N/A)
        (57240 - 59400 @ 2160), (N/A, 28), (N/A)
        (59400 - 63720 @ 2160), (N/A, 44), (N/A)
        (63720 - 65880 @ 2160), (N/A, 28), (N/A)
```

There are many modification methods; refer to different kernel versions:

[https://wireless.docs.kernel.org/en/latest/en/developers/regulatory/crda.html](https://wireless.docs.kernel.org/en/latest/en/developers/regulatory/crda.html)

Android 12.0 uses updating the `net/wireless/certs/sforshee.hex` file in the kernel and the `regulatory.db` and `regulatory.db.p7s` files.
