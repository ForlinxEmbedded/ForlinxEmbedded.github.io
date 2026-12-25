# OK1126B Linux 6.1.141 Using the Non-Protected OEM Zone

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/09/2026 | V1.0 | Initial release |

## Overview

This article describes how to use the Non-Protected OEM Zone on OK1126B. It applies to the OK1126B Linux 6.1.141 R1 materials. Other platforms may use this as a reference, but differences exist between platforms and customers should adapt the steps to their own use.

## 1. Background

The customer needs to write a unique serial number (SN) in a specified format into OTP instead of using the cpuid. The customer provided the latest official Rockchip manual dated 2026-04-08, which supports the Non-Protected OEM Zone.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-linux-6-1-141-using-the-non-protected-oem-zone-en/e15_10_img024.png)

## 2. Modification Method

### 2.1 Modifying U-Boot

Modify `rkbin/RKTRUST/RV1126BTRUST.ini`:

```diff
diff --git a/rkbin/RKTRUST/RV1126BTRUST.ini b/rkbin/RKTRUST/RV1126BTRUST.ini
index 1472b8e96..be1015ca5 100644
--- a/rkbin/RKTRUST/RV1126BTRUST.ini
+++ b/rkbin/RKTRUST/RV1126BTRUST.ini
@@ -8,7 +8,7 @@ SEC=1
 PATH=bin/rv11/rv1126b_bl31_v1.11.elf
 ADDR=0x0
 [BL32_OPTION]
-SEC=0
+SEC=1
 PATH=bin/rv11/rv1126b_bl32_v1.04.bin
 ADDR=0x48400000
 [BL33_OPTION]
```

Because the OK1126B U-Boot is not open source, contact Forlinx if you need it.

### 2.2 Modifying the Device Tree

Edit the device tree to add the OTP node:

```diff
diff --git a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK1126B-S-common.dtsi b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK1126B-S-common.dtsi
index 18785d553..b7cb5c7f0 100644
--- a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK1126B-S-common.dtsi
+++ b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK1126B-S-common.dtsi
@@ -119,6 +119,17 @@ simple-audio-card,codec {
                         sound-dai = <&pdm_codec>;
                 };
         };
+
+       firmware {
+               optee: optee {
+               compatible = "linaro,optee-tz";
+               method = "smc";
+               status = "okay";
+               };
+       };
+       secure_otp: secure-otp {
+               compatible = "rockchip,secure-otp";
+               rockchip,otp-size = <32>;
 };
 
 &fspi0 {
```

### 2.3 Modifying the Kernel

The kernel already enables `CONFIG_TEE=y` and `CONFIG_OPTEE=y` by default; you only need to enable `CONFIG_NVMEM_ROCKCHIP_SEC_OTP=y`:

```diff
diff --git a/kernel-6.1/arch/arm64/configs/OK1126B-S-linux_defconfig b/kernel-6.1/arch/arm64/configs/OK1126B-S-linux_defconfig
index 37268db13..f75d27745 100644
--- a/kernel-6.1/arch/arm64/configs/OK1126B-S-linux_defconfig
+++ b/kernel-6.1/arch/arm64/configs/OK1126B-S-linux_defconfig
@@ -646,6 +646,7 @@ CONFIG_PHY_ROCKCHIP_USBDP=y
 CONFIG_RAS=y
 CONFIG_NVMEM_ROCKCHIP_EFUSE=y
 CONFIG_NVMEM_ROCKCHIP_OTP=y
+CONFIG_NVMEM_ROCKCHIP_SEC_OTP=y
 CONFIG_TEE=y
 CONFIG_OPTEE=y
 CONFIG_RK_HEADSET=y
```

Modify `kernel-6.1/drivers/tee/optee/smc_abi.c` to disable dynamic shared memory and use static (reserved) shared memory instead:

```diff
diff --git a/kernel-6.1/drivers/tee/optee/smc_abi.c b/kernel-6.1/drivers/tee/optee/smc_abi.c
index e6e0428f8..0f0c12d22 100644
--- a/kernel-6.1/drivers/tee/optee/smc_abi.c
+++ b/kernel-6.1/drivers/tee/optee/smc_abi.c
@@ -1394,9 +1394,13 @@ static int optee_probe(struct platform_device *pdev)
         }
  
         /*
 -        * Try to use dynamic shared memory if possible
 +        * RV1126B's OP-TEE (BL32) is built with CFG_CORE_DYN_SHM but its
 +        * secure world only reliably supports the reserved (static) shared
 +        * memory. Forcing the dynamic pool makes optee pass an alloc_pages()
 +        * address that BL32 rejects with "Bad arg address" in std_smc_entry.
 +        * Skip dynamic SHM and fall through to the reserved SHM pool below.
          */
 -       if (sec_caps & OPTEE_SMC_SEC_CAP_DYNAMIC_SHM) {
 +       if (0 && (sec_caps & OPTEE_SMC_SEC_CAP_DYNAMIC_SHM)) {
                 /*
                  * If we have OPTEE_SMC_SEC_CAP_RPC_ARG we can ask
                  * optee_get_msg_arg() to pre-register (by having
```

Save the changes, then rebuild and update the image.

## 3. Testing on the Board

Write a `test.c` read/write program following the Rockchip manual:

```c
#include <stdio.h>
#include <string.h>
#include <fcntl.h>
#include <unistd.h>

#define OTP_PATH "/sys/bus/nvmem/devices/rockchip-secure-otp0/nvmem"

static int otp_read(unsigned int offset, unsigned char *buf, int len)
{
    int fd, ret;

    if ((offset % 4) || (len % 4))   /* Must be 4-byte aligned */
        return -1;

    fd = open(OTP_PATH, O_RDONLY);
    if (fd < 0)
        return -1;

    ret = lseek(fd, offset, SEEK_SET);
    if (ret < 0) {
        close(fd);
        return -1;
    }

    ret = read(fd, buf, len);
    close(fd);
    return ret;
}

static int otp_write(unsigned int offset, const unsigned char *buf, int len)
{
    int fd, ret;

    if ((offset % 4) || (len % 4))   /* Must be 4-byte aligned */
        return -1;

    fd = open(OTP_PATH, O_WRONLY);
    if (fd < 0)
        return -1;

    ret = lseek(fd, offset, SEEK_SET);
    if (ret < 0) {
        close(fd);
        return -1;
    }

    ret = write(fd, buf, len);
    close(fd);
    return ret;
}

int main(void)
{
    unsigned char wbuf[4] = { 0x11, 0x22, 0x33, 0x44 };
    unsigned char rbuf[4] = { 0 };
    int ret;

    ret = otp_write(0, wbuf, sizeof(wbuf));
    if (ret != sizeof(wbuf)) {
        printf("write fail, ret=%d\n", ret);
        return -1;
    }
    printf("write ok\n");

    memset(rbuf, 0, sizeof(rbuf));
    ret = otp_read(0, rbuf, sizeof(rbuf));
    if (ret != sizeof(rbuf)) {
        printf("read fail, ret=%d\n", ret);
        return -1;
    }
    printf("read: %02x %02x %02x %02x\n",
           rbuf[0], rbuf[1], rbuf[2], rbuf[3]);

    return 0;
}
```

Compile it into an executable for testing. Running the test writes `0x11, 0x22, 0x33, 0x44` to OTP by default:

```shell
root@OK1126B-buildroot:~# ./test1
write ok
read: 11 22 33 44
```

Afterwards, check with `hexdump` to confirm the write succeeded:

```shell
root@OK1126B-buildroot:~# hexdump -C -v /sys/bus/nvmem/devices/rockchip-secure-otp0/nvmem
00000000  11 22 33 44 00 00 00 00  00 00 00 00 00 00 00 00  |."3D............|
00000010  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  |................|
00000020
```

## 4. Attachment

Latest official Rockchip manual:

[Rockchip_Developer_Guide_OTP_CN.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2026/pdf/22794272/1789884685721-e11f6e15-789a-41cd-b309-b8fe0a5e8805.pdf)
