# OK3568 5.10.160 Buildroot Unbinding and Rebinding an I2C Device from Its Driver

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/11/2024 | V1.0 | Initial release |

## 1. Overview
This document describes how to unbind a device on the I2C bus from its driver and bind it again.

## 2. Modification Method
This example uses the PCF8563T RTC chip on the I2C3 bus.

First, determine the I2C address of the RTC chip. The target device is `3-0051`:

```text
i2cdetect -r -y 3
```

![I2C device address](https://cdn.nlark.com/yuque/0/2024/png/45534390/1731380227704-be0a326b-5192-4af8-809f-6aa43b55e9fe.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_24%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

Locate the driver under the I2C bus. The PCF8563T currently uses `rtc-pcf8563`:

```text
root@OK3568-buildroot:~# cd /sys/bus/i2c/drivers
root@OK3568-buildroot:/sys/bus/i2c/drivers# ls
ES8323           elants_i2c          mp8865             rt5651
ES8326           es7202              os04a10            rtc-pcf8563
Goodix-TS        es7243e             otp_eeprom         sbs-battery
Goodix-TS-GT1X   es8311              ov13850            sii902x
LT6911UXC        es8316              ov13855            tc35874x
LT6911UXE        fan53555-regulator  ov4689             tcpci
LT7911D          gc8034              ov50c40            tpm_i2c_infineon
act8865          gsl3673             ov5695             tps65132
atmel_mxt_ts     husb311             ov7251             tps6586x
bq24735-charger  i2c_hid             rk628-bt1120-v4l2  ts3a227e
bq25700-charger  imx415              rk628-csi-v4l2     tsl2563
cw2017           imx464              rk808              tsl2583
cyapa            is31fl32xx          rk860-regulator    typec_fusb302
dummy            isl29018            rt5616             vm149c
edt_ft5x06       lp8752              rt5640             xz3216
elan_i2c         max98090            rt5645
```

Change to the driver directory and list its files. The `bind` and `unbind` files are available:

```text
root@OK3568-buildroot:/sys/bus/i2c/drivers/rtc-pcf8563# ls
3-0051  bind  uevent  unbind
```

Writing `3-0051` to `unbind` unbinds the device from the `rtc-pcf8563` driver. Writing it to `bind` binds the device to the driver again:

```text
root@OK3568-buildroot:/sys/bus/i2c/drivers/rtc-pcf8563# echo 3-0051 > unbind
root@OK3568-buildroot:/sys/bus/i2c/drivers/rtc-pcf8563# echo 3-0051 > bind
```

![Binding result](https://cdn.nlark.com/yuque/0/2024/png/45534390/1731459133794-f45bf7fb-4cbd-42ec-b0b2-0df0497f0741.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_24%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)
