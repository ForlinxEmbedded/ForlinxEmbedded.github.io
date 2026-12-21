# OK3568 4.19.193 Android 11 RTC Time Not Saved

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/12/2023 | V1.0 | Initial release |

## Scope

This guide applies mainly to the OKT3568-C platform running the Android 11 operating system. Other platforms can also use it as a reference, but differences exist between platforms, so customers need to adapt the steps to their own use.

## RTC Time Saving

### Modifying via the Serial Terminal

After removing and reinstalling the coin-cell battery used by the carrier board RTC, the system time could not be saved to the hardware RTC.

After checking with `i2cdetect` and `dmesg`, we can confirm:

- The I2C device (PCF8563) is correctly detected (shown as `UU`).
- The kernel driver `rtc-pcf8563` is loaded successfully and registered as `rtc0`.

However, `hwclock -w` still fails to write the time to the hardware RTC.

![RTC detection result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-rtc-time-not-saved-en/1775896673471_f1a354f9_e9ba_475e_8e91_db2d39a9b1eb.png)

![RTC driver registration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-rtc-time-not-saved-en/1775896692459_77ab6ec4_93ef_4b55_b9b8_9604029d10e4.png)

From the `dmesg` output, it indicates that the hardware clock cannot be read.

Set a software time and then use `hwclock -w` to save it to hardware; it reports that the file cannot be found.

![hwclock write error](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-rtc-time-not-saved-en/1775896724679_e1f51d0c_5207_4ee7_abdf_58aa869bb506.png)

The cause is that the `hwclock` tool looks for the old path `/dev/misc/rtc` by default, while the RTC device node actually generated in the system is `/dev/rtc0`. The path mismatch prevents reading and writing the hardware time.

Therefore, you need to create a symbolic link. Note that you must first run `hwclock -w` once to store the time into the RTC; otherwise, a direct symbolic link will still fail after the board reboots.

![Creating the RTC symbolic link](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-rtc-time-not-saved-en/1775896749603_0ad7c191_1406_42a2_a96f_92126e1c4e22.png)

This way, the software time can be saved to the hardware RTC chip.

### Modifying the Source Code

There is no time in the RTC chip by default, and if the chip is not fully discharged, its time may be lost. When the chip contains a time, driver 1 is used.

Reading `/dev/rtc0` — this node exists on the development board, so the time can be saved and read normally. When the chip has no time, driver 2 is used.

Reading `/dev/misc/rtc` — this node does not exist on the development board, so the time cannot be saved or read.

Method: replace `kernel/drivers/rtc/hctosys.c` in the source code (after modification, if the chip has no time or the time is lost, a time will be written automatically).

[hctosys.c](https://forlinx-book.yuque.com/attachments/yuque/0/2026/c/58711201/1775896848779-90135584-7634-4f67-bb63-d69266f00fb9.c)
