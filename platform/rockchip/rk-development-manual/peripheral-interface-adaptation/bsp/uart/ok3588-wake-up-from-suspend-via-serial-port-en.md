# OK3588 Wake-up from Suspend via Serial Port

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/11/2026 | V1.0 | Initial release |

DISCLAIMER
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.
All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or consequential damages incurred by users during their use for any reason.
General
This article applies to the OK3588 Buildroot source code; other platforms can use it as a reference, but paths may differ slightly.
View Changelog

| **Date**    | **Manual Version**    | **Updates**    |
| --- | --- | --- |
| March 4, 2025    | V1.0    | Filing    |


# Background of the Requirement
The customer wants the board to wake up via the serial port during suspend.


<x id="1"/>Reference Documentation
docs\cn\Common\TRUST\Rockchip_RK3588_Developer_Guide_System_Suspend_CN.pdf

## Additional Notes on the RK Documentation
The Forlinx SDK is configured by default in **logic power-off mode**, i.e., the lowest-power standby mode.

****


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3588-wake-up-from-suspend-via-serial-port-en/1794384055168_6f0704ee_5776_4a9a_bfab_4f4c0c4367e9.png)

  
The PMU is an always-on Power Management Unit.

As mentioned above, "uart0 is in pd_pmu1"; pd_pmu1 is always on, managed by the ATF firmware, and Linux does not directly switch it on or off.

# **<font style="color:rgb(34, 34, 34);">2. Modification Method</font>**
First, make sure the uart0 node is properly enabled in OK3588-linux-fs/kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi.

Note that you must ensure normal communication in non-suspend mode.

```shell
&uart0 {
	pinctrl-names = "default";
	pinctrl-0 = <&uart0m1_xfer>;
	status = "okay";
};
```

 Directly edit OK3588-linux-fs/kernel/arch/arm64/boot/dts/rockchip/rk3588s.dtsi

As described in the figure below, for uart0 wake-up you likewise need to remove RKPM_SLP_PMU_PMUALIVE_32K, RKPM_SLP_PMU_DIS_OSC, and RKPM_SLP_32K_EXT.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3588-wake-up-from-suspend-via-serial-port-en/1794387695011_d00fda59_ebaa_4f11_b9d2_c696af162f3b.png)

```shell
diff --git a/kernel-6.1/arch/arm64/boot/dts/rockchip/rk3588s.dtsi b/kernel-6.1/a
rch/arm64/boot/dts/rockchip/rk3588s.dtsi
index 1a99cf76e9..34de716440 100644
--- a/kernel-6.1/arch/arm64/boot/dts/rockchip/rk3588s.dtsi
+++ b/kernel-6.1/arch/arm64/boot/dts/rockchip/rk3588s.dtsi
@@ -2769,14 +2769,12 @@ rockchip_suspend: rockchip-suspend {
                rockchip,sleep-mode-config = <
                        (0
                        | RKPM_SLP_ARMOFF_LOGOFF
-                       | RKPM_SLP_PMU_PMUALIVE_32K
-                       | RKPM_SLP_PMU_DIS_OSC
-                       | RKPM_SLP_32K_EXT
                        )
                >;
                rockchip,wakeup-config = <
                        (0
                        | RKPM_GPIO_WKUP_EN
+                       | RKPM_UART0_WKUP_EN
                        )
                >;
                power-domains = <&power RK3588_PD_USB>;
```

## Note
### `RKPM_UART0_WKUP_EN` Description
`RKPM_UART0_WKUP_EN` corresponds to the **entire UART0 controller** ([serial@fd890000](arch/arm64/boot/dts/rockchip/rk3588s.dtsi#L3757)), not a fixed pin group in pinctrl.

It enables the PMU's "UART0 interrupt wake-up" source; which pin group actually carries it depends on the currently active pinctrl of `&uart0` (the SoC dtsi default is **M1 -> GPIO0_B0/GPIO0_B1**).


### The Three Pin Groups of UART0
[rk3588s-pinctrl.dtsi:2989-3012](arch/arm64/boot/dts/rockchip/rk3588s-pinctrl.dtsi#L2989-L3012)：

| Group | Node | RX (used for wake-up) | TX | Power Domain |
| --- | --- | --- | --- | --- |
| M0 | `uart0m0_xfer` | **GPIO0_C4**（func 4） | GPIO0_C5 | PMUIO2 |
| M1 (default) | `uart0m1_xfer` | **GPIO0_B0** (func 4) | GPIO0_B1 | PMUIO1 |
| M2 | `uart0m2_xfer` | **GPIO4_A4**（func 10） | GPIO4_A3 | VCCIO6 |


The [uart0 node](arch/arm64/boot/dts/rockchip/rk3588s.dtsi#L3766-L3768) defaults to `pinctrl-0 = <&uart0m1_xfer>`, so under the SoC dtsi default combination, the wake-up input pin is **GPIO0_B0 (UART0_RX_M1)**, and TX is unrelated to wake-up.


## Practical Selection Recommendations
+ **M0 and M1 are usable**: both are in GPIO0 (PMU IO domain, with the GPIO0 controller in pd_pmu) and remain active during suspend; on RK3588, only the GPIO0 group can directly serve as a GPIO wake-up source.
+ **M2 is not recommended**: it is in GPIO4 (VCCIO6 Domain), which is powered off during logic power-off suspend, so RX cannot receive signals;
+ Therefore, in practice the choice is basically between **M1 (default, GPIO0_B0/B1)** and **M0 (GPIO0_C4/C5)**.


# <font style="color:rgb(51, 51, 51);"> Test Method </font>
```shell
echo mem > /sys/power/state
```

<font style="color:rgb(34, 34, 34);">Enter suspend mode and send data from the peer device over UART to wake up the board.</font>
