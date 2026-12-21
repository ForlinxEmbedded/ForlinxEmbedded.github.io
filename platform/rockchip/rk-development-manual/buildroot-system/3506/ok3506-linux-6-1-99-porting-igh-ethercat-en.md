# OK3506 Linux 6.1.99 Porting IgH EtherCAT

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/03/2026 | V1.0 | Initial release |

## Implementation

### 1. Configure the PREEMPT_RT Real-Time Kernel

#### 1.1 Apply the Real-Time Patches to the Kernel

```text
0001-patch-6.1.99-rt36-on-rockckip-base-d167060a8ba7.patch 
0002-sched-isolation-remove-HK_FLAG_TICK-for-nohz_full-fo.patch 
0003-mm-Kconfig-remove-selection-of-MIGRATION-for-CMA-to-.patch
0004-ARM-configs-add-rockchip_rt.config-for-PREEMPT_RT.patch
0005-arm64-configs-optimize-latency-for-PREEMPT_RT.patch
```

[kernel-6.1.99.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/58711201/1791873551863-90351fba-a3fd-4d82-8dd2-4325e15451f4.zip)

#### 1.2 Configure the Kernel

Modify `kernel/arch/arm/configs/OK3506-S_linux_defconfig` and append:

```text
CONFIG_CPU_FREQ_DEFAULT_GOV_PERFORMANCE=y
CONFIG_HZ_PERIODIC=y
CONFIG_HZ_1000=y
CONFIG_PREEMPT_RT=y
CONFIG_VDSO=y
```

Build the stmmac driver as modules:

```text
CONFIG_STMMAC_ETH=m
CONFIG_PHYLINK=m
```

Run `./build.sh kconfig` to configure the kernel.

![PREEMPT_RT kernel configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-porting-igh-ethercat-en/1779779783436_6fe0c2e1_6d81_4c85_81f3_15f83aa35aff.png)

![Kernel configuration details](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-porting-igh-ethercat-en/1779779812538_7e813815_1c34_4cc8_870f_59795ec1c07a.png)

#### 1.3 Isolate a CPU

Isolate CPU core 2 so it does not participate in system task scheduling and serves as a real-time core.

![CPU isolation configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-porting-igh-ethercat-en/1779780018757_7aa6354c_5306_4ce4_ad7d_2293a95a1c34.png)

Modify `kernel/arch/arm/boot/dts/OK3506-S-MINI_linux_emmc.dts` to isolate the CPU:

```text
/ {
  chosen {
    bootargs = "earlycon=uart8250,mmio32,0xff0a0000 console=ttyFIQ0
root=PARTUUID=614e0000-0000 rw rootwait snd_aloop.index=7
snd_aloop.use_raw_jiffies=1 isolcpus=2 nohz_full=2";
  };
};
```

Compile the kernel:

```text
./build.sh kernel
```

Compile the driver modules:

```text
./build.sh kernel-modules
```

Required drivers:

```text
SDK/output/kernel-modules/lib/modules/6.1.99-rt36-
rt16+/kernel/drivers/net/ethernet/stmicro/stmmac/dwmac-rockchip.ko
SDK/output/kernel-modules/lib/modules/6.1.99-rt36-
rt16+/kernel/drivers/net/ethernet/stmicro/stmmac/stmmac-platform.ko
SDK/output/kernel-modules/lib/modules/6.1.99-rt36-
rt16+/kernel/drivers/net/ethernet/stmicro/stmmac/stmmac.ko
SDK/output/kernel-modules/lib/modules/6.1.99-rt36-
rt16+/kernel/drivers/net/pcs/pcs_xpcs.ko
SDK/output/kernel-modules/lib/modules/6.1.99-rt36-
rt16+/kernel/drivers/net/phy/phylink.ko
```

### 2. Cross-Compile the EtherCAT Master

#### 2.1 Install Dependencies

```text
apt-get install autoconf autogen libtool -y
```

#### 2.2 Download the EtherCAT Source

```text
git clone https://gitlab.com/etherlab.org/ethercat.git
```

#### 2.3 Compile the Source

```text
# Enter the source directory and set the toolchain path
export PATH=/home/forlinx/3506/OK3506-linux-source/prebuilts/gcc/linux-x86/arm/gcc-arm-10.3-2021.07-x86_64-arm-none-linux-gnueabihf/bin:$PATH
```

#### 2.4 Configure

Specify the kernel directory, selecting `kernel-6.1` under the SDK. It is recommended to set `--prefix` to a path under the user's home directory.

```text
./bootstrap
./configure --prefix=/home/forlinx/ethercat/ \
--with-linux-dir=/home/forlinx/3506/OK3506-linux-source/kernel/ \
--enable-8139too=no \
--enable-e100=no \
--enable-e1000=no \
--enable-e1000e=no \
--enable-r8169=no \
--enable-generic=yes \
--enable-ccat=no \
--enable-igb=no \
--enable-igc=no \
--enable-stmmac-pci=no \
--host=arm-none-linux-gnueabihf

# --enable-dwmac-rk: disable building the stmmac-rk NIC driver
# --disable-8139too: disable building the 8139too NIC driver, otherwise some masters report errors
# --disable-generic: enable the generic driver (not needed when a native driver exists)
```

```text
# Build and install
make ARCH=arm CROSS_COMPILE=/home/forlinx/3506/OK3506-linux-source/prebuilts/gcc/linux-x86/arm/gcc-arm-10.3-2021.07-x86_64-arm-none-linux-gnueabihf/bin/arm-none-linux-gnueabihf- -j4
# This path should match the --prefix path
make install systemdsystemunitdir=/home/forlinx/ethercat/
```

```text
# Build the EtherCAT module drivers
forlinx@ubuntu:~/project/ethercat/ethercat$ make ARCH=arm CROSS_COMPILE=/home/forlinx/3506/OK3506-linux-source/prebuilts/gcc/linux-x86/arm/gcc-arm-10.3-2021.07-x86_64-arm-none-linux-gnueabihf/bin/arm-none-linux-gnueabihf- modules
# Generates the following .ko files
forlinx@ubuntu:~/project/ethercat/ethercat$ find -name *.ko
./examples/mini/ec_mini.ko
./devices/ec_generic.ko
./master/ec_master.ko
```

Copy the `.ko` files from the IgH source path to `/home/forlinx/ethercat/modules/IgH`:

```text
mkdir -p /home/forlinx/ethercat/modules/IgH
cp master/ec_master.ko devices/ec_generic.ko examples/mini/ec_mini.ko /home/forlinx/ethercat/modules/IgH/
```

**Issue:** running `./bootstrap` may report messages such as `configure.ac:52: warning: The macro AC_PROG_LIBTOOL' is obsolete`. Running `autoupdate` resolves it.

Solution:

```text
# Run first
autoupdate
# Then run
./bootstrap
```

![bootstrap after autoupdate](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-porting-igh-ethercat-en/1779781445652_7ed8f667_7912_472e_900a_5514d5efe29f.png)

#### 2.5 Package the Files

```text
# Package ethercat_output
forlinx@ubuntu:~$ tar -czvf ethercat.tar.gz ethercat/
ethercat/
ethercat/sbin/
ethercat/sbin/ethercatctl
ethercat/lib/
ethercat/lib/libethercat.so
ethercat/lib/libethercat.la
ethercat/lib/pkgconfig/
ethercat/lib/pkgconfig/libethercat.pc
ethercat/lib/libethercat.so.1.2.0
ethercat/lib/cmake/
ethercat/lib/cmake/ethercat/
ethercat/lib/cmake/ethercat/ethercat-config.cmake
ethercat/lib/libethercat.a
ethercat/lib/libethercat.so.1
ethercat/ethercat.service
ethercat/bin/
ethercat/bin/ethercat
ethercat/modules/
ethercat/modules/IgH/
ethercat/modules/IgH/ec_generic.ko
ethercat/modules/IgH/ec_mini.ko
ethercat/modules/IgH/ec_master.ko
ethercat/include/
ethercat/include/ectty.h
ethercat/include/ecrt.h
ethercat/share/
ethercat/share/bash-completion/
ethercat/share/bash-completion/completions/
ethercat/share/bash-completion/completions/ethercat
ethercat/etc/
ethercat/etc/ethercat.conf
ethercat/etc/sysconfig/
ethercat/etc/sysconfig/ethercat
ethercat/etc/init.d/
ethercat/etc/init.d/ethercat 
forlinx@ubuntu:~$ ls ethercat
ethercat/        ethercat.tar.gz  
```

[ethercat.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2026/gz/58711201/1791873552018-b1135343-4a8a-4f59-a5a6-4f9bf8f41f11.gz)

### 3. Porting IgH EtherCAT

Copy the package to the development board and extract it:

```text
root@ok3506-buildroot:/# tar -xzvf ethercat.tar.gz
ethercat/
ethercat/sbin/
ethercat/sbin/ethercatctl
ethercat/lib/
ethercat/lib/libethercat.so
ethercat/lib/libethercat.la
ethercat/lib/pkgconfig/
ethercat/lib/pkgconfig/libethercat.pc
ethercat/lib/libethercat.so.1.2.0
ethercat/lib/cmake/
ethercat/lib/cmake/ethercat/
ethercat/lib/cmake/ethercat/ethercat-config.cmake
ethercat/lib/libethercat.a
ethercat/lib/libethercat.so.1
ethercat/ethercat.service
ethercat/bin/
ethercat/bin/ethercat
ethercat/modules/
ethercat/modules/IgH/
ethercat/modules/IgH/ec_generic.ko
ethercat/modules/IgH/ec_mini.ko
ethercat/modules/IgH/ec_master.ko
ethercat/include/
ethercat/include/ectty.h
ethercat/include/ecrt.h
ethercat/share/
ethercat/share/bash-completion/
ethercat/share/bash-completion/completions/
ethercat/share/bash-completion/completions/ethercat
ethercat/etc/
ethercat/etc/ethercat.conf
ethercat/etc/sysconfig/
ethercat/etc/sysconfig/ethercat
ethercat/etc/init.d/
ethercat/etc/init.d/ethercat
```

```text
# Enter the directory
root@ok3506-buildroot:/# cd ethercat
root@ok3506-buildroot:/ethercat# ls
bin  etc  ethercat.service  include  lib  modules  sbin  share
```

Copy the files to their corresponding directories:

```text
root@ok3506-buildroot:/ethercat# mkdir -p /usr/include/
root@ok3506-buildroot:/ethercat# cp include/* /usr/include/ -rf
root@ok3506-buildroot:/ethercat# cp share/* /usr/share/ -rf
root@ok3506-buildroot:/ethercat# cp etc/* /etc/ -rf
root@ok3506-buildroot:/ethercat# cp bin/ethercat /usr/bin/ -rf
root@ok3506-buildroot:/ethercat# cp sbin/ethercatctl /sbin/ -rf
root@ok3506-buildroot:/ethercat# cp lib/* /usr/lib/ -rf
# 1. Create the driver directory for the current kernel
mkdir -p /lib/modules/$(uname -r)/kernel/drivers/net/ethernet/IgH
# 2. Copy the driver files over
cp /ethercat/modules/IgH/*.ko /lib/modules/$(uname -r)/kernel/drivers/net/ethernet/IgH/
```

Use `sed` to fix the script paths directly:

```text
# Fix the configuration file path
sed -i 's|ETHERCAT_CONFIG=.*|ETHERCAT_CONFIG=/etc/ethercat.conf|g' /sbin/ethercatctl
# Fix the online tool path
sed -i 's|ETHERCAT=.*|ETHERCAT=/usr/bin/ethercat|g' /sbin/ethercatctl
```

```text
# Create an empty folder
mkdir -p /lib/modules/$(uname -r)/kernel/drivers/net/ethernet/IgH
# Copy the core drivers step by step
cp modules/IgH/*.ko /lib/modules/$(uname -r)/kernel/drivers/net/ethernet/IgH/

# Manually inject the module dependency map
echo "kernel/drivers/net/ethernet/IgH/ec_master.ko:" >> /lib/modules/6.1.99-rt36+/modules.dep
echo "kernel/drivers/net/ethernet/IgH/ec_generic.ko: kernel/drivers/net/ethernet/IgH/ec_master.ko" >> /lib/modules/6.1.99-rt36+/modules.dep
echo "kernel/drivers/net/ethernet/IgH/ec_mini.ko: kernel/drivers/net/ethernet/IgH/ec_master.ko" >> /lib/modules/6.1.99-rt36+/modules.dep

# Fix hard-coded Ubuntu paths inside the script
sed -i 's|ETHERCAT_CONFIG=.*|ETHERCAT_CONFIG=/etc/ethercat.conf|g' /sbin/ethercatctl
sed -i 's|ETHERCAT=.*|ETHERCAT=/usr/bin/ethercat|g' /sbin/ethercatctl

# Stub out the modinfo tool
printf '#!/bin/sh\nexit 0\n' > /sbin/modinfo
chmod +x /sbin/modinfo
```

![Files deployed on the board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-porting-igh-ethercat-en/1779782072562_cfd0fce6_d538_452e_abb7_daf5eb83f25e.png)

## Verification on the Development Board

```text
ifconfig        # Check whether a usable network device exists
ifconfig -a     # Check whether any network device exists
ifconfig eth0 up # Select a network device and make it usable
ifconfig eth0   # Check the MAC address of the network device
```

![Network devices on the board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-porting-igh-ethercat-en/1779432869287_1d609495_d64c_4084_af57_fc12923872ea.png)

```text
root@ok3506-buildroot:/# ifconfig eth1 up
[   46.465484] rk_gmac-dwmac ff4d0000.ethernet eth1: Register MEM_TYPE_PAGE_POOL RxQ-0
[   46.468010] rk_gmac-dwmac ff4d0000.ethernet eth1: PHY [stmmac-1:01] driver [Generic PHY] (irq=POLL)
[   46.468386] dwmac4: Master AXI performs any burst length
[   46.468416] rk_gmac-dwmac ff4d0000.ethernet eth1: No Safety Features support found
root@ok3506-buildroot:/# [   46.468443] rk_gmac-dwmac ff4d0000.ethernet eth1: IEEE 1588-2008 Advanced Timestamp supported
[   46.469105] rk_gmac-dwmac ff4d0000.ethernet eth1: registered PTP clock
[   46.475020] rk_gmac-dwmac ff4d0000.ethernet eth1: configuring for phy/rmii link mode
```

Modify the ECAT network card configuration file, located at `/etc/ethercat.conf`:

```text
# Specify the network card or MAC address
MASTER0_DEVICE="eth1"
# Specify the network card driver
DEVICE_MODULES="generic"
```

Run `ethercatctl start`.

![ethercatctl start output](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-porting-igh-ethercat-en/1779782209976_e1517d07_e61f_4134_9894_9e6aa9d79b19.png)

The generated devices can be seen under `/dev/`.

![EtherCAT devices under /dev](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-porting-igh-ethercat-en/1779782267004_0df658dd_612f_4d74_b554_2374ef4ea28a.png)

Run `ethercat master`:

```text
root@ok3506-buildroot:/# ethercat master
Master0
  Phase: Idle
  Active: no
  Slaves: 2
  Ethernet devices:
    Main: e6:f5:fc:ad:57:b4 (attached)
      Link: UP
      Tx frames:   4991
      Tx bytes:    299604
      Rx frames:   4990
      Rx bytes:    299544
      Tx errors:   0
      Tx frame rate [1/s]:    421    291     75
      Tx rate [KByte/s]:     24.7   17.1    4.4
      Rx frame rate [1/s]:    421    291     75
      Rx rate [KByte/s]:     24.7   17.1    4.4
    Common:
      Tx frames:   4991
      Tx bytes:    299604
      Rx frames:   4990
      Rx bytes:    299544
      Lost frames: 0
      Tx frame rate [1/s]:    421    291     75
      Tx rate [KByte/s]:     24.7   17.1    4.4
      Rx frame rate [1/s]:    421    291     75
      Rx rate [KByte/s]:     24.7   17.1    4.4
      Loss rate [1/s]:          0      0      0
      Frame loss [%]:         0.0    0.0    0.0
  Distributed clocks:
    Reference clock:   Slave 0
    DC reference time: 0
    Application time:  0
                       2000-01-01 00:00:00.000000000
```

Run `ethercat slaves` to list the detected slaves:

```text
root@ok3506-buildroot:/# ethercat slaves
0  0:0  PREOP  +  EK1100 EtherCAT-Koppler (2A E-Bus)
1  0:1  PREOP  +  EL2008 8K. Dig. Ausgang 24V, 0.5A
```
