# OK536x-C Secure Boot Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK536 platforms. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/05/2025 | V1.0 | Initial Version |

## I. Introduction

**Brief Description**

This document describes how to configure the OK536x-C security solution, including firmware and key flashing, secure boot, secure system setup, and firmware key configuration.

## II. Building Secure Firmware

### 1. Full Source Tree Build

Following the compilation manual, run

./build.sh config // configure the build; select linux, buildroot, t536, OKT536-C, default, and linux-5.10-origin in order

Modify `device/config/chips/t536/configs/OKT536-C/sys_config.fex`.

Add `burn_key = 1` under `[target]`.

```text
[target]
power_mode      = 2
burn_key        = 1
```

Modify `device/config/chips/t536/configs/OKT536-C/uboot-2023/uboot-board.dts`.

Modify `&target`.

```text
&target {
        auto_fel = <1>;
        burn_key = <1>;
};
```

```text
./build.sh  //start a full build
```

The build completes as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200830418_74e3b1a9_fb93_42ef_a810_384028f258f0.jpg)

### 2. Generating Secure Keys

#### 2.1 Generating Keys through the Build

After the full source tree build completes, enter the SDK directory and run:

```text
./build/createkeys
```

Select `t536` and continue building; the result is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200830520_24109ae6_1896_4377_8906_8c0903e9e7b2.jpg)

To regenerate the secure keys, run:

```text
./build/createkeys -f
```

**The generated secure keys must be stored safely; make a backup yourself.**

#### 2.2 Secure Key Storage Location

The generated secure keys are stored in `out\t536\common\keys`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200830603_f65a9f93_b73f_486b_8eba_6386cfdbf4b7.jpg)

Among them, `rotpk.bin` must be programmed into the eFuse area of the chip; the other files are private keys used together with it. If `rotpk.bin` programmed into the chip does not match the private key files used for later packaging, the firmware cannot be flashed.

The eFuse integrated in the SoC is OTP memory: `rotpk.bin` can be programmed only once. A board programmed with a `rotpk.bin` is bound to that key; if `rotpk.bin` is lost, the board can no longer be flashed or used.

### 3. Packaging Secure Firmware

After the secure keys are generated, run the secure firmware packaging command in the SDK directory:

```text
./build.sh pack_secure
```

After packaging completes, the result is as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200830683_355cbe39_54d4_46a5_98bd_90eb3e9ff5ff.jpg)

The generated images are in the SDK `out` directory, as shown below:

(The actual generated image name may vary; an image containing "secure" is the secure firmware. The image generated from Forlinx source is `t536_linux_OKT536-C_uart0_secure_v0.img`.)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200830761_18b5ad27_7ac6_4b4e_a0ef_47b415f384a1.jpg)

The following errors, if encountered during compilation, can be ignored:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200830848_55ec762a_72ad_4cc8_ad53_db28b3380d49.jpg)

## III. Flashing Secure Firmware

### 1. Flashing the Secure Firmware

Open the firmware flashing tool ![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200830932_cf88d689_7421_46f7_9360_1615772b2620.jpg) and select the image to flash.

First select the image:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200831004_cfcca896_6ae3_4913_a755_df4fca343df2.jpg)

Hold the `fel` button on the board while powering it on to enter flashing mode automatically, then wait for completion.

### 2. Flashing the Secure Key

Open the key flashing tool ![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200831089_cbb8a794_9898_42d6_aac5_a02a443decc1.jpg) to flash the secure key. **(Close PhoenixSuit first.)**

Usage is as follows:

Open `DragonSNConfig.exe` and select ***Configure Key***.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200831162_9b2dd745_a37c_41fd_a101_a4e888894844.jpg)

**Select Global Configuration:**

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200831234_57c33211_108b_4698_abfb_04e5c9dd8c5f.jpg)

Configure as shown below (click OK after configuring):

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200831316_2b21a9c0_796c_4469_84a6_07d9d91ffa5e.jpg)

Select **Add**.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200831387_7dab2545_2cbe_4286_869c_4c18f6792f97.jpg)

Select **rotpk** as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200831472_52cef399_2ed7_4a0f_97ef_54ee8fc02824.jpg)

After configuring, keep only **rotpk**; delete any other items.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200831556_f7eff2c6_d652_48e9_90f4_828ba7d9556a.jpg)

Return to the main page, select **Import File**, and choose the compiled `rotpk.bin`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200831638_cd478329_eb24_43ec_8de5_f146c44f36da.jpg)

Connect the OTG cable and reboot the board; flashing starts automatically:

The serial console prints the following:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200831729_8b50d0d0_ada8_452b_9345_847c53a4bfd8.jpg)

Wait for flashing to complete, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200831822_8da85d54_d92e_480a_a07f_692283af20ab.jpg)

## IV. Configuration Files

The configuration files are as follows:

`device/config/chips/t536/configs/default/dragon_toc.cfg`

You can select which items to encrypt with keys; the boxed items below are the U-Boot and kernel image files.

For details, refer to Chapter 4 ("4.2 Secure Firmware Configuration") of the vendor document *Linux Secure Development Guide*.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-secure-boot-configuration/1747200831903_e2e900c1_bbe6_40ed_acf2_e593bd3d3cad.jpg)
