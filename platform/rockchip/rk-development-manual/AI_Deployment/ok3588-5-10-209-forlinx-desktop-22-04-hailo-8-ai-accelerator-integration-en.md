# OK3588 5.10.209 Forlinx Desktop 22.04 Hailo-8 AI Accelerator Integration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/11/2025 | V1.0 | Initial release |

## Overview

The RK3588 CPU integrates an NPU with 6 TOPS of computing power. Some application scenarios require higher NPU performance, so users choose to add an AI accelerator.

The Hailo-8 AI accelerator provides 26 TOPS of computing power and uses a PCIe interface. It is highly adaptable and can be connected directly to the PCIe 3x4 connector on the OK3588 through an adapter board. This guide describes the software changes required to integrate the accelerator.

Hailo website: [Software Downloads | Hailo](https://hailo.ai/developer-zone/software-downloads/)

Hailo driver version: 4.22.

Development board test image: Ubuntu 22.04 R4.

### Notes

- The Hailo drivers, runtime library, and `.whl` files described below are available from the Hailo website. Registration is required to download them.
- If you want to install another Hailo version, make sure the package architecture is `arm64` or `amd64` as appropriate.

> The adaptation process consists of three parts: the driver, the application (HailoRT CLI tool), and the runtime library.

## 1. Installing the Driver

### 1.1 Installing the Header Files

Copy the attachment `linux-headers-aarch64.tar.gz` to the development board.

Copy the attachment `module.lds` to the development board.

Copy the attachment `System.map` to the development board.

Create a directory under the root directory and extract the header files.

```bash
root@ok3588:/# mkdir pxyheader
root@ok3588:/# date -s "20250829"
root@ok3588:/# tar xvzf linux-headers-aarch64.tar.gz -C pxyheader/
root@ok3588:/# cp module.lds /pxyheader/scripts/
root@ok3588:/# cp System.map /pxyheader/scripts/
```

Modify the symbolic links.

```bash
root@ok3588:/lib/modules/5.10.209# ln -sf /pxyheader/ build
root@ok3588:/lib/modules/5.10.209# ln -sf /pxyheader/ source
```

### 1.2 Downloading the Hailo Driver

Download the Hailo driver from GitHub: [GitHub - hailo-ai/hailort-drivers: The Hailo PCIe driver is required for interacting with a Hailo device over the PCIe interface](https://github.com/hailo-ai/hailort-drivers).

Copy the downloaded driver archive (attachment) to the development board.

```bash
root@ok3588:/# unzip hailort-drivers-hailort-v4.22.0.zip
```

### 1.3 Compiling the Driver

Go to `hailort-drivers-hailort-v4.22.0/linux/pcie` and compile the driver.

```text
root@ok3588:/hailort-drivers-hailort-v4.22.0/linux/pcie# make all
******************************************************************************
Kernel version: 5.10.209
******************************************************************************
make[1]: Entering directory '/pxyheader'
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/src/pcie.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/src/fops.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/src/sysfs.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/src/nnc.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/src/soc.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/../../common/fw_validation.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/../../common/fw_operation.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/../../common/pcie_common.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/../../common/vdma_common.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/../../common/hailo_resource.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/../utils/logs.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/../vdma/vdma.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/../vdma/memory.o
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/../vdma/ioctl.o
  LD [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/hailo_pci.o
  MODPOST /hailort-drivers-hailort-v4.22.0/linux/pcie/Module.symvers
  CC [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/hailo_pci.mod.o
  LD [M]  /hailort-drivers-hailort-v4.22.0/linux/pcie/hailo_pci.ko
make[1]: Leaving directory '/pxyheader'
```

### 1.4 Installing the Driver

```text
root@ok3588:/hailort-drivers-hailort-v4.22.0/linux/pcie# make install
make[1]: Entering directory '/pxyheader'
  INSTALL /hailort-drivers-hailort-v4.22.0/linux/pcie/hailo_pci.ko
  DEPMOD  5.10.209
Warning: modules_install: missing 'System.map' file. Skipping depmod.
make[1]: Leaving directory '/pxyheader'
```

#### Checking the Driver Version

```text
root@ok3588:/# modinfo hailo_pci | grep version
version:        4.22.0
srcversion:     13235E3EDBEDA81E05780B5
root@ok3588:/# uname -a
Linux ok3588 5.10.209 #3 SMP Fri Feb 21 11:04:11 CST 2025 aarch64 aarch64 aarch64 GNU/Linux
```

## 2. Installing the HailoRT CLI Tool

After the development board is connected to the network, install the following package.

```bash
sudo apt install python3-pip
```

`hailort-4.22.0-cp310-cp310-linux_aarch64.whl` is provided in the attachment.

```bash
pip install hailort-4.22.0-cp310-cp310-linux_aarch64.whl -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 3. Installing the Runtime Library

`hailort_4.22.0_arm64.deb` is provided in the attachment.

```bash
dpkg -i hailort_4.22.0_arm64.deb
```

In a Hailo environment, the SDK, runtime library, and driver versions must be consistent. Check that the versions match.

```text
root@ok3588:/# pip list | grep hailo
hailort               4.22.0
root@ok3588:/# modinfo hailo_pci | grep version
version:        4.22.0
srcversion:     13235E3EDBEDA81E05780B5
root@ok3588:/# ls /usr/local/lib | grep libhailort
libhailort.so.4.22.0
root@ok3588:/# ls /usr/lib | grep libhailort
libhailort.so
libhailort.so.4.22.0
root@ok3588:/# hailortcli --version
HailoRT-CLI version 4.22.0
```

## 4. Validation

```text
root@ok3588:/# hailortcli run /yolov8n.hef
Running streaming inference (/yolov8n.hef):
  Transform data: true
    Type:      auto
    Quantized: true
[HailoRT] [error] Can't find hailort driver class. Can happen if the driver is not installed, if the kernel was updated or on some driver failure (then read driver dmesg log)
[HailoRT] [error] CHECK_SUCCESS failed with status=HAILO_DRIVER_NOT_INSTALLED(64) - Failed listing hailo devices
[HailoRT] [error] CHECK_SUCCESS failed with status=HAILO_DRIVER_NOT_INSTALLED(64)
[HailoRT] [error] CHECK_SUCCESS failed with status=HAILO_DRIVER_NOT_INSTALLED(64)
[HailoRT] [error] CHECK_SUCCESS failed with status=HAILO_DRIVER_NOT_INSTALLED(64)
[HailoRT] [error] CHECK_SUCCESS failed with status=HAILO_DRIVER_NOT_INSTALLED(64)
[HailoRT CLI] [error] CHECK_SUCCESS failed with status=HAILO_DRIVER_NOT_INSTALLED(64) - Failed creating vdevice
```

The error indicates that the driver is not installed. After manually loading the driver:

```text
root@ok3588:/# lsmod
Module                  Size  Used by
hailo_pci              77824  0
root@ok3588:/# lspci
00:00.0 PCI bridge: Rockchip Electronics Co., Ltd Device 3588 (rev 01)
01:00.0 Co-processor: Hailo Technologies Ltd. Hailo-8 AI Processor (rev 01)
root@ok3588:/# hailortcli run /yolov8n.hef
Running streaming inference (/yolov8n.hef):
  Transform data: true
    Type:      auto
    Quantized: true
[HailoRT] [error] CHECK failed - Failed to create vdevice. there are not enough free devices. requested: 1, found: 0
[HailoRT] [error] CHECK_SUCCESS failed with status=HAILO_OUT_OF_PHYSICAL_DEVICES(74)
[HailoRT] [error] CHECK_SUCCESS failed with status=HAILO_OUT_OF_PHYSICAL_DEVICES(74)
[HailoRT] [error] CHECK_SUCCESS failed with status=HAILO_OUT_OF_PHYSICAL_DEVICES(74)
[HailoRT] [error] CHECK_SUCCESS failed with status=HAILO_OUT_OF_PHYSICAL_DEVICES(74)
[HailoRT CLI] [error] CHECK_SUCCESS failed with status=HAILO_OUT_OF_PHYSICAL_DEVICES(74) - Failed creating vdevice
```

The messages above indicate that no device was detected. The device here is not the PCIe device but the AI accelerator itself, which must be detected by the `hailortcli scan` command.

### 4.1 Downloading the Firmware

```text
root@ok3588:/hailort-drivers-hailort-v4.22.0# ./download_firmware.sh
--2025-09-03 15:10:59--  https://hailo-hailort.s3.eu-west-2.amazonaws.com/Hailo8/4.22.0/FW/hailo8_fw.4.22.0.bin
Resolving hailo-hailort.s3.eu-west-2.amazonaws.com (hailo-hailort.s3.eu-west-2.amazonaws.com)... 3.5.244.164, 3.5.246.179, 52.95.148.186, ...
Connecting to hailo-hailort.s3.eu-west-2.amazonaws.com (hailo-hailort.s3.eu-west-2.amazonaws.com)|3.5.244.164|:443... connected.
HTTP request sent, awaiting response... 200 OK
Length: 164560 (161K) [binary/octet-stream]
Saving to: ‘hailo8_fw.4.22.0.bin’

hailo8_fw.4.22.0.bin           100%[===================================================>] 160.70K   293KB/s    in 0.5s

2025-09-03 15:11:05 (293 KB/s) - ‘hailo8_fw.4.22.0.bin’ saved [164560/164560]
```

```bash
root@ok3588:/hailort-drivers-hailort-v4.22.0# mkdir -p /lib/firmware/hailo
root@ok3588:/hailort-drivers-hailort-v4.22.0# cp hailo8_fw.4.22.0.bin /lib/firmware/hailo/hailo8_fw.bin
root@ok3588:/hailort-drivers-hailort-v4.22.0# sync
```

After rebooting:

```text
root@ok3588:~# echo 1 7 1 4 > /proc/sys/kernel/printk  # reduce kernel log output
root@ok3588:~# lsmod
Module                  Size  Used by
hailo_pci              77824  0
root@ok3588:~# dmesg | grep -i hailo
[    8.403638] hailo_pci: loading out-of-tree module taints kernel.
[    8.404263] hailo: Init module. driver version 4.22.0
[    8.404951] hailo 0000:01:00.0: Probing on: 1e60:2864...
[    8.404957] hailo 0000:01:00.0: Probing: Allocate memory for device extension, 13384
[    8.405001] hailo 0000:01:00.0: enabling device (0000 -> 0002)
[    8.405016] hailo 0000:01:00.0: Probing: Device enabled
[    8.405068] hailo 0000:01:00.0: Probing: mapped bar 0 - 00000000622227f3 16384
[    8.405077] hailo 0000:01:00.0: Probing: mapped bar 2 - 000000005735a7bf 4096
[    8.405084] hailo 0000:01:00.0: Probing: mapped bar 4 - 00000000d2ad2460 16384
[    8.405093] hailo 0000:01:00.0: Probing: Setting max_desc_page_size to 4096, (page_size=4096)
[    8.405112] hailo 0000:01:00.0: Probing: Enabled 64 bit dma
[    8.405117] hailo 0000:01:00.0: Probing: Using userspace allocated vdma buffers
[    8.405126] hailo 0000:01:00.0: Disabling ASPM L0s
[    8.405135] hailo 0000:01:00.0: Successfully disabled ASPM L0s
[    8.405498] hailo 0000:01:00.0: Writing file hailo/hailo8_fw.bin
[    8.450451] hailo 0000:01:00.0: File hailo/hailo8_fw.bin written successfully
[    8.450460] hailo 0000:01:00.0: Writing file hailo/hailo8_board_cfg.bin
[    8.450519] hailo 0000:01:00.0: File hailo/hailo8_board_cfg.bin written successfully
[    8.450523] hailo 0000:01:00.0: Writing file hailo/hailo8_fw_cfg.bin
[    8.450552] hailo 0000:01:00.0: File hailo/hailo8_fw_cfg.bin written successfully
[    8.529495] hailo 0000:01:00.0: NNC Firmware loaded successfully
[    8.529502] hailo 0000:01:00.0: FW loaded, took 124 ms
[    8.544537] hailo 0000:01:00.0: Probing: Added board 1e60-2864, /dev/hailo0
# Check the AI accelerator device
root@ok3588:~# hailortcli scan
Hailo Devices:
[-] Device: 0000:01:00.0
root@ok3588:~# hailortcli fw-control identify
Executing on device: 0000:01:00.0
Identifying board
Control Protocol Version: 2
Firmware Version: 4.22.0 (release,app,extended context switch buffer)
Logger Version: 0
Board Name: Hailo-8
Device Architecture: HAILO8
Serial Number: HLLWM2B230702876
Part Number: HM218B1C2FAE
Product Name: HAILO-8 AI ACC M.2 M KEY MODULE EXT TEMP
# Test run
root@ok3588:~# hailortcli run /yolov8n.hef
Running streaming inference (/yolov8n.hef):
  Transform data: true
    Type:      auto
    Quantized: true
Network yolov8n/yolov8n: 100% | 3125 | FPS: 624.29 | ETA: 00:00:00
> Inference result:
 Network group: yolov8n
    Frames count: 3125
    FPS: 624.30
    Send Rate: 6137.08 Mbit/s
    Recv Rate: 6098.73 Mbit/s
```

## 5. Tips

### 5.1 Checking Hailo Accelerator Utilization

Refer to the Hailo documentation: [https://hailo.ai/developer-zone/documentation/](https://hailo.ai/developer-zone/documentation/).

![Hailo accelerator utilization documentation](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-5-10-209-forlinx-desktop-22-04-hailo-8-ai-accelerator-integration-en/1762154669661_6c569d41_07fa_46a1_b161_5b5bd35801b2.png)

The returned columns are described below.

![Meanings of the utilization output columns](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AI_Deployment/ok3588-5-10-209-forlinx-desktop-22-04-hailo-8-ai-accelerator-integration-en/1762154680011_85eab493_eb5c_4b38_a901_54f8a8ca93fc.png)

## 6. Attachments

Extract the archive below to obtain the attachments mentioned above.

[OK3588-ubuntu22.04-hailo8-ai-accelerator-integration.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45535139/1762155095886-dccde66b-fc87-43f5-ad2d-10503cabbcf7.zip)
