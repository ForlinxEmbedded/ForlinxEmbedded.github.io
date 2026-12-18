# OK3568 4.19.193 Android 11 Unlock Fails After Rebooting Once a Lock-Screen Password Is Set

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/11/2024 | V1.0 | Initial release |

## Overview

This guide describes how to resolve the issue where unlocking fails after rebooting once a lock-screen password has been set on Android.

Symptom: after setting a lock-screen password, rebooting and verifying the password fails, and the following log appears.

```verilog
...
06-26 15:20:35.717   282   282 I android.hardware.weaver@1.0-service: Weaver::readslotId:1
06-26 15:20:35.718   447  1416 E SyntheticPasswordManager: weaver read failed (INCORRECT_KEY), slot: 1
06-26 15:20:35.733   918   941 D KeyguardViewMediator: setKeyguardEnabled(true)
...
```

Solution: disable OPTEE.

Source path: `sdk/device/rockchip/rk356x/BoardConfig.mk`

```diff
-PRODUCT_HAVE_OPTEE := true
+PRODUCT_HAVE_OPTEE := false
```

For a non-GMS version, disable OPTEE and use the default keymaster. For a GMS version, enable it and flash the Google attestation key.
