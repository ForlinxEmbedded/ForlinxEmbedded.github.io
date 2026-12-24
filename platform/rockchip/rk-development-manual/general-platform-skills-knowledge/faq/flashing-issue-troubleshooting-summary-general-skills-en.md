# Flashing Issue Troubleshooting Summary (General Skills)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/05/2026 | V1.0 | Initial release |


## Overview

This document summarizes common flashing issues. OK3568 is used as the example, but the troubleshooting steps also apply to other platforms.

## 1. Device Manager Does Not Recognize the Device

For example:

![Device Manager with unrecognized device](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194559749_abf57f98_8e64_483c_b5ec_097d8b0834b1.png)

![Device Manager driver warning](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194571320_7e1c02f0_6de0_48bf_ba14_29db564cb68e.png)

Solution: 1. Check whether the driver is installed; 2. Reverse the USB connection; 3. Try a different USB cable.

1. Check the driver:

![Checking the installed driver](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194586137_3fbe5126_00ae_437a_b2fb_c0e8bdea7dcc.png)

2. Switch from the normal USB connection to the reversed connection:

![Reversing the USB connection](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194601429_aa548c33_f307_49d9_b04e_a6194eb7dc38.png)

![Reversed USB connection detail](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194610643_d9b8b8d8_2d88_4384_9cec_2463be76f107.png)

## 2. Wrong Flashing Device Selected in the Tool

Solution: Select eMMC under Advanced Features.

![Selecting eMMC in Advanced Features](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194627269_147a6930_ee0e_43bb_8268_bf3293c75d99.png)

## 3. Is the Switch Set to OFF?

For a custom carrier board, also check whether the ID pin is pulled high or connected to ground.

![Switch position](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194641297_8a052e52_eee6_4fc2_96c8_fba8f1b55bdc.png)

## 4. Did You Click "Erase All"?

![Erase All button](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194653970_742cc31e_cefa_499a_9c21_ae516f42befa.png)

## 5. Serial Terminal Displays "Please Contact Forlinx"

This message means the device is not connected. Replace the USB cable.

## 6. Try the Latest Flashing Tool

If flashing consistently fails, contact technical support to obtain the latest flashing tool.

## 7. If the Loader Device Is Not Detected, Flash in MaskRom Mode

Hold the MaskRom button on the development board and then press the Reset button to enter MaskRom mode. The flashing procedure is the same as in Loader mode.

![MaskRom button location](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194670768_e14e4ffb_4a04_4cbf_8980_2b410bf038f7.png)

## 8. Check the PC Operating System

Check in Windows Settings whether the system is Windows 10. Windows 10 is recommended.

## 9. Is a TF Card Inserted During Flashing?

Do not insert a TF card when flashing an image over the serial/USB interface.

## 10. Does the Board Support the Image You Are Flashing?

For example, the 3568 1+8 variant cannot flash Ubuntu. If you are unsure of your board model, contact your sales engineer.

## 11. Check Whether the Carrier Board Uses a Custom Image or the Factory Image

If a custom image is used, the issue may be a partition table configuration problem. See "OK3568 4.19.206 Buildroot Resizing the eMMC Partition" for how to modify the partition size.

## 12. "Failed to Prepare IDB" Error When Flashing Firmware

![Failed to Prepare IDB error](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194713186_e8f63857_0d30_4202_8b31_47170d949205.png)

On the RK3568 platform, MaskRom mode occasionally reports "Failed to Prepare IDB". We recommend flashing in Loader mode. If the error occurs frequently, contact technical support.

## 13. "Partition Definition Too Small, Image Too Large" Error

Solution: Click Switch Storage under Advanced Features and select eMMC.

![Switching storage to eMMC](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194735066_bc75974c_bb35_4e2f_bb30_fd0daff1d5c7.png)

## 14. Entered MaskRom Mode but Cannot Enter Loader Mode

Solution: 1. Unplug the USB cable, power off the board, and power it on again; 2. Flash directly in MaskRom mode.

## 15. Error During Step-by-Step Flashing

Troubleshooting approach: 1. Check whether the address matches the address specified in the device partition table.

![Checking the flashing address](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194752203_58273877_7582_4187_afb8_f41568aafe71.png)

2. Check whether the path points to the image file.

## 16. If All Other Methods Fail

Flash using a TF card. If TF card flashing also fails, send the board back for inspection.

## 17. Image Compiled from Source May Lose Data When Transferred to a PC (Low Probability)

This can prevent the image from being flashed. Solution: Compress the image before transferring, use a shared folder, or transfer it via a USB flash drive.

## 18. Reasons for Failure During Firmware Download

![Firmware download failure](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1770194764111_d032e1f7_dfd0_449f_9a7b_c6320521f377.png)

Cause analysis:

1. The wrong image was flashed (compare the size of the factory image with the image being flashed; a large difference indicates the wrong image).
2. The partition definition exceeds the flash capacity.

## 19. Check Whether the SoM Is Faulty

If the factory image cannot be flashed via Recovery or MaskRom mode, and TF card flashing also fails, the SoM is likely faulty. Contact your sales representative and return it for inspection.

## 20. OTG Flashing Succeeds but Boot Stalls in U-Boot

A typical boot failure log is shown below. Try upgrading the flashing tool to the latest version; normally the RKDevTool included in the user documentation package is sufficient.

```text
▒DDR V1.15 ec2fae0c96 huan.he 22/11/08-20:06:42
In
ddrconfig:15
DDR4, 324MHz
BW=32 Col=10 Bk=4 BG=2 CS0 Row=16 CS=1 Die BW=16 Size=2048MB
tdqss: cs0 dqs0: 168ps, dqs1: 120ps, dqs2: 72ps, dqs3: 48ps,

change to: 324MHz
clk skew:0x8b
PHY drv:clk:37,ca:37,DQ:37,odt:0
vrefinner:50%, vrefout:50%
dram drv:34,odt:0

change to: 528MHz
clk skew:0x8b
PHY drv:clk:37,ca:37,DQ:37,odt:0
vrefinner:50%, vrefout:50%
dram drv:34,odt:0

change to: 780MHz
clk skew:0x8b
PHY drv:clk:37,ca:37,DQ:37,odt:139
vrefinner:50%, vrefout:61%
dram drv:34,odt:120

change to: 1560MHz(final freq)
clk skew:0x8b
PHY drv:clk:37,ca:37,DQ:37,odt:139
vrefinner:50%, vrefout:61%
dram drv:34,odt:120
cs 0:
the read training result:
DQS0:0x32, DQS1:0x30, DQS2:0x2c, DQS3:0x33,
min  : 0xe  0xe  0xf  0x8  0x1  0x6  0x3  0x2 , 0x8  0x6  0x2  0xa  0x6  0xb  0xa  0xa ,
       0x6  0x9  0x7  0xa  0x4  0x4  0x4  0x2 , 0x8  0x4  0x5  0x0  0x7  0x9  0x2  0x8 ,
mid  :0x27 0x27 0x28 0x21 0x1b 0x1f 0x1d 0x1b ,0x22 0x21 0x1b 0x24 0x20 0x25 0x22 0x24 ,
      0x21 0x25 0x22 0x24 0x1f 0x1f 0x1f 0x1c ,0x23 0x20 0x20 0x1c 0x22 0x25 0x1f 0x23 ,
max  :0x41 0x40 0x41 0x3b 0x35 0x38 0x37 0x35 ,0x3d 0x3d 0x35 0x3f 0x3a 0x3f 0x3b 0x3e ,
      0x3c 0x41 0x3d 0x3f 0x3b 0x3b 0x3b 0x37 ,0x3e 0x3c 0x3c 0x39 0x3e 0x41 0x3c 0x3f ,
range:0x33 0x32 0x32 0x33 0x34 0x32 0x34 0x33 ,0x35 0x37 0x33 0x35 0x34 0x34 0x31 0x34 ,
      0x36 0x38 0x36 0x35 0x37 0x37 0x37 0x35 ,0x36 0x38 0x37 0x39 0x37 0x38 0x3a 0x37 ,
the write training result:
DQS0:0xac, DQS1:0xa2, DQS2:0x99, DQS3:0x94,
min  :0x92 0x97 0x96 0x91 0x88 0x8a 0x89 0x88 0x90 ,0x88 0x88 0x82 0x88 0x87 0x8b 0x89 0x8b 0x7e ,
      0x7e 0x84 0x84 0x83 0x82 0x7b 0x7c 0x7e 0x7a ,0x77 0x78 0x79 0x75 0x79 0x78 0x77 0x7a 0x78 ,
mid  :0xaf 0xb2 0xb1 0xad 0xa2 0xa5 0xa5 0xa4 0xac ,0xa2 0xa3 0x9c 0xa2 0xa2 0xa6 0xa4 0xa6 0x9a ,
      0x99 0x9e 0x9e 0x9e 0x9c 0x97 0x97 0x99 0x97 ,0x93 0x92 0x93 0x8f 0x94 0x94 0x92 0x94 0x94 ,
max  :0xcd 0xce 0xcd 0xca 0xbd 0xc1 0xc1 0xc1 0xc9 ,0xbd 0xbe 0xb6 0xbd 0xbd 0xc1 0xbf 0xc1 0xb7 ,
      0xb5 0xb9 0xb9 0xb9 0xb7 0xb3 0xb3 0xb5 0xb5 ,0xb0 0xad 0xae 0xa9 0xaf 0xb1 0xae 0xaf 0xb1 ,
range:0x3b 0x37 0x37 0x39 0x35 0x37 0x38 0x39 0x39 ,0x35 0x36 0x34 0x35 0x36 0x36 0x36 0x36 0x39 ,
      0x37 0x35 0x35 0x36 0x35 0x38 0x37 0x37 0x3b ,0x39 0x35 0x35 0x34 0x36 0x39 0x37 0x35 0x39 ,
out
U-Boot SPL board init
U-Boot SPL 2017.09-gaaca6ffec1-211203 #zzz (Dec 03 2021 - 18:42:16)
unknown raw ID phN
unrecognized JEDEC id bytes: 00, 00, 00
Trying to boot from MMC2
MMC error: The cmd index is 1, ret is -110
Card did not respond to voltage select!
mmc_init: -95, time 16
spl: mmc init failed with error: -95
Trying to boot from MMC1
SPL: A/B-slot: _a, successful: 0, tries-remain: 7
Trying fit image at 0x4000 sector
## Verified-boot: 0
## Checking atf-1 0x00040000 ... sha256(df3dd620f7...) + OK
## Checking uboot 0x00a00000 ... sha256(28b677eea0...) + OK
## Checking fdt 0x00b32b80 ... sha256(e00fe4da74...) + OK
## Checking atf-2 0xfdcc1000 ... sha256(455304ad25...) + OK
## Checking atf-3 0x0006a000 ... sha256(919db4e965...) + OK
## Checking atf-4 0xfdcd0000 ... sha256(d4e8257343...) + OK
## Checking atf-5 0xfdcce000 ... sha256(cb025e3a5b...) + OK
## Checking atf-6 0x00068000 ... sha256(6e9d32ba23...) + OK
## Checking optee 0x08400000 ... sha256(af414b9c9f...) + OK
Jumping to U-Boot(0x00a00000) via ARM Trusted Firmware(0x00040000)
Total: 315.304 ms

INFO:    Preloader serial: 2
NOTICE:  BL31: v2.3():v2.3-460-g2c8be93f9:huan.he
NOTICE:  BL31: Built : 19:45:17, Nov  8 2022
INFO:    GICv3 without legacy support detected.
INFO:    ARM GICv3 driver initialized in EL3
INFO:    pmu v1 is valid 220114
INFO:    dfs DDR fsp_param[0].freq_mhz= 1560MHz
INFO:    dfs DDR fsp_param[1].freq_mhz= 324MHz
INFO:    dfs DDR fsp_param[2].freq_mhz= 528MHz
INFO:    dfs DDR fsp_param[3].freq_mhz= 780MHz
INFO:    Using opteed sec cpu_context!
INFO:    boot cpu mask: 0
INFO:    BL31: Initializing runtime services
INFO:    BL31: Initializing BL32
I/TC:
I/TC: OP-TEE version: 3.13.0-651-gd84087907 #hisping.lin (gcc version 10.2.1 20201103 (GNU Toolchain for the A-profile Architecture 10.2-2020.11 (arm-10.16))) #5 Fri Sep 16 15:39:33 CST 2022 aarch64
I/TC: Primary CPU initializing
I/TC: Primary CPU switching to normal world boot
INFO:    BL31: Preparing for EL3 exit to normal world
INFO:    Entry point address = 0xa00000
INFO:    SPSR = 0x3c9
▒DDR V1.15 ec2fae0c96 huan.he 22/11/08-20:06:42
In
ddrconfig:15
DDR4, 324MHz
BW=32 Col=10 Bk=4 BG=2 CS0 Row=16 CS=1 Die BW=16 Size=2048MB
tdqss: cs0 dqs0: 168ps, dqs1: 120ps, dqs2: 72ps, dqs3: 48ps,

change to: 324MHz
clk skew:0x8b
PHY drv:clk:37,ca:37,DQ:37,odt:0
vrefinner:50%, vrefout:50%
dram drv:34,odt:0

change to: 528MHz
clk skew:0x8b
PHY drv:clk:37,ca:37,DQ:37,odt:0
vrefinner:50%, vrefout:50%
dram drv:34,odt:0

change to: 780MHz
clk skew:0x8b
PHY drv:clk:37,ca:37,DQ:37,odt:139
vrefinner:50%, vrefout:61%
dram drv:34,odt:120

change to: 1560MHz(final freq)
clk skew:0x8b
PHY drv:clk:37,ca:37,DQ:37,odt:139
vrefinner:50%, vrefout:61%
dram drv:34,odt:120
cs 0:
the read training result:
DQS0:0x34, DQS1:0x31, DQS2:0x2d, DQS3:0x35,
min  : 0xf  0xf  0xf  0x9  0x2  0x7  0x5  0x3 , 0x9  0x6  0x1  0xa  0x5  0xb  0x9  0xa ,
       0x6  0x9  0x7  0xa  0x5  0x5  0x5  0x1 , 0x9  0x5  0x5  0x1  0x7  0x9  0x3  0x9 ,
mid  :0x29 0x28 0x29 0x22 0x1c 0x20 0x1f 0x1d ,0x23 0x21 0x1b 0x25 0x1f 0x25 0x22 0x23 ,
      0x22 0x25 0x22 0x25 0x21 0x20 0x20 0x1d ,0x24 0x21 0x21 0x1e 0x23 0x26 0x20 0x25 ,
max  :0x43 0x42 0x43 0x3c 0x37 0x39 0x39 0x37 ,0x3d 0x3d 0x35 0x40 0x3a 0x3f 0x3b 0x3d ,
      0x3e 0x42 0x3e 0x40 0x3d 0x3c 0x3c 0x39 ,0x40 0x3e 0x3e 0x3b 0x40 0x43 0x3e 0x41 ,
range:0x34 0x33 0x34 0x33 0x35 0x32 0x34 0x34 ,0x34 0x37 0x34 0x36 0x35 0x34 0x32 0x33 ,
      0x38 0x39 0x37 0x36 0x38 0x37 0x37 0x38 ,0x37 0x39 0x39 0x3a 0x39 0x3a 0x3b 0x38 ,
the write training result:
DQS0:0xac, DQS1:0xa2, DQS2:0x99, DQS3:0x94,
min  :0x92 0x96 0x95 0x90 0x88 0x89 0x89 0x89 0x90 ,0x87 0x87 0x81 0x87 0x87 0x8b 0x89 0x8b 0x7f ,
      0x7e 0x84 0x84 0x83 0x82 0x7b 0x7d 0x7e 0x7a ,0x77 0x77 0x78 0x74 0x79 0x78 0x76 0x7a 0x78 ,
mid  :0xaf 0xb2 0xb0 0xad 0xa2 0xa4 0xa5 0xa5 0xac ,0xa2 0xa3 0x9b 0xa2 0xa2 0xa6 0xa4 0xa6 0x9b ,
      0x99 0x9e 0x9e 0x9e 0x9c 0x97 0x98 0x99 0x97 ,0x93 0x92 0x93 0x8e 0x93 0x94 0x92 0x94 0x94 ,
max  :0xcd 0xce 0xcc 0xca 0xbd 0xc0 0xc1 0xc1 0xc8 ,0xbd 0xbf 0xb6 0xbe 0xbd 0xc2 0xbf 0xc1 0xb7 ,
      0xb5 0xb9 0xb9 0xb9 0xb7 0xb3 0xb3 0xb5 0xb4 ,0xb0 0xad 0xae 0xa9 0xae 0xb1 0xae 0xaf 0xb1 ,
range:0x3b 0x38 0x37 0x3a 0x35 0x37 0x38 0x38 0x38 ,0x36 0x38 0x35 0x37 0x36 0x37 0x36 0x36 0x38 ,
      0x37 0x35 0x35 0x36 0x35 0x38 0x36 0x37 0x3a ,0x39 0x36 0x36 0x35 0x35 0x39 0x38 0x35 0x39 ,
out
U-Boot SPL board init
U-Boot SPL 2017.09-gaaca6ffec1-211203 #zzz (Dec 03 2021 - 18:42:16)
unknown raw ID phN
unrecognized JEDEC id bytes: 00, 00, 00
Trying to boot from MMC2
MMC error: The cmd index is 1, ret is -110
Card did not respond to voltage select!
mmc_init: -95, time 16
spl: mmc init failed with error: -95
Trying to boot from MMC1
SPL: A/B-slot: _a, successful: 0, tries-remain: 7
Trying fit image at 0x4000 sector
## Verified-boot: 0
## Checking atf-1 0x00040000 ... sha256(df3dd620f7...) + OK
## Checking uboot 0x00a00000 ... sha256(28b677eea0...) + OK
## Checking fdt 0x00b32b80 ... sha256(e00fe4da74...) + OK
## Checking atf-2 0xfdcc1000 ... sha256(455304ad25...) + OK
## Checking atf-3 0x0006a000 ... sha256(919db4e965...) + OK
## Checking atf-4 0xfdcd0000 ... sha256(d4e8257343...) + OK
## Checking atf-5 0xfdcce000 ... sha256(cb025e3a5b...) + OK
## Checking atf-6 0x00068000 ... sha256(6e9d32ba23...) + OK
## Checking optee 0x08400000 ... sha256(af414b9c9f...) + OK
Jumping to U-Boot(0x00a00000) via ARM Trusted Firmware(0x00040000)
Total: 315.270 ms

INFO:    Preloader serial: 2
NOTICE:  BL31: v2.3():v2.3-460-g2c8be93f9:huan.he
NOTICE:  BL31: Built : 19:45:17, Nov  8 2022
INFO:    GICv3 without legacy support detected.
INFO:    ARM GICv3 driver initialized in EL3
INFO:    pmu v1 is valid 220114
INFO:    dfs DDR fsp_param[0].freq_mhz= 1560MHz
INFO:    dfs DDR fsp_param[1].freq_mhz= 324MHz
INFO:    dfs DDR fsp_param[2].freq_mhz= 528MHz
INFO:    dfs DDR fsp_param[3].freq_mhz= 780MHz
INFO:    Using opteed sec cpu_context!
INFO:    boot cpu mask: 0
INFO:    BL31: Initializing runtime services
INFO:    BL31: Initializing BL32
I/TC:
I/TC: OP-TEE version: 3.13.0-651-gd84087907 #hisping.lin (gcc version 10.2.1 20201103 (GNU Toolchain for the A-profile Architecture 10.2-2020.11 (arm-10.16))) #5 Fri Sep 16 15:39:33 CST 2022 aarch64
I/TC: Primary CPU initializing
I/TC: Primary CPU switching to normal world boot
INFO:    BL31: Preparing for EL3 exit to normal world
INFO:    Entry point address = 0xa00000
INFO:    SPSR = 0x3c9


U-Boot 2017.09-g4e881c6-dirty #forlinx (Jul 25 2023 - 21:37:34 -0700)

Model: Forlinx OK3568-C
PreSerial: 2, raw, 0xfe660000
DRAM:  2 GiB
Sysmem: init
Relocation Offset: 7d346000
Relocation fdt: 7b9f8870 - 7b9fecf0
CR: M/C/I
dwmmc@fe2b0000: 1, dwmmc@fe2c0000: 2, sdhci@fe310000: 0
Bootdev(atags): mmc 0
MMC0: HS200, 200Mhz
PartType: EFI
boot mode: None
FIT: no signed, no conf required
DTB: rk-kernel.dtb
HASH(c): OK
I2c0 speed: 100000Hz
vsel-gpios- not found! Error: -2
vdd_cpu init 900000 uV
PMIC:  RK8090 (on=0x40, off=0x00)
vdd_logic init 900000 uV
vdd_gpu init 900000 uV
vdd_npu init 900000 uV
io-domain: OK
emmc ps same version
a1007_host_cert failed  1
params load
Could not find baseparameter partition
Model: Forlinx OK3568-C Board
download key pressed... entering download mode...
RKUSB: LUN 0, dev 0, hwpart 0, sector 0x0, count 0x1d5a000
|DDR V1.15 ec2fae0c96 huan.he 22/11/08-20:06:42
In
ddrconfig:15
DDR4, 324MHz
BW=32 Col=10 Bk=4 BG=2 CS0 Row=16 CS=1 Die BW=16 Size=2048MB
tdqss: cs0 dqs0: 168ps, dqs1: 120ps, dqs2: 72ps, dqs3: 72ps,

change to: 324MHz
clk skew:0x89
PHY drv:clk:37,ca:37,DQ:37,odt:0
vrefinner:50%, vrefout:50%
dram drv:34,odt:0

change to: 528MHz
clk skew:0x89
PHY drv:clk:37,ca:37,DQ:37,odt:0
vrefinner:50%, vrefout:50%
dram drv:34,odt:0

change to: 780MHz
clk skew:0x89
PHY drv:clk:37,ca:37,DQ:37,odt:139
vrefinner:50%, vrefout:61%
dram drv:34,odt:120

change to: 1560MHz(final freq)
clk skew:0x89
PHY drv:clk:37,ca:37,DQ:37,odt:139
vrefinner:50%, vrefout:61%
dram drv:34,odt:120
cs 0:
the read training result:
DQS0:0x31, DQS1:0x30, DQS2:0x2c, DQS3:0x32,
min  : 0xe  0xe  0xf  0x8  0x2  0x6  0x4  0x2 , 0x9  0x8  0x2  0xa  0x6  0xc  0xa  0xb ,
       0x7  0xa  0x8  0xb  0x4  0x4  0x4  0x2 , 0x8  0x4  0x4  0x1  0x7  0x8  0x2  0x8 ,
mid  :0x27 0x26 0x27 0x21 0x1b 0x1e 0x1d 0x1b ,0x22 0x22 0x1b 0x24 0x1f 0x25 0x22 0x24 ,
      0x21 0x24 0x22 0x24 0x1f 0x1f 0x1f 0x1c ,0x22 0x20 0x1f 0x1c 0x22 0x23 0x1e 0x23 ,
max  :0x40 0x3f 0x40 0x3a 0x34 0x37 0x36 0x34 ,0x3c 0x3c 0x34 0x3e 0x39 0x3e 0x3a 0x3d ,
      0x3c 0x3f 0x3c 0x3e 0x3b 0x3a 0x3a 0x37 ,0x3d 0x3c 0x3b 0x38 0x3d 0x3f 0x3b 0x3e ,
range:0x32 0x31 0x31 0x32 0x32 0x31 0x32 0x32 ,0x33 0x34 0x32 0x34 0x33 0x32 0x30 0x32 ,
      0x35 0x35 0x34 0x33 0x37 0x36 0x36 0x35 ,0x35 0x38 0x37 0x37 0x36 0x37 0x39 0x36 ,
the write training result:
DQS0:0xaa, DQS1:0xa0, DQS2:0x97, DQS3:0x97,
min  :0x90 0x93 0x93 0x8e 0x86 0x88 0x87 0x87 0x8e ,0x85 0x86 0x7f 0x85 0x85 0x89 0x88 0x89 0x7d ,
      0x7d 0x83 0x83 0x82 0x7f 0x79 0x7b 0x7d 0x78 ,0x7a 0x7b 0x7d 0x79 0x7d 0x7c 0x7a 0x7d 0x7d ,
mid  :0xad 0xaf 0xae 0xaa 0xa0 0xa2 0xa2 0xa1 0xaa ,0xa0 0xa0 0x99 0xa0 0xa0 0xa4 0xa3 0xa3 0x99 ,
      0x98 0x9d 0x9d 0x9c 0x9a 0x94 0x96 0x98 0x95 ,0x96 0x95 0x97 0x93 0x97 0x98 0x96 0x97 0x98 ,
max  :0xca 0xcb 0xca 0xc7 0xbb 0xbc 0xbe 0xbc 0xc6 ,0xbb 0xbb 0xb4 0xbb 0xbb 0xc0 0xbe 0xbe 0xb5 ,
      0xb4 0xb7 0xb8 0xb7 0xb6 0xb0 0xb1 0xb4 0xb3 ,0xb3 0xb0 0xb1 0xad 0xb2 0xb4 0xb2 0xb2 0xb4 ,
range:0x3a 0x38 0x37 0x39 0x35 0x34 0x37 0x35 0x38 ,0x36 0x35 0x35 0x36 0x36 0x37 0x36 0x35 0x38 ,
      0x37 0x34 0x35 0x35 0x37 0x37 0x36 0x37 0x3b ,0x39 0x35 0x34 0x34 0x35 0x38 0x38 0x35 0x37 ,
out
U-Boot SPL board init
U-Boot SPL 2017.09-gaaca6ffec1-211203 #zzz (Dec 03 2021 - 18:42:16)
unknown raw ID phN
unrecognized JEDEC id bytes: 00, 00, 00
Trying to boot from MMC2
MMC error: The cmd index is 1, ret is -110
Card did not respond to voltage select!
mmc_init: -95, time 16
spl: mmc init failed with error: -95
Trying to boot from MMC1
part_get_info_efi: *** ERROR: Invalid GPT ***
part_get_info_efi: ***        Using Backup GPT ***
Magic is incorrect.
Error validating A/B metadata from disk. Resetting and writing new A/B metadata to disk.
SPL: A/B-slot: _a, successful: 0, tries-remain: 7
Trying fit image at 0x4000 sector
## Verified-boot: 0
## Checking atf-1 0x00040000 ... sha256(d7623f2738...) + OK
## Checking uboot 0x00a00000 ... sha256(4e22848f55...) + OK
## Checking fdt 0x00b4f598 ... sha256(342a9b257e...) + OK
## Checking atf-2 0xfdcc1000 ... sha256(6cff1ca02d...) + OK
## Checking atf-3 0x0005c000 ... sha256(1ceb7c563d...) + OK
## Checking atf-4 0xfdcce000 ... sha256(673d5b3eb1...) + OK
## Checking atf-5 0xfdcd0000 ... sha256(59cdd7d1fa...) + OK
## Checking atf-6 0x0005a000 ... sha256(7a657e895a...) + OK
## Checking optee 0x08400000 ... sha256(9ffc99f1a2...) + OK
Jumping to U-Boot(0x00a00000) via ARM Trusted Firmware(0x00040000)
Total: 342.102 ms

INFO:    Preloader serial: 2
NOTICE:  BL31: v2.3():v2.3-896-g70d3deb59:huan.he, fwver: v1.45
NOTICE:  BL31: Built : 16:38:07, Mar  4 2025
INFO:    GICv3 without legacy support detected.
INFO:    ARM GICv3 driver initialized in EL3
INFO:    pmu v1 is valid 220114
INFO:    l3 cache partition cfg-0
INFO:    dfs DDR fsp_param[0].freq_mhz= 1560MHz
INFO:    dfs DDR fsp_param[1].freq_mhz= 324MHz
INFO:    dfs DDR fsp_param[2].freq_mhz= 528MHz
INFO:    dfs DDR fsp_param[3].freq_mhz= 780MHz
INFO:    Using opteed sec cpu_context!
INFO:    boot cpu mask: 0
INFO:    BL31: Initializing runtime services
INFO:    BL31: Initializing BL32
I/TC:
I/TC: OP-TEE version: 3.13.0-891-g9f2aca7d1 #hisping.lin (gcc version 10.2.1 20201103 (GNU Toolchain for the A-profile Architecture 10.2-2020.11 (arm-10.16))) #2 Thu Oct 31 10:26:19 CST 2024 aarch64, fwver: v2.15
I/TC: OP-TEE memory: TEEOS 0x200000 TA 0xc00000 SHM 0x200000
I/TC: Primary CPU initializing
I/TC: CRYPTO_CRYPTO_VERSION_NEW no support. Skip all algo mode check.
I/TC: Primary CPU switching to normal world boot
INFO:    BL31: Preparing for EL3 exit to normal world
INFO:    Entry point address = 0xa00000
INFO:    SPSR = 0x3c9


U-Boot 2017.09 (Mar 19 2026 - 11:28:41 +0000)

Model: Forlinx OK3568-C
MPIDR: 0x0
PreSerial: 2, raw, 0xfe660000
DRAM:  2 GiB
Sysmem: init
Relocation Offset: 7d110000
Relocation fdt: 7b7f9268 - 7b7fecd0
CR: M/C/I
optee api revision: 2.0
dwmmc@fe2b0000: 1, dwmmc@fe2c0000: 2, sdhci@fe310000: 0
Repair the Primary gpt table OK!
Bootdev(atags): mmc 0
MMC0: HS200, 200Mhz
PartType: EFI
TEEC: Waring: Could not find security partition
E/TC:? 0 storage_check_security_level_flag:561 Not support security level!
DM: v1
boot mode: normal
Failed to load DTB, ret=-19
No valid DTB, ret=-22
Failed to get kernel dtb, ret=-22
io-domain: OK
Failed to get scmi clk dev
otp spec: a
dmc_fsp failed, ret=-19
*** Warning - bad CRC, using default environment

Model: Forlinx OK3568-C
eth0 mac from vendor_storage is dd:dc:26:bd:b5:56
eth0 mac from vendor_storage is invalid! try to read from eeprom
read get eep chip error
eth0 mac from eeprom is dd:dc:26:bd:b5:56
eth0 mac from eeprom is invalid, use cpuid to generate mac address
eth0 mac from cpuid to generate is de:26:b5:98:8c:56
eth0 mac is valid!!
eth1 mac from vendor_storage is de:bd:65:93:49:ed
eth1 mac from vendor_storage is invalid! try to read from eeprom
read get eep chip error
eth1 mac from eeprom is de:bd:65:93:49:ed
eth1 mac from eeprom is invalid, use cpuid to generate mac address
eth1 mac from cpuid to generate is de:bd:65:93:49:ed
eth1 mac is valid!!
write mac to vendor_storage
CLK: (sync kernel. arm: enter 816000 KHz, init 816000 KHz, kernel 0N/A)
  apll 816000 KHz
  dpll 780000 KHz
  gpll 1188000 KHz
  cpll 1000000 KHz
  npll 24000 KHz
  vpll 24000 KHz
  hpll 24000 KHz
  ppll 200000 KHz
  armclk 816000 KHz
  aclk_bus 150000 KHz
  pclk_bus 50000 KHz
  aclk_top_high 300000 KHz
  aclk_top_low 200000 KHz
  hclk_top 150000 KHz
  pclk_top 50000 KHz
  aclk_perimid 300000 KHz
  hclk_perimid 150000 KHz
  pclk_pmu 100000 KHz
I2c0 speed: 100000Hz
params load
normal mode
Net:   clk_get_by_name(master_bus) failed: -22
FEC: can't find phy-handle
clk_get_by_name(master_bus) failed: -22
eth1: ethernet@fe010000, eth0: ethernet@fe2a0000
Hit key to stop autoboot('CTRL+C'):  0
ANDROID: reboot reason: "(none)"
Not AVB images, AVB skip
No valid android hdr
Android image load failed
Android boot failed, error -1.
## Booting FIT Image FIT: No fit blob
FIT: No FIT image

## Booting Rockchip Format Image
Could not find kernel partition, ret=-1
MMC: no card present
mmc_init: -123, time 2
switch to partitions #0, OK
mmc0(part 0) is current device
Failed to mount ext2 filesystem...
** Unrecognized filesystem type **
## Error: "mtd_boot" not defined
## Error: "mtd_boot" not defined
## Error: "mtd_boot" not defined
starting USB...
No working controllers found
USB is stopped. Please issue 'usb start' first.
starting USB...
No working controllers found
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19missing environment variable: pxeuuid
missing environment variable: bootfile
Retrieving file: pxelinux.cfg/01-de-bd-65-93-49-ed
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19missing environment variable: bootfile
Retrieving file: pxelinux.cfg/00000000
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19missing environment variable: bootfile
Retrieving file: pxelinux.cfg/0000000
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19missing environment variable: bootfile
Retrieving file: pxelinux.cfg/000000
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19missing environment variable: bootfile
Retrieving file: pxelinux.cfg/00000
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19missing environment variable: bootfile
Retrieving file: pxelinux.cfg/0000
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19missing environment variable: bootfile
Retrieving file: pxelinux.cfg/000
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19missing environment variable: bootfile
Retrieving file: pxelinux.cfg/00
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19missing environment variable: bootfile
Retrieving file: pxelinux.cfg/0
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19missing environment variable: bootfile
Retrieving file: pxelinux.cfg/default-arm-rockchip
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19missing environment variable: bootfile
Retrieving file: pxelinux.cfg/default-arm
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19missing environment variable: bootfile
Retrieving file: pxelinux.cfg/default
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19Config file not found
starting USB...
No working controllers found
Could not get PHY for ethernet@fe010000: addr 0
phy_connect() failedFAILED: -19Could not get PHY for ethernet@fe2a0000: addr 0
phy_connect() failedFAILED: -19---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
3:Change kernel loglevel( level 1 )
4:Enable PCIE3 function( state on)
---------------------------------------------

```text
## 21. Large Image: SD Card Creation Fails with Tool V1.76 When Image Exceeds 4 GB

![SD card creation tool](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1780908193702_ff8b59f1_837f_4a36_9a17_1d02394aaa2b.png)

Cause: Version 1.76 of the SD card creation tool defaults to FAT32, which does not support files larger than 4 GB. Modify `config.ini`.

| ![config.ini setting](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1780908279396_2e9ea350_0551_4057_93d9_4209e2a78ed2.png) |
| --- |

## 22. OK3576 with Factory Linux 6.1.118 Crashes When Flashing Linux 6.1.84 or Earlier via TF Card

OK3576 ships with Linux 6.1.118 by default. When flashing a Linux 6.1.84 or earlier image via TF card, the system crashes during the SPL boot stage; see the screenshot below.

![SPL crash log](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1789468963077_9a629d87_e0f8_4c1a_b193_c3ea97fdd726.png)

This issue reproduces on all hardware versions and is unrelated to hardware revision.

Cause:

Starting 05/05/2026, the factory default image shipped on SoMs was upgraded to Linux 6.1.118. At the beginning of TF card flashing, DDRbin and SPL load the factory image from eMMC and then load `uboot.img` from the TF card.

Taking Linux 6.1.84 as an example, when a flashing card is created from a Linux 6.1.84 `update.img`, the BL31 component on the card is the Linux 6.1.84 version.

Because the BL31 memory load address is fixed, the Linux 6.1.84 BL31 runtime region overlaps with the Linux 6.1.118 SPL image in memory, causing the SPL to crash.

Workaround:

Create the TF flashing card with a Linux 6.1.118 image, then replace `sdupdate.img` on the TF card with the older image you want to flash, keeping the same file name.

1. Run SD_Firmware_Tool to create a Linux 6.1.118 flashing card.
2. After the card is created, open the TF card storage partition and replace the original `sdupdate.img` with the target system image (for example, Linux 6.1.84), renaming the new file to `sdupdate.img`. Then flash as usual.

![Replacing sdupdate.img](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/flashing-issue-troubleshooting-summary-en/1789469246389_d235145c_aea0_4ed8_8de6_76ead29b3502.png)

## 23. Which Displays Are Supported During TF Card Flashing

The following displays are supported (provided they are registered and supported):

- RK3588: eDP, DSI
- RK3576: eDP, DSI

Display priority order: LVDS → eDP → DSI.
