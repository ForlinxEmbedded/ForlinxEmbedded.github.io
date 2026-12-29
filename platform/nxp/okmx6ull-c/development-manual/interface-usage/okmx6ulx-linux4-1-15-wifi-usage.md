# OKMX6ULx Linux 4.1.15 WiFi Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |

## Overview

This document describes how to use WiFi on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

This document involves pin multiplexing and requires device tree modification. Refer to [Kernel and Device Tree Modification](https://forlinx-book.yuque.com/okypkp/okmx6ull-s/mnpbcfqz3qd0aehm) to confirm the device tree in use.

## 1. Using SDIO WiFi

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-wifi-usage/1722042537493_e4db52a0_d401_46ba_b403_d2f5ece236e7.jpeg)

Before use, modify and replace the device tree. The default file is `arch/arm/boot/dts/imx6ull-14x14-evk.dts`, which is changed from:

```text
827 &usdhc1 {
……
832         cd-gpios = <&gpio1 19 0>;
……
838 };
```

to:

```text
827 &usdhc1 {
 ……
832         /*     cd-gpios = <&gpio1 19 0>;   */
833         nonremovable;
……
838 };
```

Compile and replace it with this device tree.

SDIO WiFi test procedure:

**Step 1:** Power off the development board, connect the Forlinx SDIO WiFi module to the SDIO interface of the Forlinx development board, and install it as shown above.

**Step 2:** Power on the board and boot Linux. By default, the module is loaded automatically after insertion. If it is not loaded automatically, make sure it is unloaded and then load it manually.

```text
root@fl-imx6ull:~# insmod /lib/modules/$(uname -r)/kernel/drivers/net/wireless/realtek/rtl8189ES/8189es.ko
```

Check the loaded driver:

```text
root@fl-imx6ull:~#lsmod
```

The following information indicates that the module and driver matched successfully:

```text
root@fl-imx6ull:~# lsmod
Module                  Size  Used by
mx6s_capture           14876  0
ov9650_camera          13070  0
8189es                885053  0
8723bu               1313893  0
```

Unload the `8723bu` driver to avoid confusion.

```text
oot@imx6ulevk:~# rmmod 8723bu
usbcore: deregistering interface driver rtl8723bu
```

**Step 3:** Run the following command to check the WiFi adapter status of the board. The router uses WPA encryption.

```text
root@fl-imx6ull:~#ifconfig wlan0
```

Serial console output:

```text
wlan0   Link encap:Ethernet  HWaddr E8:4E:06:13:0F:E8
          	BROADCAST MULTICAST  MTU:1500  Metric:1
          	RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          	TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          	collisions:0 txqueuelen:1000
          	RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)
```

**Step 4:** Disable the Ethernet adapter with the following command:

```text
root@fl-imx6ull:~#ifconfig eth0 down
root@fl-imx6ull:~#ifconfig eth1 down
```

**Step 5:** Start SDIO WiFi with the following command:

```text
root@fl-imx6ull:~#ifconfig wlan0 up
```

**Step 6:** Scan for wireless networks using SDIO WiFi with the following command:

```text
root@fl-imx6ull:~# iwlist wlan0 scan
          Cell 04 - Address: 00:21:27:65:77:5E
                    ESSID:"devnet"
                    Protocol:IEEE 802.11bg
                    Mode:Master
                    Frequency:2.437 GHz (Channel 6)
                    Encryption key:on
                    Bit Rates:54 Mb/s
                    Quality=20/100  Signal level=87/100
```

**Step 7:** Set the ESSID of SDIO WiFi (this step can be omitted):

```text
#iwconfig wlan0 essid devnet
```

**Step 8:** Generate the WPA password. The `wpa_passphrase` command reads the plaintext from standard input and waits for input after execution.

```text
#wpa_passphrase "devnet" > wpa.conf
1234567890
```

Enter the plaintext password and press Enter; it is automatically saved to `wpa.conf`.

**Step 9:** Connect to the router with the following command:

```text
#wpa_supplicant -Dwext -cwpa.conf -iwlan0  &
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-wifi-usage/1722042537742_64b4e5c7_45ca_48d8_94e2_b468fc82e6e0.png)

If the WiFi module fails to connect, before reconnecting to the router, use `ps` to check whether a `wpa_supplicant -Dwext -cwpa.conf -iwlan0` process exists. If it does, kill the process and then connect to the router again.

**Step 10:** Obtain an IP address automatically via DHCP with the following command:

```text
# udhcpc -iwlan0

```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-wifi-usage/1722042537954_4488a97e_69ac_4189_ad6f_b451ea30e9a5.png)

**Step 11:** Ping an IP address or domain name with the following command:

```text
#ping www.forlinx.com
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-wifi-usage/1722042538148_ebd6a69a_666a_4a5c_b216_b52dcd234091.png)

**Step 12:** Unload the module from the kernel.

```text
root@fl-imx6ull:~# rmmod 8189es
[  725.946669] RTL871X: module exit start
[  725.993183] RTL871X: indicate disassoc
[  726.000795] RTL871X: rtw_ndev_uninit(wlan0) if1
[  726.068585] RTL871X: rtw_cmd_thread: DriverStopped(True) SurpriseRemoved(False) break at line 564
[  726.088291] RTL871X: rtw_dev_unload: driver not in IPS
[  726.099148] RTL871X: module exit success
```

When connecting to a router using WEP encryption, use the following commands:

Set the ESSID:

```text
root@fl-imx6ull:~# iwconfig wlan0 essid "devnet"
```

Set the router access password:

```text
root@fl-imx6ull:~# iwconfig wlan0 key "1234567890"
```

After that, either obtain an IP address dynamically or configure a static IP and gateway.

Note: This section shows an example of connecting an SDIO WiFi module to a router. Network environments differ, so configure the settings according to your actual conditions when performing this test.
