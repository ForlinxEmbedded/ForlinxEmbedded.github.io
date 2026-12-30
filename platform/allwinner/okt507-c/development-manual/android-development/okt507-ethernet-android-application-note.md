# OKT507 Ethernet Interface (Android Application Note)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Android 10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/07/2021 | V1.0 | Initial Version |
| 27/02/2023 | V1.1 | Added the method for setting the APN in the UI. |
| 23/06/2023 | V1.2 | Corrected the document formatting. |

## Overview

This document describes how to use the Ethernet interface on the OKT507-C development board; users can refer to it for operation.

## Fixing the MAC Address in Android

The MAC addresses of the two Ethernet ports change every time the Android system is reflashed. They can be calculated from the CPU serial number so that the MAC addresses remain fixed and unique.

## 1. Modifying `sunxi-gmac.c`

Path: `/OKT507-android-source/longan/kernel/linux-4.9/drivers/net/ethernet/allwinner/sunxi-gmac.c`

· Add header files.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719553943247-bd34d6e6-a932-4d34-ac2b-3670a04c2bc9.png)

· Modify the random MAC generation section: copy the `geth_check_addr` function, rename the two functions to `geth_check_addr0` and `geth_check_addr1`, and modify them as follows:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719553943475-dfab0065-6f7b-4a88-a0f6-dfde4ccb93fb.png)

· Add 0 and 1 here respectively.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719553943752-f2538f35-6975-4e46-b4f9-2cff35d1e21f.png)

## 2. Modifying `etherdevice.h`

Path: `/OKT507-android-source/longan/kernel/linux-4.9/include/linux/etherdevice.h`

· Add header files.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719553944006-0b42797b-770a-4ca3-897e-b316685087dc.png)

· The path at the arrow is an absolute path and must be adjusted to your actual situation.

· Add the code for calculating the MAC address.

```text
static inline int gmac0_mac_from_cpu_serial(u8 *gaddr)
{
    u32 inbuf[16]={0};
    u32 outbuf[4]={0};
    int ret;
    ret = sunxi_get_serial((u8 *)inbuf);
    printk("************Seria_forlinxl\t\t: %04x-----%08x-----%08x
",inbuf[2], inbuf[1], inbuf[0]);
    md5_transform(outbuf, inbuf);
    printk("************Serial_md5_output\t\t: %08x-----%08x-----%08x
",outbuf[0],outbuf[1],outbuf[2]);
    gaddr[0] = (outbuf[0] >> 24) & 0xfe;/* clear multicast bit */
    gaddr[1] = (outbuf[0] >> 16) | 0x02;/* set local assignment bit (IEEE802) */
    gaddr[2] = outbuf[0] >> 8;
    gaddr[3] = outbuf[0];
    gaddr[4] = outbuf[1] >> 24;
    gaddr[5] = outbuf[1] >> 16;

return 0;
}

static inline int gmac1_mac_from_cpu_serial(u8 *gaddr)
{
u32 inbuf[16]={0};
u32 outbuf[4]={0};
int ret;
ret = sunxi_get_serial((u8 *)inbuf);
printk("************Seria_forlinxl\t\t: %04x-----%08x-----%08x
",inbuf[2], inbuf[1], inbuf[0]);
md5_transform(outbuf, inbuf);
printk("************Serial_md5_output\t\t: %08x-----%08x-----%08x
",outbuf[0],outbuf[1],outbuf[2]);
gaddr[0] = (outbuf[1] >> 8) & 0xfe;/* clear multicast bit */
gaddr[1] = outbuf[1] | 0x02;/* set local assignment bit (IEEE802) */
gaddr[2] = outbuf[2] >> 24;
gaddr[3] = outbuf[2] >> 16;
gaddr[4] = outbuf[2] >> 8;
gaddr[5] = outbuf[2];

return 0;
}
```

## Displaying APN Settings in the Android UI

The Android UI on the T507 development board does not include APN settings. To configure APN through the UI, modify the Android source code as follows.

## 1. Modifying `CarrierConfigManager.java`

Path: `OKT507-android-source/android/frameworks/base/telephony/java/android/telephony/CarrierConfigManager.java`

· Add the following configuration:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719553944220-ab4c13ff-7035-4bc8-939a-daad1afe64f0.png)

Save, then compile according to the Build Manual and flash the development board.

## 2. How to View

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719553944758-f7134e09-67c7-4c8d-b0ec-6faca7eaa572.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719553945185-25f23b87-2186-4f47-a79f-922f005e30cb.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719553945635-52c1c6c8-f30c-425f-a288-fdf4fba6425e.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719553946090-2dccdd91-7571-4da9-b22a-478438d38efc.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719553946449-ab8aa333-e238-42f1-a7a4-87ba5d9f3645.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719553946885-8b09db67-eea0-40e3-b7b9-051d0634950b.png)
