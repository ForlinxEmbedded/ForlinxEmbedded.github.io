# OKA40i RTC Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/03/2021 | V1.0 | Initial Version |
| 30/08/2022 | V1.1 | Added the method for supporting the PCF8563 chip. |

## Overview

This document introduces RTC on the OKA40i-C development board; users can refer to it for operation.

## Changing the Time Zone

You may need to change the time zone when using the development board.

Method: `date -R` parses `/etc/localtime`, which points to `/usr/share/zoneinfo/$MainZone/$SubZone`. Therefore, simply select the desired time zone file and link `/etc/localtime` to `/usr/share/zoneinfo/$MainZone/$SubZone`. (The China/Shanghai time zone is used as an example below.)

1. View the `/etc/localtime` file.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-rtc/1719468242250_9653dd2b_8f7a_45e6_855a_86b15d6bcb39.png)

2. Delete the `localtime` file and create a symbolic link pointing to the Shanghai time zone file.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-rtc/1719468425211_31c1fbe7_dd59_4d2e_8540_0ba89fc5586a.png)

3. Check the time with `date -R`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-rtc/1719456868371_b52e986a_7778_4e80_9412_0d05dce4585f.png)

4. To save the time, run `hwclock -uw` to synchronize software time to hardware time; a coin cell battery is required to retain hardware time because it powers the RTC chip.

(`-uw` saves Universal Time; when read, the time zone offset is added to obtain the current local time.)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-rtc/1719468616123_ab26614e_e043_46e3_ab47_534d9c78ad03.png)

5. Reboot and check.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-rtc/1719456868779_d4722bf6_1ae1_4ce8_a6b8_5f85faf6fe8a.png)

## Adapting the PCF8563 Chip

1. Modify the driver (the latest source code already includes this modification).

Open `linux-3.10/drivers/rtc/rtc-pcf8563.c` and add the following around line 70:

```text
static int pcf8563_read_block_data(struct i2c_client *client, unsigned char reg,
                                   unsigned char length, unsigned char *buf)
{
        struct i2c_msg msgs[] = {
                {/* setup read ptr */
                        .addr = client->addr,
                        .len = 1,
                        .buf = &reg,
                },
                {
                        .addr = client->addr,
                        .flags = I2C_M_RD,
                        .len = length,
                        .buf = buf
                },
        };
        if ((i2c_transfer(client->adapter, msgs, 2)) != 2) {
                dev_err(&client->dev, "%s: read error
", __func__);
                return -EIO;
        }
        return 0;
}
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-rtc/1719456869016_6c172ce9_daf6_477f_8bf5_fd931acea0ae.png)

Find `static int pcf8563_probe` and add the following around line 274:

```text
int err;
unsigned char buf[1];
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-rtc/1719468986453_902a7790_6c56_455d_b2a9_a18c519df4fb.png)

Add the following around line 290:

```text
err = pcf8563_read_block_data(client, PCF8563_REG_TMRC, 1, buf);
if (err<0){
	dev_err(&client->dev,"%s: read error
",__func__);
	return err;
}
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-rtc/1719469050642_7e66b67c_d4f4_4b76_a029_afbe9df99d64.png)

2. Configure the driver.

Enter `linux-3.10` in the source code and run `make menuconfig ARCH=arm` to open the graphical configuration interface, then configure the PCF8563 driver along the following path:

Device Drivers --->

[*] Real Time Clock --->

<*> Philips PCF8563/Epson RTC8564

Alternatively, press `/` to open the search interface and search for `PCF8563`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-rtc/1719456869821_97b2d0b2_cccc_44bb_9ee9_134997c7c619.png)

Then press 1 to enter the PCF8563 configuration option and modify it.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-rtc/1719456870167_5acff229_4282_4da5_a529_df4a9ae6bc9b.png)

Use the spacebar to change the state: empty means not built, M means built as a module, and `*` means built into the kernel.

3. Modify the `.fex` file.

Finally, modify the `.fex` configuration file so the driver can be recognized and called. Taking the 1024x600 configuration file as an example, open `tools/pack/chips/sun8iw11p1/configs/OKA40i_C/sys_config1024x600.fex`, find `[twi2/rx8010]` around line 336, and add the configuration above it.

```text
[twi2/pcf8563]
compatible        = "nxp,pcf8563"
reg               = 0x51
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-rtc/1719456870463_02e05b0f_1125_4dfa_ac77_3c97fd6cce64.png)

4. Compile, package, and flash, then test whether it works according to the manual.
