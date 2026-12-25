# OK3588 5.10.209 Forlinx Desktop 22.04 Upgrading the XM458 Wi-Fi Driver (Alternate)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/11/2026 | V1.0 | Initial release |

## Overview

This document provides a driver upgrade solution for common issues on Ubuntu 22, such as repeated IRQ storms after reboot and unrecognized Bluetooth devices.
**Note: The following steps are required for Ubuntu 22.04 R4 and earlier user data**
   **For Ubuntu 22.04 R5 the driver has already been updated; you only need to apply the `moal_pcie.c` patch and update the file system configuration**

**Annex contents are as follows**

Firmware files

[MM6X18540.p7_17.92.1.p149.76.7z](https://forlinx-book.yuque.com/attachments/yuque/0/2026/7z/34340616/1795509465375-2d78e48b-6359-4ab4-8b1d-6fd05cf5588c.7z)

Driver files

[mwifiex-lf-6.12.34_2.1.0.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/34340616/1795509476470-9b895af3-4cd4-4932-ae28-69b77a8d76e3.zip)

Patch files

[moal_pcie.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/34340616/1795509586068-16a7005f-3177-4131-a888-53592b2c18c6.patch)


## 1. Replacing the XM458 Driver in the Source Code
1. Extract the driver files into the development environment

```c
$ forlinx@DESKTOP-1TLVRSJ:~$ unzip mwifiex-lf-6.12.34_2.1.0.zip
$ forlinx@DESKTOP-1TLVRSJ:~$ ll mwifiex-lf-6.12.34_2.1.0
total 116
drwxr-xr-x 4 forlinx forlinx  4096 Aug 27 11:48 ./
drwxr-xr-x 3 forlinx forlinx  4096 Dec 11 16:00 ../
-rw-r--r-- 1 forlinx forlinx   922 Aug 27 11:48 .gitignore
-rw-r--r-- 1 forlinx forlinx 18275 Aug 27 11:48 LICENSE
-rw-r--r-- 1 forlinx forlinx 14729 Aug 27 11:48 Makefile
-rw-r--r-- 1 forlinx forlinx 35953 Aug 27 11:48 README
-rw-r--r-- 1 forlinx forlinx 18822 Aug 27 11:48 SBOM.spdx.json
-rw-r--r-- 1 forlinx forlinx   416 Aug 27 11:48 SCR.txt
drwxr-xr-x 2 forlinx forlinx  4096 Aug 27 11:48 mlan/
drwxr-xr-x 2 forlinx forlinx  4096 Aug 27 11:48 mlinux/
```

2. Copy the files under `mwifiex-lf-6.12.34_2.1.0` to replace the files in the `nxp` directory

```c
forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source$ cp ../mwifiex-lf-6.12.34_2.1.0/* kernel/drivers/net/wireless/nxp/
```

3. Locate `moal_pcie.c` in the driver and add the following section

```c
static mlan_status woal_pcie_preinit(struct pci_dev *pdev)
{
        int ret;

        if (pdev->multifunction)
                device_disable_async_suspend(&pdev->dev);

   //add
        if (pdev->multifunction &&
            (pdev->device == PCIE_DEVICE_ID_88W9098P_FN1 ||
             pdev->device == PCIE_DEVICE_ID_88WAW693_FN1)) {
                msleep(200);
        }
   //add end

        ret = pci_enable_device(pdev);

        if (ret)
                goto err_enable_dev;

        pci_set_master(pdev);
```

### 2. Replacing the Firmware in the File System
**1**. Locate `jammy-rootfs.img` in the SDK `ubuntu` directory and create a `rootfs` folder in the same directory

```c
forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source/ubuntu$ mkdir rootfs
forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source/ubuntu$ ls
jammy-rootfs.img  rootfs
```

**2**. Mount `jammy-rootfs.img` to `rootfs`

```c
forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source/ubuntu$ sudo mount jammy-rootfs.img  rootfs/
[sudo] password for forlinx:
forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source/ubuntu$ cd rootfs
forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source/ubuntu$ ls
bin  boot  dev  etc  home  lib  lost+found  media  mnt  opt  proc  root  run  sbin  snap  srv  swapfile  sys  tmp  usr  var
```

**3**. Place `pcieuart9098_combo_v1.bin` extracted from `MM6X18540.p7_17.92.1.p149.76` in the following path

```c
forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source/ubuntu/rootfs$ sudo cp ../../../pcieuart9098_combo_v1.bin  lib/firmware/nxp/
```

**4**. Edit `etc/ifit.d/bluez_init` (note: not the root directory, but the one under the current directory)

```c
forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source/ubuntu/rootfs$ sudo vim ./etc/init.d/bluez_init
......
......
DEV1=`lspci -n | grep "1b4b:2b42"`
if [ "$DEV" != "" -o "$DEV1" != "" ];then
        LOAD=`lsmod | grep moal | head -n 1 | awk '{print $3}'`
        if [ "$LOAD" != "3" ];then
                modprobe moal mod_para=nxp/wifi_mod_para.conf
                sleep 5
        fi
else
        exit 0
fi

#add 1
stop_moal_force() {
    lsmod | grep -q moal || {
        echo "moal not loaded, nothing to do."
        return 0
    }

    echo "Stopping NXP moal wireless driver (force unload)..."

    for iface in mlan0 muap0 mwfd0 mmlan0; do
        ip link set $iface down 2>/dev/null || true
        iw dev $iface del 2>/dev/null || true
    done

    for i in {1..8}; do
        rmmod moal 2>/dev/null && {
            echo "moal unloaded successfully."
            return 0
        }
        echo "moal still busy, retry $i/8 after 1s..."
        sleep 1
    done

    echo "Force unloading moal..."
    rmmod -f moal 2>/dev/null && echo "moal force-unloaded." || echo "Still cannot unload moal even with -f !"

    return 0
}
# add end

case "$1" in
  start)
        export DBUS_SESSION_BUS_ADDRESS=unix:path=/var/run/dbus/system_bus_socket
        [ ! -f /dev/ttyS6 ] || exit 0
        RES=`ifconfig -a | grep mlan`
 ......
 ......
    stop)
        killall hciattach
        stop_moal_force	 										//add 2
        echo "OK"
 ......
 ......

```

**5**. Edit `lib/systemd/system/bluez_init.service`

```plain
forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source/ubuntu/rootfs$ sudo vim ./lib/systemd/system/bluez_init.service
[Unit]
Description=/etc/init.d/bluez_init Compatibility
Documentation=man:systemd-bluez-init
ConditionFileIsExecutable=/etc/init.d/bluez_init
After=bluetooth.service udev.service
Before=shutdown.target reboot.target halt.target kexec.target     //add 1

[Service]
Type=oneshot
RemainAfterExit=no
ExecStart=/etc/init.d/bluez_init start
ExecStop=/etc/init.d/bluez_init stop      //add 2

[Install]
WantedBy=multi-user.target
```


**6**. After editing, unmount `rootfs`

```c
forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source/ubuntu$ sudo umount jammy-rootfs.img
forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source/ubuntu$	ll rootfs
total 8
drwxr-xr-x 2 forlinx forlinx 4096 Dec 11 16:17 ./
drwxr-xr-x 6 forlinx forlinx 4096 Dec 11 16:17 ../

forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source/ubuntu$	rm -r rootfs/
```

### 3. Rebuilding and Packaging the Entire System
```c
forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source $ ./build.sh chip  // select the option to build and package Ubuntu
Log colors: message notice warning error fatal

Log saved at /home/forlinx/OK3588-linux-source/output/sessions/2025-12-11_16-43-43
Switching to chip: ok3588
Pick a defconfig:

1. OK3588_C_buildroot_defconfig
2. OK3588_C_ubuntu22_defconfig
Which would you like? [1]: 2
Switching to defconfig: /home/forlinx/OK3588-linux-source/device/forlinx/.chip/OK3588_C_ubuntu22_defconfig
#
# configuration written to /home/forlinx/OK3588-linux-source/output/.config
#
Using last kernel version(5.10)

forlinx@DESKTOP-1TLVRSJ:~/OK3588-linux-source$ ./build.sh   // full build
Log colors: message notice warning error fatal

Log saved at /home/forlinx/OK3588-linux-source/output/sessions/2025-12-11_16-44-12
Using last kernel version(5.10)

==========================================
          Final configs
==========================================
RK_BOOT_FIT_ITS=/home/forlinx/OK3588-linux-source/device/forlinx/.chip/boot.its
RK_BOOT_IMG=boot.img
RK_CHIP=ok3588
RK_CHIP_FAMILY=ok3588
RK_DEFCONFIG=OK3588_C_ubuntu22_defconfig
RK_EXTRA_PARTITION_NUM=2
RK_EXTRA_PARTITION_STR=oem:oem:/oem:ext4:defaults:normal:auto:@userdata:userdata:/userdata:ext4:defaults:normal:auto:@@@
RK_KERNEL=y
RK_KERNEL_ARCH=arm64
RK_KERNEL_CFG=OK3588-C-linux_defconfig

```
