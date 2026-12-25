# OK3588 5.10.209 Forlinx Desktop 22.04 Adapting the Hailo-8 AI Accelerator Card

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

The RK3588 CPU includes a built-in 6 TOPS NPU. Some customers with higher NPU compute requirements choose to add an AI accelerator card.
The Hailo-8 accelerator card provides 26 TOPS over a PCIe interface and can be connected directly to the OK3588 PCIe 3x4 connector via an adapter board. This section explains the software modifications needed to adapt the accelerator card.

Hailo official website: [Software Downloads | Hailo](https://hailo.ai/developer-zone/software-downloads/)
Hailo driver version: 4.22
Test image on the development board: Ubuntu 22.04 R4

## Precautions
+ The Hailo driver, runtime libraries, and `.whl` files below are all obtained from the official Hailo website, which requires registration to download files.
+ If you want to install a different Hailo version, make sure to check whether the files are for `arm64` or `amd64`.


:::info
**Adaptation consists of three parts: the driver, the application (`hailortcli` tool), and the runtime libraries**

:::

## 1. Installing the Driver
### 1.1 Installing Kernel Headers
Copy `linux-headers-aarch64.tar.gz` from the annex to the development board.
Copy `module.lds` from the annex to the development board.
Copy `System.map` from the annex to the development board.
Create a folder in the root directory of the development environment and extract the headers.

```plain
root@ok3588:/# mkdir pxyheader
root@ok3588:/# date -s "20250829"
root@ok3588:/# tar xvzf linux-headers-aarch64.tar.gz -C pxyheader/
root@ok3588:/# cp module.lds /pxyheader/scripts/
root@ok3588:/# cp System.map /pxyheader/scripts/
```

Modify the symbolic links

```shell
root@ok3588:/lib/modules/5.10.209# ln -sf /pxyheader/ build
root@ok3588:/lib/modules/5.10.209# ln -sf /pxyheader/ source
```

### 1.2 Downloading the Hailo Driver
Download the Hailo driver from GitHub: [GitHub - hailo-ai/hailort-drivers: The Hailo PCIe driver is required for interacting with a Hailo device over the PCIe interface](https://github.com/hailo-ai/hailort-drivers)

Copy the downloaded driver files (annex) to the development board.

```shell
root@ok3588:/# unzip hailort-drivers-hailort-v4.22.0.zip
```

### 1.3 Building the Driver
Enter the `hailort-drivers-hailort-v4.22.0/linux/pcie` directory and build the driver.

```shell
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
```shell
root@ok3588:/hailort-drivers-hailort-v4.22.0/linux/pcie# make install
make[1]: Entering directory '/pxyheader'
  INSTALL /hailort-drivers-hailort-v4.22.0/linux/pcie/hailo_pci.ko
  DEPMOD  5.10.209
Warning: modules_install: missing 'System.map' file. Skipping depmod.
make[1]: Leaving directory '/pxyheader'
```

#### Checking the Driver Version
```shell
root@ok3588:/# modinfo hailo_pci | grep version
version:        4.22.0
srcversion:     13235E3EDBEDA81E05780B5
root@ok3588:/# uname -a
Linux ok3588 5.10.209 #3 SMP Fri Feb 21 11:04:11 CST 2025 aarch64 aarch64 aarch64 GNU/Linux
```


## 2. Installing the `hailortcli` Tool
Once the development board has Internet access, install the following package.

```shell
sudo apt install python3-pip
```

`hailort-4.22.0-cp310-cp310-linux_aarch64.whl` is provided in the annex.

```shell
pip install hailort-4.22.0-cp310-cp310-linux_aarch64.whl -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 3. Installing the Runtime Libraries
`hailort_4.22.0_arm64.deb` is provided in the annex.

```shell
 dpkg -i hailort_4.22.0_arm64.deb
```

In a Hailo environment, the SDK, runtime libraries, and driver versions must be consistent;
check that the versions match.

```shell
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

## 4. Verification
```shell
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

The error here indicates that the driver is not installed; after manually loading the driver

```shell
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

The above information usually means no device was detected — here "device" refers to the accelerator card rather than the PCIe device, so it must be discoverable with `hailortcli scan`.

### 4.1 Downloading the Firmware
```shell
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

```shell
root@ok3588:/hailort-drivers-hailort-v4.22.0# mkdir -p /lib/firmware/hailo
root@ok3588:/hailort-drivers-hailort-v4.22.0# cp hailo8_fw.4.22.0.bin /lib/firmware/hailo/hailo8_fw.bin
root@ok3588:/hailort-drivers-hailort-v4.22.0# sync
```

After rebooting.

```shell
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
# Check the status of the AI accelerator card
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

## Tips
### Checking Hailo Accelerator Card Utilization
Refer to the official Hailo documentation for this.
[https://hailo.ai/developer-zone/documentation/](https://hailo.ai/developer-zone/documentation/)
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-forlinx-desktop-22-04-adapting-the-hailo-8-ai-accelerator-card-en/d23_img001.png)

The meanings of the columns in the output are as follows
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-forlinx-desktop-22-04-adapting-the-hailo-8-ai-accelerator-card-en/d23_img002.png)


## Annex
Extract the archive below to find all the annexes mentioned above.

[OK3588-ubuntu22.04 Adapting the Hailo-8 Accelerator Card.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45535139/1762155095886-dccde66b-fc87-43f5-ad2d-10503cabbcf7.zip)
