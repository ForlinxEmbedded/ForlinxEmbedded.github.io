# OK3506 Linux 6.1.99 Configuring the PPS Pin and Verifying Time Synchronization

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/12/2026 | V1.0 | Initial release |

## Overview

Some customers using the OK3506 have strict requirements for clock synchronization accuracy and need to enable the PPS function. This article provides the corresponding procedures based on that requirement.

## 1. Introduction

### 1.1 Objective

Use `GPIO1_B1` as CLK and `GPIO1_B3` as `pps_gpio` to implement PPS-pin time synchronization.

### 1.2 Hardware Environment

Two OK3506-S development boards are used for the test. The wiring is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/3506/ok3506-linux-6-1-99-configuring-pps-pin-and-verifying-time-synchronization-en/1798442963979_52e50afc_455b_4532_83f5_a7aacbbd3974.png)

The Ethernet ports of both boards must also be connected and configured with IP addresses in the same subnet. Later verification shows that time synchronization also works with only the Ethernet cable connected.

## 2. Modification Method

### 2.1 Buildroot Modification

```diff
diff --git a/buildroot/configs/rockchip_ok3506_emmc_defconfig b/buildroot/configs/rockchip_ok3506_emmc_defconfig
index 921fa77f5..6a394b8de 100644
--- a/buildroot/configs/rockchip_ok3506_emmc_defconfig
+++ b/buildroot/configs/rockchip_ok3506_emmc_defconfig
@@ -106,6 +106,7 @@ BR2_PACKAGE_LIBCONFUSE=y
 BR2_PACKAGE_LIBEVDEV=y
 BR2_PACKAGE_LIBMAD=y
 BR2_PACKAGE_LIBPNG_STATIC=y
+BR2_PACKAGE_LINUXPTP=y
 BR2_PACKAGE_LMBENCH=y
 BR2_PACKAGE_LVGL=y
 BR2_PACKAGE_LVGL_VERSION_9=y
```

### 2.2 Kernel Modification

```diff
diff --git a/arch/arm/boot/dts/OK3506-S-common.dtsi b/arch/arm/boot/dts/OK3506-S-common.dtsi
index a1b47cbf8..e7bcde606 100644
--- a/arch/arm/boot/dts/OK3506-S-common.dtsi
+++ b/arch/arm/boot/dts/OK3506-S-common.dtsi
@@ -20,6 +20,21 @@ forlinx-control {
                disp_type = "mipi";     // mipi or rgb
        };

+       /*
+        * External 1PPS input (GPIO1_B3) for time synchronization.
+        * The pin cannot be used as ETH_RMII0_PPSTRIG for IEEE1588
+        * aux timestamping: on RK3506 that function only feeds the MAC
+        * MCG presentation-time trigger (GRF_SOC_CON8[6]), so an
+        * external pulse never reaches the PTP aux snapshot FIFO.
+        */
+       pps: pps {
+               compatible = "pps-gpio";
+               pinctrl-names = "default";
+               pinctrl-0 = <&pps_gpio_pin>;
+               gpios = <&gpio1 RK_PB3 GPIO_ACTIVE_HIGH>;
+               status = "okay";
+       };
+
        acodec_sound: acodec-sound {
                status = "okay";
                compatible = "simple-audio-card";
@@ -273,7 +288,9 @@ &gmac0 {
        pinctrl-0 = <&eth_rmii0_miim_pins
                     &eth_rmii0_tx_bus2_pins
                     &eth_rmii0_rx_bus2_pins
-                    &eth_rmii0_clk_pins>;
+                    &eth_rmii0_clk_pins
+                    /* GPIO1_B1 (rm_io24) -> ETH_RMII0_PPSCLK, 1PPS output */
+                    &rm_io24_eth_rmii0_ppsclk>;

        phy-handle = <&rmii_phy0>;
        status = "okay";
@@ -637,6 +654,15 @@ ft5x06_mipi_gpio: ft5x06-mipi-gpio {
                };
        };

+       pps {
+               /* GPIO1_B3 as 1PPS input; change to &pcfg_pull_up if the
+                * source is open-drain / active-low.
+                */
+               pps_gpio_pin: pps-gpio-pin {
+                       rockchip,pins = <1 RK_PB3 RK_FUNC_GPIO &pcfg_pull_down>;
+               };
+       };
+
        lcd {
                rgb_pins: rgb-pins {
                        rockchip,pins =
diff --git a/arch/arm/configs/OK3506-S_linux_defconfig b/arch/arm/configs/OK3506-S_linux_defconfig
index cff8f77bf..3867142df 100644
--- a/arch/arm/configs/OK3506-S_linux_defconfig
+++ b/arch/arm/configs/OK3506-S_linux_defconfig
@@ -240,6 +240,7 @@ CONFIG_SPI_ROCKCHIP_FLEXBUS_FSPI=y
 CONFIG_SPI_ROCKCHIP_SFC=y
 CONFIG_SPI_SPIDEV=y
 # CONFIG_PTP_1588_CLOCK_KVM is not set
+CONFIG_PPS_CLIENT_GPIO=y
 CONFIG_GPIO_SYSFS=y
 CONFIG_POWER_RESET=y
 CONFIG_SYSCON_REBOOT_MODE=y
diff --git a/drivers/net/ethernet/stmicro/stmmac/dwmac-rk.c b/drivers/net/ethernet/stmicro/stmmac/dwmac-rk.c
index a0d227a6f..fb2333c41 100644
--- a/drivers/net/ethernet/stmicro/stmmac/dwmac-rk.c
+++ b/drivers/net/ethernet/stmicro/stmmac/dwmac-rk.c
@@ -27,6 +27,7 @@
 #include <linux/soc/rockchip/rk_vendor_storage.h>
 #include <soc/rockchip/rockchip_csu.h>
 #include "stmmac_platform.h"
+#include "stmmac_ptp.h"
 #include "dwmac-rk-tool.h"

 #define MAX_ETH                2
@@ -3116,6 +3117,14 @@ static int rk_gmac_probe(struct platform_device *pdev)
        plat_dat->get_eth_addr = rk_get_eth_addr;
        plat_dat->integrated_phy_power = rk_integrated_phy_power;

+       /* RK3506 GMAC has one auxiliary timestamp snapshot input
+        * (GMAC_MAC_HW_FEATURE2.AUXSNAPNUM = 1), fed by the
+        * ETH_RMIIx_PPSTRIG pin. Without this the PTP_EXTTS request
+        * path never sets ATSEN0 and no snapshot is ever taken.
+        */
+       if (data == &rk3506_ops)
+               plat_dat->ext_snapshot_num = AUX_SNAPSHOT0;
+
        plat_dat->bsp_priv = rk_gmac_setup(pdev, plat_dat, data);
        if (IS_ERR(plat_dat->bsp_priv)) {
                ret = PTR_ERR(plat_dat->bsp_priv);
```

Apply the changes above to the source code and build a new image.

### 2.3 Checking Whether the Configuration Took Effect

```bash
root@ok3506-buildroot:/# dmesg | grep -i "pps pps0"
[    5.358852] pps pps0: new PPS source pps.-1
[    5.358951] pps pps0: Registered IRQ 60 as PPS source
root@ok3506-buildroot:/# grep "pin 43" /sys/kernel/debug/pinctrl/*/pinmux-pins
pin 43 (gpio1-11): pps gpio1:43 function pps group pps-gpio-pin
root@ok3506-buildroot:/# cat /sys/kernel/debug/gpio | grep gpio-43
 gpio-43  (                    |pps                 ) in  hi IRQ
```

## 3. Verification Method

### 3.1 Loopback Self-Test

Short `GPIO1_B1` and `GPIO1_B3` on the same board.

1. Power on and prepare

```bash
root@ok3506-buildroot:/# ifconfig eth0 192.168.0.100
root@ok3506-buildroot:/# ls /sys/class/ptp/ /dev/ptp0 /dev/pps0
/dev/pps0  /dev/ptp0

/sys/class/ptp/:
ptp0
```

2. Device and driver self-check

```bash
root@ok3506-buildroot:/# dmesg | grep -i pps
[    3.785066] pps_core: LinuxPPS API ver. 1 registered
[    3.785080] pps_core: Software ver. 5.3.6 - Copyright 2005-2007 Rodolfo Giometti <giometti@linux.it>
root@ok3506-buildroot:/# grep "pin 41\|pin 43" /sys/kernel/debug/pinctrl/*/pinmux-pins
pin 41 (gpio1-9): ff4c8000.ethernet (GPIO UNCLAIMED) function rm_io24 group rm-io24-eth-rmii0-ppsclk
pin 43 (gpio1-11): pps gpio1:43 function pps group pps-gpio-pin
root@ok3506-buildroot:/# cat /sys/kernel/debug/gpio | grep -i pps
 gpio-43  (                    |pps                 ) in  lo IRQ
```

3. PPS output (`GPIO1_B1`)

```bash
root@ok3506-buildroot:/# ./testptp-arm-static -d /dev/ptp0 -c		# Expected: 1 external time stamp channels / 1 programmable periodic signals
capabilities:
  62500000 maximum frequency adjustment (ppb)
  0 programmable alarms
  1 external time stamp channels
  1 programmable periodic signals
  0 pulse per second
  0 programmable pins
  1 cross timestamping
  0 adjust_phase

root@ok3506-buildroot:/# ./testptp-arm-static -d /dev/ptp0 -s		# For testing: PHC <- system time
set time okay
root@ok3506-buildroot:/# ./testptp-arm-static -d /dev/ptp0 -p 1000000000 -i 0
periodic output request okay
root@ok3506-buildroot:/# devmem 0xff4c8b70
0x00000050					# 0x50 (PPSEN0=1, TRGTMODSEL=2, PPSCMD cleared after execution)
root@ok3506-buildroot:/# devmem 0xff4c8b88
0x02D69BE6					# 0x02D69BE6 (1 s)
root@ok3506-buildroot:/# devmem 0xff4c8b8c
0x016B4DF2					# 0x016B4DF2 (500 ms high; driver fixes a 50% duty cycle)

Pin check without an oscilloscope (using EXT_PORT as a free logic analyzer):
root@ok3506-buildroot:/# for i in $(seq 1 20); do devmem 0xff870070; usleep 100000; done
0x00000000
0x00000000
0x00000000
0x00000A00
0x00000A00
0x00000A00
0x00000A00
0x00000000
0x00000000
0x00000000
0x00000000
0x00000A00
0x00000A00
0x00000A00
0x00000A00
0x00000A00
0x00000000
0x00000000
0x00000000
0x00000000
# bit9 (0x200) should alternate between 0 and 1 at ~500 ms intervals; bit11 shows the external input level
If you have a multimeter, measure the B1 header pin on the DC voltage range: about half of VCCIO
(approx. 1.65 V for a 3.3 V bank, 0.9 V for a 1.8 V bank), oscillating every 500 ms.

To disable the output (at the end of the test):
root@ok3506-buildroot:/# ./testptp-arm-static -d /dev/ptp0 -p 0
periodic output request okay
The perout configuration is "written directly to hardware": it keeps running after testptp exits,
but is lost on eth0 down/up or a reboot and must be re-enabled.
```

4. PPS input (`GPIO1_B3`)

Use a jumper wire to short B1 and B3, keep the output enabled, and then run:

```bash
root@ok3506-buildroot:/# ./testptp-arm-static -d /dev/ptp0 -s
set time okay
root@ok3506-buildroot:/# ./testptp-arm-static -d /dev/ptp0 -p 1000000000 -i 0		# Re-enable if it was disabled
periodic output request okay
root@ok3506-buildroot:/# a0=$(cut -d'#' -f2 /sys/class/pps/pps0/assert); sleep 3

root@ok3506-buildroot:/# cat /sys/class/pps/pps0/assert			# Increases by ~1 per second
1794973917.000020741#105
root@ok3506-buildroot:/# cat /sys/class/pps/pps0/assert
1794973931.000021273#119
root@ok3506-buildroot:/# cat /proc/interrupts | grep rockchip_gpio_irq			# IRQ 60 count +1 per second
 60:        279          0          0  rockchip_gpio_irq  11 Edge      pps.-1
root@ok3506-buildroot:/# cat /proc/interrupts | grep rockchip_gpio_irq
 60:        281          0          0  rockchip_gpio_irq  11 Edge      pps.-1
```

5. Closed-loop time synchronization

```bash
root@ok3506-buildroot:/# ptp4l -i eth0 -s -m		# Formal step: first synchronize PHC from the PTP master clock
ptp4l[393.864]: selected /dev/ptp0 as PTP clock
ptp4l[393.869]: port 1 (eth0): INITIALIZING to LISTENING on INIT_COMPLETE
ptp4l[393.870]: port 0 (/var/run/ptp4l): INITIALIZING to LISTENING on INIT_COMPLETE
ptp4l[393.871]: port 0 (/var/run/ptp4lro): INITIALIZING to LISTENING on INIT_COMPLETE
ptp4l[401.117]: selected local clock 9ea9ea.fffe.d782f8 as best master
^C

root@ok3506-buildroot:/# ./testptp-arm-static -d /dev/ptp0 -p 1000000000 -i 0	# Re-enable 1PPS output (can be kept running by a script)
periodic output request okay
root@ok3506-buildroot:/# ./testptp-arm-static -d /dev/ptp0 -k 5			# Check the system <-> PHC offset
system and phc clock time offset request okay
system time: 1794974016.894038820
phc    time: 1794974016.894015891
system time: 1794974016.894043778
system/phc clock time offset is 25408 ns
system     clock time delay  is 4958 ns
system time: 1794974016.894043778
phc    time: 1794974016.894018768
system time: 1794974016.894045237
system/phc clock time offset is 25739 ns
system     clock time delay  is 1459 ns
system time: 1794974016.894045237
phc    time: 1794974016.894020091
system time: 1794974016.894046403
system/phc clock time offset is 25729 ns
system     clock time delay  is 1166 ns
system time: 1794974016.894046403
phc    time: 1794974016.894021141
system time: 1794974016.894047570
system/phc clock time offset is 25845 ns
system     clock time delay  is 1167 ns
system time: 1794974016.894047570
phc    time: 1794974016.894022212
system time: 1794974016.894048445
system/phc clock time offset is 25795 ns
system     clock time delay  is 875 ns
root@ok3506-buildroot:/#
```

### 3.2 Two-Board Test

Note: The board includes auto-start scripts `/etc/init.d/S65ptp4l` and `S66phc2sys`, so there is no need to run `ptp4l` or `phc2sys` manually.

Wiring:

By default, board A acts as the clock source and board B as the slave for time synchronization.

Board A `GPIO1_B1` -> Board B `GPIO1_B3` (PPS from A to B)  
Board B `GPIO1_B1` -> Board A `GPIO1_B3` (PPS from B to A)  
GND -> GND

The Ethernet ports of boards A and B must also be connected with a cable, with IP addresses in the same subnet and mutual ping connectivity.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/3506/ok3506-linux-6-1-99-configuring-pps-pin-and-verifying-time-synchronization-en/1798443543503_6685973c_681e_496d_aedf_c50daa4912f2.png)

#### Board A Configuration

```bash
root@ok3506-buildroot:/# ifconfig eth0 192.168.0.100
root@ok3506-buildroot:/# ping 192.168.0.200 -c 3
PING 192.168.0.200 (192.168.0.200) 56(84) bytes of data.
64 bytes from 192.168.0.200: icmp_seq=1 ttl=64 time=0.940 ms
64 bytes from 192.168.0.200: icmp_seq=2 ttl=64 time=1.25 ms
64 bytes from 192.168.0.200: icmp_seq=3 ttl=64 time=1.07 ms

--- 192.168.0.200 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 0.940/1.084/1.247/0.126 ms

# 1) Modify the auto-start configuration and restart the services
root@ok3506-buildroot:/# mkdir -p /etc/default
root@ok3506-buildroot:/# echo 'PTP4L_ARGS="-i eth0 -l 3"' > /etc/default/ptp4l
root@ok3506-buildroot:/# echo 'PHC2SYS_ARGS="-s CLOCK_REALTIME -c /dev/ptp0 -O 0 -l 3"' > /etc/default/phc2sys
root@ok3506-buildroot:/# /etc/init.d/S65ptp4l restart
Stopping linuxptp daemon: OK
Starting linuxptp daemon: OK
root@ok3506-buildroot:/# /etc/init.d/S66phc2sys restart
Stopping linuxptp system clock synchronization: OK
Starting linuxptp system clock synchronization: OK
root@ok3506-buildroot:/# ps | grep -E "ptp4l|phc2sys"
 1054 root     /usr/sbin/ptp4l -i eth0 -l 3
 1065 root     /usr/sbin/phc2sys -s CLOCK_REALTIME -c /dev/ptp0 -O 0 -l 3
 1074 root     grep -E ptp4l|phc2sys

# 2) PHC <- system time
root@ok3506-buildroot:/# date -u
Wed Nov 18 15:40:30 UTC 2026
root@ok3506-buildroot:/# ./testptp-arm-static -d /dev/ptp0 -s
set time okay
root@ok3506-buildroot:/# ./testptp-arm-static -d /dev/ptp0 -g		# Confirm that PHC is now at epoch time
clock time: 1795016489.155949879 or Wed Nov 18 15:41:29 2026
root@ok3506-buildroot:/# pmc -u -b 0 'GET TIME_STATUS_NP' | grep -iE "gmPresent|gmIdentity"
                gmPresent                  false
                gmIdentity                 3ef352.fffe.fcb859

# 3) Enable 1PPS output only after PHC is set
root@ok3506-buildroot:/# ./testptp-arm-static -d /dev/ptp0 -p 1000000000 -i 0
periodic output request okay
root@ok3506-buildroot:/# devmem 0xff4c8b70
0x00000050

root@ok3506-buildroot:/# date -u
Wed Nov 18 15:44:12 UTC 2026
```

#### Board B Configuration

```bash
root@ok3506-buildroot:/# ifconfig eth0 192.168.0.200
root@ok3506-buildroot:/# ping 192.168.0.100 -c 3
PING 192.168.0.100 (192.168.0.100) 56(84) bytes of data.
64 bytes from 192.168.0.100: icmp_seq=1 ttl=64 time=0.862 ms
64 bytes from 192.168.0.100: icmp_seq=2 ttl=64 time=0.905 ms
64 bytes from 192.168.0.100: icmp_seq=3 ttl=64 time=0.920 ms

--- 192.168.0.100 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 0.862/0.895/0.920/0.024 ms
root@ok3506-buildroot:/#
root@ok3506-buildroot:/# date			# At this point the time differs from board A by 30 seconds
Wed Nov 18 15:40:03 UTC 2026

# 1) Modify the auto-start configuration and restart the services
root@ok3506-buildroot:/# mkdir -p /etc/default
root@ok3506-buildroot:/# echo 'PTP4L_ARGS="-f /etc/linuxptp.cfg -l 3"' > /etc/default/ptp4l
root@ok3506-buildroot:/# echo 'PHC2SYS_ARGS="-s /dev/ptp0 -c CLOCK_REALTIME -O 0 -l 3"' > /etc/default/phc2sys
root@ok3506-buildroot:/# /etc/init.d/S65ptp4l restart
Stopping linuxptp daemon: OK
Starting linuxptp daemon: OK
root@ok3506-buildroot:/# /etc/init.d/S66phc2sys restart
Stopping linuxptp system clock synchronization: OK
Starting linuxptp system clock synchronization: OK
root@ok3506-buildroot:/# ps | grep -E "ptp4l|phc2sys"
 1190 root     /usr/sbin/ptp4l -f /etc/linuxptp.cfg -l 3
 1202 root     /usr/sbin/phc2sys -s /dev/ptp0 -c CLOCK_REALTIME -O 0 -l 3
 1210 root     grep -E ptp4l|phc2sys

root@ok3506-buildroot:/# pmc -u -b 0 'GET CURRENT_DATA_SET'
sending: GET CURRENT_DATA_SET
        9ea9ea.fffe.d782f8-0 seq 0 RESPONSE MANAGEMENT CURRENT_DATA_SET
                stepsRemoved     1
                offsetFromMaster -5.0
                meanPathDelay    1228.0
root@ok3506-buildroot:/# pmc -u -b 0 'GET TIME_STATUS_NP'
sending: GET TIME_STATUS_NP
        9ea9ea.fffe.d782f8-0 seq 0 RESPONSE MANAGEMENT TIME_STATUS_NP
                master_offset              -110
                ingress_time               1795016630864447752
                cumulativeScaledRateOffset +0.000000000
                scaledLastGmPhaseChange    0
                gmTimeBaseIndicator        0
                lastGmPhaseChange          0x0000'0000000000000000.0000
                gmPresent                  true
                gmIdentity                 3ef352.fffe.fcb859
root@ok3506-buildroot:/# ./testptp-arm-static -d /dev/ptp0 -k 3
system and phc clock time offset request okay
system time: 1795016642.671083737
phc    time: 1795016642.671087030
system time: 1795016642.671088987
system/phc clock time offset is -668 ns
system     clock time delay  is 5250 ns
system time: 1795016642.671088987
phc    time: 1795016642.671089676
system time: 1795016642.671090154
system/phc clock time offset is -106 ns
system     clock time delay  is 1167 ns
system time: 1795016642.671090154
phc    time: 1795016642.671090831
system time: 1795016642.671091320
system/phc clock time offset is -94 ns
system     clock time delay  is 1166 ns

root@ok3506-buildroot:/# date -u	# Time now matches board A
Wed Nov 18 15:44:11 UTC 2026

# Check interrupts: count increases by 1 per second
root@ok3506-buildroot:/# cat /proc/interrupts | grep rockchip_gpio_irq
 60:       1397          0          0  rockchip_gpio_irq  11 Edge      pps.-1
root@ok3506-buildroot:/# cat /proc/interrupts | grep rockchip_gpio_irq
 60:       1400          0          0  rockchip_gpio_irq  11 Edge      pps.-1
root@ok3506-buildroot:/# cat /proc/interrupts | grep rockchip_gpio_irq
 60:       1401          0          0  rockchip_gpio_irq  11 Edge      pps.-1

# Sample 30 edges
root@ok3506-buildroot:/# for i in $(seq 1 30); do cat /sys/class/pps/pps0/assert; sleep 1; done > /tmp/pps.log
root@ok3506-buildroot:/# wc -l /tmp/pps.log
30 /tmp/pps.log
# Jitter / mean
root@ok3506-buildroot:/# awk -F'[.#]' '{f=$2/1e6; if(NR==1||f<min)min=f; if(NR==1||f>max)max=f; s+=$2/1e6; n++} END{printf "frac mean=%.3f ms min=%.3f max=%.3f pp=%.3f ms\n",s/n,min,max,max-min}' /tmp/pps.log
frac mean=999.978 ms min=999.975 max=999.998 pp=0.023 ms
# Period (clock frequency difference between the two boards)
root@ok3506-buildroot:/# awk -F'[.#]' '{t=$1+$2/1e9; q=$3; if(NR==1){t0=t;q0=q}} END{printf "avg period=%.9f s over %d edges\n",(t-t0)/(q-q0),q-q0}' /tmp/pps.log
avg period=0.999999244 s over 29 edges
Expected: frac mean is a steady value in the tens to hundreds of microseconds, pp < 1 ms,
and avg period ≈ 1.000000000.
```

The above is a simple method for verifying that the PPS function works properly.
