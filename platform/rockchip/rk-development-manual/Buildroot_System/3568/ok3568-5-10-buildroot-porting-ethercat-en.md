# OK3568 5.10 Buildroot Porting EtherCAT

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Adding Options in Buildroot
In `/3568/OK3568-linux-sdk5.10/buildroot/output/OK3568/`, open the graphical configuration interface and add the following options:

```text
BR2_PACKAGE_BUSYBOX=y          # required for the depmod and modinfo commands
BR2_LINUX_KERNEL=y             # EtherCAT dependency
BR2_PACKAGE_IGH_ETHERCAT=y     # EtherCAT package
BR2_LINUX_KERNEL_DEFCONFIG="OK3568-C-linux"   # specified kernel configuration
```

## 2. Issues During Filesystem Compilation
After adding the options above, build the filesystem:

```text
./build.sh buildroot
```

Comment out the indicated code in `buildroot/output/Ok3568/build/linux-custom/drivers/video/rockchip/rga3/rga_policy.c`:

![rga_policy.c modification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-buildroot-porting-ethercat-en/1764314636656_11b3d47e_c909_4281_ba30_f6da6526b383.png)

During compilation, the following directory is generated:

```text
/home/forlinx/3568/OK3568-linux-sdk5.10/buildroot/output/OK3568/build/igh-ethercat-1.5.2
```

> An error may occur during the process. Replace the corresponding files listed below, then perform a full build or build the filesystem separately.

- `/home/forlinx/3568/OK3568-linux-sdk5.10/buildroot/output/OK3568/build/igh-ethercat-1.5.2/master/cdev.c`
- `/home/forlinx/3568/OK3568-linux-sdk5.10/buildroot/output/OK3568/build/igh-ethercat-1.5.2/master/ethernet.c`
- `/home/forlinx/3568/OK3568-linux-sdk5.10/buildroot/output/OK3568/build/igh-ethercat-1.5.2/devices/generic.c`
- `/home/forlinx/3568/OK3568-linux-sdk5.10/buildroot/output/OK3568/build/igh-ethercat-1.5.2/master/master.c`
- `/home/forlinx/3568/OK3568-linux-sdk5.10/buildroot/output/OK3568/build/igh-ethercat-1.5.2/examples/mini/mini.c`

Replacement files:
[cdev.c](https://forlinx-book.yuque.com/attachments/yuque/0/2025/c/58711201/1764314778113-feb55a2c-7808-4c6d-b496-25ade901d83f.c) ·
[ethernet.c](https://forlinx-book.yuque.com/attachments/yuque/0/2025/c/58711201/1764314778373-c0ad009e-21fc-408e-9304-4526779965cb.c) ·
[generic.c](https://forlinx-book.yuque.com/attachments/yuque/0/2025/c/58711201/1764314778212-144a282b-b83d-483b-9c69-4359dde08ac0.c) ·
[master.c](https://forlinx-book.yuque.com/attachments/yuque/0/2025/c/58711201/1764314778152-8091dd3c-f74b-42d2-9a23-86b85caafdce.c) ·
[mini.c](https://forlinx-book.yuque.com/attachments/yuque/0/2025/c/58711201/1764314778134-c78b8591-b593-4517-b17d-d2d083c38b60.c) ·
[rga_policy.c](https://forlinx-book.yuque.com/attachments/yuque/0/2025/c/58711201/1764314778370-9934cc78-71ae-41aa-98ef-d09830ab2c2b.c)

## 3. Verification on the Board
After the changes are complete, run `./build.sh buildroot` to rebuild the filesystem, run `./build.sh updateimg` to package the update image, and flash it to the board.

Check the network interfaces on the board:

```text
ifconfig        # list available network interfaces
ifconfig -a     # list all network interfaces
ifconfig eth1 up     # enable eth1
ifconfig eth1        # display the MAC address of eth1
```

![Network interface information](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-buildroot-porting-ethercat-en/1764314803220_a342909f_6ceb_4543_ba19_6afde929d93b.png)

The HWaddr is `2E:ED:17:AC:7C:66`. Configure it in `/etc/sysconfig/ethercat` on the board:

```text
MASTER0_DEVICE="2E:ED:17:AC:7C:66"
MASTER0_BACKUP="2E:ED:17:AC:7C:66"
MODPROBE_FLAGS="-b"
```

`ec_master.ko` is generated in:

```text
/home/forlinx/3568/OK3568-linux-sdk5.10/buildroot/output/OK3568/build/igh-ethercat-1.5.2/master
```

`ec_generic.ko` is generated in:

```text
/home/forlinx/3568/OK3568-linux-sdk5.10/buildroot/output/OK3568/build/igh-ethercat-1.5.2/devices
```

Create a symbolic link for the kernel modules:

```text
ln -sf 5.10.160-g75c6fe9a893f 5.10.160
```

Copy both `.ko` files to `/lib/modules/5.10.160` on the board, then load them:

```text
insmod ec_master.ko
insmod ec_generic.ko
```

## 4. Remaining Steps

1. Unload all modules and release the network interface:

   ```text
   rmmod ec_generic 2>/dev/null || true
   rmmod ec_master 2>/dev/null || true
   ip link set eth1 down 2>/dev/null || true
   ```

   > This completely removes any partially loaded master and prevents an old master from blocking the network interface.

2. Bring up the interface with the correct MAC address:

   ```text
   ip link set eth1 up
   MAC=$(ip link show eth1 | grep link/ether | awk '{print $2}')
   ```

   > This brings the interface back up and tells the master to use `eth1` by its MAC address.

3. Load the master module:

   ```text
   insmod /lib/modules/5.10.160/ec_master.ko main_devices=$MAC
   ```

   > The master receives the correct MAC address.

Start the EtherCAT service:

```text
/etc/init.d/ethercat start
```

![EtherCAT service started](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-buildroot-porting-ethercat-en/1764314873556_4b367f6c_075e_4afb_9051_717d308ab8eb.png)

Check the master status:

```text
ethercat master
```

![EtherCAT master](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-buildroot-porting-ethercat-en/1764314887223_4d939ec3_151c_4b7c_90f1_c6d68f843ba6.png)

Check the slaves:

```text
root@OK3568-C-buildroot:/# ethercat slaves
root@OK3568-C-buildroot:/#
```
