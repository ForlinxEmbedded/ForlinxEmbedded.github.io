# OK3568 Linux 5.10 GPIO Interface Adaptation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/01/2026 | V1.0 | Initial release |

## Overview

This article introduces how to use the GPIO on the OK3568 series development board. Users can refer to the document for operation. Intended Use This article is mainly applicable to the Linux 5.10 operating system on the Forlinx OK3568 series platform. Other platforms can also refer to it, but there may be differences between different versions of different platforms, and customers need to modify them on their own to suit their own use.

# 1. GPIO Overview
GPIO, or General-Purpose Input/Output, is a general-purpose pin that can be controlled by software. All GPIOs can be set as outputs or inputs via software after power-up. The following describes the use of GPIOs on the OK3568.

The OK3568 series has a total of 5 GPIO groups, namely: GPIO0, GPIO1, GPIO2, GPIO3, and GPIO4. Each of the GPIO0-GPIO4 groups has 32 pins, and each group is divided into four parts: GPIO*_A0-GPIO*_A7, GPIO*_B0-GPIO*_B7, GPIO*_C0-GPIO*_C7, and GPIO*_D0-GPIO*_D7. The GPIO multiplexing method is described below.

This article presents two methods for using GPIO:

+ Operate GPIO using sysfs
+ Use gpiod to operate gpio

# 2. GPIO Multiplexing
## 2.1 Existing GPIO
You can learn how to view the contents of the table by referring to [Detailed Guide to the Pin Multiplexing Reference Table](https://forlinx-book.yuque.com/rh74yu/rock/el58gkruiqaobnk6). (Click on the blue text to jump)

This section uses the OK3568-C development board as an example. Refer to /Hardware Information/1-Manual/1-FET3568-C Pin Multiplexing Reference Table 20250331.xlsx. The pins circled in red in the figure are used as GPIO functions by default on the development board and are routed to pin P7 by default. This set of pins can be controlled directly without modifying the source code.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/gpio/ok3568-linux-5-10-gpio-interface-adaptation-en/1770004229020_99942c6f_44b2_4ac6_83de_8d7d780ebbed.png)

## 2.2 Add a New GPIO
### 2.2.1 View the Pin Multiplexing Table
You can learn how to view the contents of the table by referring to [Detailed Guide to the Pin Multiplexing Reference Table](https://forlinx-book.yuque.com/rh74yu/rock/el58gkruiqaobnk6). (Click on the blue text to jump)

This section uses the OK3568-C development board as an example. First, you need to check /Hardware Information/1-Manual/1-FET3568-C Pin Multiplexing Reference Table 20250331.xlsx and select the GPIO pins you want to use. Here, GPIO3_B7 and GPIO3_C0 are used as examples.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/gpio/ok3568-linux-5-10-gpio-interface-adaptation-en/1769829264303_bd42415d_7d54_4c19_972b_54bd87552e05.png)

From the pin multiplexing table, it can be seen that the device tree pin names corresponding to GPIO3_B7 and GPIO3_C0 are 3RK_PB7 and 3RK_PC0, and the functions of the corresponding pins on the development board are the transmit and receive pins of uart3. Now, to use these two pins as GPIOs, the device tree file needs to be modified.

### 2.2.2 Modifying the Device Tree
Device tree file path corresponding to OK3568-C:

**OK3568_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi        **

Open the device tree and modify the following:

(1) Disable the UART3 function

```plain
&uart3 {
        status = "disabled";
        pinctrl-names = "default";
        pinctrl-0 = <&uart3m1_xfer>;
};
```

As long as the other function multiplexing of the pin in the device tree is disabled, the pin defaults to the GPIO function, and at this point, the GPIO can already be controlled at the user level.

(2) Set the default high and low levels (can be modified according to your own needs)

Add gpio under the device tree & pinctrl node:

```plain
gpio{
         gpio_user: gpio-user {
                 rockchip,pins =
                         <3 RK_PB7 RK_FUNC_GPIO &pcfg_pull_up>,
                         <3 RK_PC0 RK_FUNC_GPIO &pcfg_pull_none>;
        };
};

```

Among them, &pcfg_pull_up is set to the default pull-up state, and &pcfg_pull_none is not set to pull-up.

Reference gpio_user under the &uart4 node:

```plain
&uart4 {
        status = "okay";
        pinctrl-names = "default";
        pinctrl-0 = <&uart4m1_xfer &gpio_user>;
};
```

In addition to the uart4 node, references can also be added under any of the other nodes, and the gpio can maintain its default level state during the kernel stage.

After modifying the device tree, save it, execute ./build.sh kernel to compile the kernel, generate a new boot.img image, and flash it to the board. For this part of the operation, please refer to [04_Related Code Compilation](https://forlinx-book.yuque.com/rh74yu/ok3568/lhbiespfy0rg1fq0) and [06_Flashing the System](about:blank) (click on the blue text to go to the link).

# 3. Use sysfs to operate GPIO
## 3.1 Add Kernel Configuration
Note: The latest OK3568 documentation already includes this option by default, so there is no need to add it again.

1. Check if the system has /sys/class/gpio

```plain
root@OK3568-buildroot:~# ls /sys/class/
GobiQMI        dma_heap        leds            pwm            tpmrm
android_usb    drm             mdio_bus        regulator      tty
ata_device     drm_dp_aux_dev  mem             rfkill         typec
ata_link       dvb             misc            rtc            typec_mux
ata_port       extcon          mmc_host        scsi_device    ubi
backlight      gpio            mpp_class       scsi_disk      udc
bdi            graphics        mtd             scsi_host      usb_role
block          hdmirx          net             sound          usbmon
bluetooth      hidraw          nvme            spi_host       vc
bsg            hwmon           nvme-subsystem  spi_master     video4linux
devcoredump    i2c-adapter     pci_bus         spi_transport  vtconsole
devfreq        i2c-dev         phy             spidev         wakeup
devfreq-event  ieee80211       power_supply    tee            watchdog
devlink        input           pps             thermal        zram-control
dma            iommu           ptp             tpm

```

If no operation is required, proceed directly to Section 3.2 to operate the GPIO; otherwise, the kernel configuration needs to be added.

2. Go to the kernel source code path and run make menuconfig to see if the following options are checked:

```plain
forlinx@ubuntu:~$ cd /home/forlinx/3568/OK3568_Linux_fs/kernel
forlinx@ubuntu: ~/3568/OK3568_Linux_fs/kernel$ make menuconfig ARCH=arm64
```

> Device Drivers > GPIO Support

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/gpio/ok3568-linux-5-10-gpio-interface-adaptation-en/1769838742713_636b0326_ee2d_4b5e_9de1_58dfa204cd82.png)

After selecting, save the configuration, execute the following command to compile the kernel, and update the compiled boot.img to the board.

```plain
forlinx@ubuntu: ~/3568/OK3568_Linux_fs/kernel$ cp .config arch/arm64/configs/OK3568-C-linux_defconfig
forlinx@ubuntu: ~/3568/OK3568_Linux_fs/kernel$ cd ..
forlinx@ubuntu: ~/3568/OK3568_Linux_fs$ ./build.sh kernel
```

## 3.2 Calculating the GPIO Number
The naming convention for GPIOs is GPIOn_xy, where x can be represented by four characters: A, B, C, or D. In the process of calculating GPIO numbers, A corresponds to 1, B to 2, C to 3, and D to 4.

The calculation formula is:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/gpio/ok3568-linux-5-10-gpio-interface-adaptation-en/1722072304675_3e6d0e60_a0dd_4094_8e5c_c7f8928119c3.png)

Here, GPIO3_B0 is taken as an example to calculate its GPIO number.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/gpio/ok3568-linux-5-10-gpio-interface-adaptation-en/1722072476109_6f750090_5d97_4aa8_83ee_345b26b123cc.png)

## 3.3 Shell Command Test
1. Hardware Principles

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/gpio/ok3568-linux-5-10-gpio-interface-adaptation-en/1769839884286_14f7eae3_12d7_4bcc_a3d1_916b3ebe065c.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/gpio/ok3568-linux-5-10-gpio-interface-adaptation-en/1769839827388_f1968d54_5247_4cc9_a2fc_c054235ccfd2.png)

2. Command Test

Output Test:

```plain
root@OK3568-buildroot:~# echo 104 > /sys/class/gpio/export
root@OK3568-buildroot:~# echo out > /sys/class/gpio/gpio104/direction
root@OK3568-buildroot:~# echo 1 > /sys/class/gpio/gpio104/value //LED off
root@OK3568-buildroot:~# cat /sys/class/gpio/gpio104/value      //View the GPIO status value
1
root@OK3568-buildroot:~# echo 0 > /sys/class/gpio/gpio104/value //LED light on
root@OK3568-buildroot:~# cat /sys/class/gpio/gpio104/value      //View the GPIO status value
0
root@OK3568-buildroot:~# echo 104 > /sys/class/gpio/unexport
```

Input Test:

```plain
root@OK3568-buildroot:~# echo 104 > /sys/class/gpio/export
root@OK3568-buildroot:~# echo in > /sys/class/gpio/gpio104/direction
root@OK3568-buildroot:~# cat /sys/class/gpio/gpio104/value      
0
root@OK3568-buildroot:~# echo 104 > /sys/class/gpio/unexport
```

+ /sys/class/gpio/export: Used to inform the system of the GPIO pin number that needs to be exported for control.
+ /sys/class/gpio/unexport: Used to notify the system to cancel the export
+ /sys/class/gpio/gpioX/direction: Defines the input and output direction. The parameters accepted by direction are: in, out, high, low. "in/out" represents input and output, while "high/low" sets the direction to output and sets the value of the IO to the corresponding value.
+ /sys/class/gpio/gpioX/value: This is the value of the port, either 1 or 0, and also represents the GPIO state, with 1 indicating a high level and 0 indicating a low level.

3. Script Testing

The above command can also be written as a shell script, as follows:

```plain
#! /bin/sh
if [ $# != 2 ]; then
        echo "$0 <GPIO_NAME> <1/0>"
        echo "User:$0 GPIO3_B0 1"
        exit 0
fi

VAL=$1

## GPIO[N]_[A-D][0-9]
N=${VAL:4:1}
M=${VAL:6:1}
I=${VAL:7:1}

j=0
for i in A B C D
do
        if [ "$M" == "$i" ]; then
        break;
        fi
        j=`expr $j + 1`
done

GPIOID=$((${N} * 32 + ${j} * 8 + ${I}))
if [ ! -d /sys/class/gpio/gpio$GPIOID ]; then
        echo $GPIOID > /sys/class/gpio/export
        echo out > /sys/class/gpio/gpio${GPIOID}/direction
fi

echo "===$1===$2"
echo $2 > /sys/class/gpio/gpio${GPIOID}/value
```

[fltest_userled.sh](https://forlinx-book.yuque.com/attachments/yuque/0/2026/sh/22794272/1769841166177-3362353e-357e-4fbd-9d04-1eff78490a2c.sh)

Development Board Testing:

```plain
root@OK3568-buildroot:~# ./fltest_userled.sh GPIO3_B0 1 
===GPIO3_B0===1
root@OK3568-buildroot:~# ./fltest_userled.sh GPIO3_B0 0
===GPIO3_B0===0
```

## 3.4 C Language Test
Taking GPIO3_B0 and GPIO3_A5 as examples, control of the GPIO is implemented. Below are the program source code and executable application, which can be downloaded independently.

[gpio.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/22794272/1769843993574-e27673b4-5b0d-4ae8-9691-37fae1226c57.zip)

1. Development board output test:

Copy gpio-out from the compressed package to the system and execute the following command:

```plain
root@OK3568-buildroot:~# chmod 777 gpio-out
root@OK3568-buildroot:~# ./gpio-out
open sys/gpio/class/gpio/export
echo out direction
echo 1 > gpio104
echo 0 > gpio104
echo 1 > gpio104
echo 0 > gpio104
echo 1 > gpio104
echo 0 > gpio104
echo 1 > gpio104
echo 0 > gpio104
^C
```

The D9 light on the base plate starts flashing.

2. Development board input test:

```plain
root@OK3568-buildroot:~# chmod 777 gpio-out
root@OK3568-buildroot:~# ./gpio-in
open sys/gpio/class/gpio/export
echo out direction
0
0
0
0
0
0
1
1
1
0
0
0
^C
```

With the default level of GPIO3_A5 set to 0, when the level of GPIO3_A5 is changed, the read value changes accordingly.

# 4. Use gpiod to operate GPIO
## 4.1 Enable GPIOD Function
Enter the buildroot path and execute make menuconfig ARCH=arm64 to enable GPIOD.

> Toolchain

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/gpio/ok3568-linux-5-10-gpio-interface-adaptation-en/1769845362301_9f8c2ebb_f30b_411a_a3ee_02f6ea406659.png)

> Target packages > Libraries > Hardware handling

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/gpio/ok3568-linux-5-10-gpio-interface-adaptation-en/1769845496089_7a5d2432_1ced_4a46_9858_04a43f1ae162.png)

Save the configuration and execute the following command to recompile the image:

```plain
forlinx@ubuntu: ~/3568/OK3568_Linux_fs/buildroot$ cp output/OK3568/.config  configs/OK3568_defconfig 
forlinx@ubuntu: ~/3568/OK3568_Linux_fs/buildroot$ sync
forlinx@ubuntu: ~/3568/OK3568_Linux_fs/buildroot$ cd ..
forlinx@ubuntu: ~/3568/OK3568_Linux_fs$ ./build.sh buildroot
```

## 4.2 Using the GPIOD Tool
### gpiodetect
<font style="color:rgb(28, 30, 33);">List all GPIO controllers in the system:</font>

```plain
root@OK3568-buildroot:~# gpiodetect
gpiochip0 [gpio0] (32 lines)
gpiochip1 [gpio1] (32 lines)
gpiochip2 [gpio2] (32 lines)
gpiochip3 [gpio3] (32 lines)
gpiochip4 [gpio4] (32 lines)
gpiochip5 [rk817-gpio] (1 lines)
```

### gpioinfo
<font style="color:rgb(28, 30, 33);"> Display GPIO Device Information: </font>

```plain
root@OK3568-buildroot:~# gpioinfo
gpiochip0 - 32 lines:
        line   0:      unnamed       unused   input  active-high
        line   1:      unnamed       unused   input  active-high
        line   2:      unnamed       unused   input  active-high
        line   3:      unnamed       unused   input  active-high
        line   4:      unnamed       unused   input  active-high
        line   5:      unnamed "vcc3v3_pcie" output active-high [used]
        line   6:      unnamed       unused   input  active-high
        line   7:      unnamed       unused   input  active-high
        line   8:      unnamed     "enable"  output  active-high [used]
        line   9:      unnamed       unused   input  active-high
        line  10:      unnamed       unused   input  active-high
        line  11:      unnamed       unused   input  active-high
        line  12:      unnamed       unused   input  active-high
        line  13:      unnamed       unused   input  active-high
        line  14:      unnamed       unused  output  active-high
        line  15:      unnamed       "work"  output  active-high [used]
        line  16:      unnamed       unused   input  active-high
        line  17:      unnamed       unused   input  active-high
        line  18:      unnamed       unused   input  active-high
        line  19:      unnamed       unused   input  active-high
        line  20:      unnamed       unused   input  active-high
        line  21:      unnamed       unused   input  active-high
        line  22:      unnamed       unused  output  active-high
        line  23:      unnamed     "enable"   input  active-high [used]
        line  24:      unnamed       unused   input  active-high
        line  25:      unnamed       unused   input  active-high
        line  26:      unnamed       unused   input  active-high
        line  27:      unnamed       unused   input  active-high
        line  28:      unnamed       unused   input  active-high
        line  29:      unnamed       unused   input  active-high
        line  30:      unnamed       unused  output  active-high
        line  31:      unnamed       unused   input  active-high
gpiochip1 - 32 lines:
        line   0:      unnamed       unused   input  active-high
        line   1:      unnamed       unused   input  active-high
... ...
Print selected information
```

### gpioset
<font style="color:rgb(28, 30, 33);"> Taking GPIO3_B0 as an example, which corresponds to gpiochip3 8, execute the following command to set the value of the GPIO: </font>

```plain
root@OK3568-buildroot:~# gpioset gpiochip3 8=1 //Set the pin to high level, at which point the D9 LED on the development board can be seen to be off.
root@OK3568-buildroot:~# gpioset gpiochip3 8=0 //Set the pin to low level, at this time the D9 LED on the development board can be seen to be lit.
```

Note: Unlike traditional sysfs, gpioset exits immediately after setting the level by default. At this point, the GPIO state is defined by the hardware and will behave differently on different products.

If you need to keep the level at a certain level for an extended period, please specify the operating mode as "signal" as shown in the example below.

```plain
root@OK3568-buildroot:~# gpioset -m signal gpiochip3 8=1
//（Press Ctrl+C to stop）
```

### gpioget
<font style="color:rgb(28, 30, 33);"> Taking GPIO3_B0 as an example, which corresponds to gpiochip3 8, execute the following command to read the GPIO input: </font>

```plain
root@OK3568-buildroot:~# gpioget gpiochip3 8
0
```

### gpiomon
Taking GPIO3_A5 as an example, monitor the GPIO status:

```plain
root@OK3568-buildroot:~# gpiomon gpiochip3 5
event: FALLING EDGE offset: 5 timestamp: [     527.636653011]
event:  RISING EDGE offset: 5 timestamp: [     530.755741450]
event: FALLING EDGE offset: 5 timestamp: [     530.759090367]
event: FALLING EDGE offset: 5 timestamp: [     530.759518533]
event: FALLING EDGE offset: 5 timestamp: [     530.759567825]
event:  RISING EDGE offset: 5 timestamp: [     530.759706367]
event:  RISING EDGE offset: 5 timestamp: [     530.763947867]
//（Press Ctrl+C to stop）
```

When the GPIO3_A5 level changes, the terminal will generate the corresponding printout.
