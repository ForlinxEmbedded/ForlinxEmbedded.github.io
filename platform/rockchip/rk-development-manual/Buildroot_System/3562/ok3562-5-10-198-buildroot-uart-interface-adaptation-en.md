# OK3562 5.10.198 Buildroot UART Interface Adaptation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/01/2026 | V1.0 | Initial release |

## Scope

This document applies primarily to the Linux 5.10 operating system on the Forlinx OK3562 series platform. It can also be used as a reference for other platforms, but differences exist between platforms and versions, so modifications must be adapted to the target system.

## 1. Using Serial Ports

### 1.1 Adding UART Interfaces

#### 1.1.1 Check the Pin Multiplexing Table

This section uses UART7 and UART5 as examples to explain how to multiplex UART pins on OK3562.

![OK3562 pin multiplexing table](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-uart-interface-adaptation-en/1793777007857_ba440a5b_3f34_47e6_a05d_ce9feaea9eef.png)

From the pin multiplexing table, you can see the pins corresponding to UART7 and UART5 that are to be multiplexed; their current function is SDMMC0.

#### 1.1.2 Modify the Device Tree

The device tree files for OK3562-C are located at:

- `kernel-5.10/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi`
- `kernel-5.10/arch/arm64/boot/dts/rockchip/rk3562-pinctrl.dtsi`

In `rk3562-pinctrl.dtsi`, find the pin definitions for UART7 and UART5. Pins 1 RX_PB3 and 1 RX_PB4 belong to the `uart7m1_xfer` group, and pins 1 RX_PB7 and 1 RX_PC0 belong to the `uart5m0_xfer` group:

```text
	uart7 {
		/omit-if-no-ref/
		uart7m0_xfer: uart7m0-xfer {
			rockchip,pins =
				/* uart7_rx_m0 */
				<3 RK_PC7 3 &pcfg_pull_up>,
				/* uart7_tx_m0 */
				<3 RK_PC4 3 &pcfg_pull_up>;
		};

		/omit-if-no-ref/
		uart7m0_ctsn: uart7m0-ctsn {
			rockchip,pins =
				/* uart7m0_ctsn */
				<3 RK_PD2 3 &pcfg_pull_none>;
		};
		/omit-if-no-ref/
		uart7m0_rtsn: uart7m0-rtsn {
			rockchip,pins =
				/* uart7m0_rtsn */
				<3 RK_PD3 3 &pcfg_pull_none>;
		};

		/omit-if-no-ref/
		uart7m1_xfer: uart7m1-xfer {
			rockchip,pins =
				/* uart7_rx_m1 */
				<1 RK_PB3 3 &pcfg_pull_up>,
				/* uart7_tx_m1 */
				<1 RK_PB4 3 &pcfg_pull_up>;
		};
	};
```

![UART7 pinctrl definitions](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-uart-interface-adaptation-en/1793777855015_6e5eff62_6491_455c_864b_6e278290aa0c.png)

```text
	uart5 {
		/omit-if-no-ref/
		uart5m0_xfer: uart5m0-xfer {
			rockchip,pins =
				/* uart5_rx_m0 */
				<1 RK_PB7 3 &pcfg_pull_up>,
				/* uart5_tx_m0 */
				<1 RK_PC0 3 &pcfg_pull_up>;
		};

		/omit-if-no-ref/
		uart5m0_ctsn: uart5m0-ctsn {
			rockchip,pins =
				/* uart5m0_ctsn */
				<1 RK_PB5 3 &pcfg_pull_none>;
		};
		/omit-if-no-ref/
		uart5m0_rtsn: uart5m0-rtsn {
			rockchip,pins =
				/* uart5m0_rtsn */
				<1 RK_PB6 3 &pcfg_pull_none>;
		};
```

![UART5 pinctrl definitions](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-uart-interface-adaptation-en/1793778415638_b4f78cf6_d24c_4a71_95a8_25e21b360224.png)

Then modify the `OK3562-C-common.dtsi` device tree file by adding the `&uart7` and `&uart5` nodes:

```text
&uart5 {
	status = "okay";
	pinctrl-names = "default";
	pinctrl-0 = <&uart5m0_xfer>;
};

&uart7 {
	status = "okay";
	pinctrl-names = "default";
	pinctrl-0 = <&uart7m1_xfer>;
};
```

![UART nodes added to the device tree](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-uart-interface-adaptation-en/1793778100677_7078e290_7071_4251_a81e_be94c1f16561.png)

In addition, other nodes that use this pin group must be disabled, either by commenting them out or by setting `status = "disabled"`:

```text
&sdmmc0 {
	no-sdio;
	no-mmc;
	bus-width = <4>;
	cap-mmc-highspeed;
	cap-sd-highspeed;
	disable-wp;
	sd-uhs-sdr104;
	vmmc-supply = <&vcc3v3_sd>;
	vqmmc-supply = <&vccio_sd>;
	pinctrl-names = "default";
	pinctrl-0 = <&sdmmc0_bus4 &sdmmc0_clk &sdmmc0_cmd &sdmmc0_det>;
	status = "disabled";
};
```

#### 1.1.3 Verify on the Development Board

After updating the `boot.img` image, run `ls /dev/ttyS*` on the command line. The `/dev/ttyS7` and `/dev/ttyS5` nodes should be present:

```text
root@OK3562-C-buildroot:~# ls /dev/ttyS*
/dev/ttyS4  /dev/ttyS5  /dev/ttyS7  /dev/ttyS8
```
