# OKMX6ULx Linux 4.1.15 SPI Usage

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

This document describes how to use SPI on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. Using the SPI Interface

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042022664-471b9278-842d-4fc2-a5c3-3f16661aa504.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042022984-a009b4fe-2ac3-4d3e-99bc-41b70a64e652.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042023239-622d6469-0a2d-482d-83b3-0cc3e7a1a555.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042023428-d3c3f438-fafb-4ba3-a211-cd5dd0fb1e2c.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042023819-cd2f4ce3-84ac-451e-8121-343339da03a4.png)

The first column is the interface number, the second column is the function, the third column lists the pins that can be multiplexed to this function, and the fourth column is the pin mode.

**The following uses adding `ecspi1` as an example:**

1. Select four pin groups for `ecspi1` from the table above: `CSI_DATA07` for MISO, `CSI_DATA06` for MOSI, `CSI_DATA04` for SCLK, and `CSI_DATA05` for SS0.
2. Add the `ecspi1` node in the corresponding device tree file.

Refer to [Kernel and Device Tree Modification](https://forlinx-book.yuque.com/okypkp/okmx6ull-s/mnpbcfqz3qd0aehm) to select the required device tree file. OKMX6ULL-S is used as an example here.

```text
&ecspi1 {
	compatible = "fsl,imx6ul-ecspi";
        fsl,spi-num-chipselects = <1>;
	cs-gpios = <&gpio4 26 0>;
	pinctrl-names = "default";
	pinctrl-0 = <&pinctrl_ecspi1>,<&pinctrl_ecspi1_cs>;
	status = "okay";

	spidev@0{
		compatible = "spidev";
		spi-max-frequency = <20000000>;
		reg = <0>;
		status = "okay";
	};
};
```

3. Add `pinctrl_ecspi1` and `pinctrl_ecspi1_cs` under the `&iomuxc` node

```text
pinctrl_ecspi1: ecspi1grp {
			 fsl,pins = <
				MX6UL_PAD_CSI_DATA07__ECSPI1_MISO   0x100b1
				MX6UL_PAD_CSI_DATA06__ECSPI1_MOSI   0x100b1
				MX6UL_PAD_CSI_DATA04__ECSPI1_SCLK   0x100b1
			 >;
		};
pinctrl_ecspi1_cs: ecspi1_csgrp {
			 fsl,pins = <
				MX6UL_PAD_CSI_DATA05__GPIO4_IO26   0x80000000
			 >;
		};
```

4. Disable the previous CSI function to avoid pin multiplexing conflicts

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1725846868241-4f0331d4-4531-445c-93d0-e9b116e17882.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1725846914584-2ab9da9e-87ec-4e48-b7a7-8b131552d682.png)

5. Compile the device tree according to the User Compilation Manual, replace the previous `.dtb` file, and reflash.
6. Restart the board and check whether `/dev/spidev0.0` is generated. If it exists, `ecspi1` was added successfully.
7. This test shorts MISO and MOSI. Run `fltest_cmd_spidev -D /dev/spidev0.0`.

    Source code:

[spi.c](https://forlinx-book.yuque.com/attachments/yuque/0/2024/c/42702886/1735003463212-b6d796d0-4f0d-43cb-be51-f9f08512c233.c)

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042024514-efa6c0e1-fde6-4bba-937b-68565e7cfbd6.png)

## 2. SPI-to-CAN

1. Add the MCP2515 driver

Configure the `imx6ull_defconfig` file (`arch/arm/configs/imx6ull_defconfig`) as follows:

```text
CONFIG_CAN_MCP251X=y
```

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042039078-5585331c-d950-439d-bac4-1e1acbefbdf4.png)

2. Configure the device tree

Add a `clocks` node under the root node of the device tree

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042039337-4754a093-3d65-449c-ad68-1a0c8e1f86d3.png)

3. Refer to the "SPI Interface" section of the Application Note, add `ecspi2`, and change its `spidev` device to `can0: mcp2515`

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042039573-3c00ef3e-f6db-41d0-8ced-6f7c7b4400ef.png)

Add the `pinctrl_ecspi2`, `pinctrl_ecspi2_cs`, and `pinctrl_can` configurations

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042039791-07e5d4d7-7b19-4a34-992d-ccd16788e351.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042040073-8c6b8625-e3ee-4bd1-aa13-299e5a0a732c.png)

4. Disable the previous CSI function to avoid pin multiplexing conflicts

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042040344-7533e650-f4db-4a68-b533-0f00147416cc.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042040542-0fb1f6c1-aa55-484f-91b6-0a9f33760395.png)

5. Disable the native `flexcan1` and `flexcan2`

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722042040797-ca4eb890-a4bb-4751-997c-127e5792df5b.png)

6. Recompile the kernel and device tree, and reflash.
7. After the `ecspi2` driver is loaded successfully, `cat /sys/bus/spi/devices/spi1.0/modalias` shows `spi:mcp2515`.
8. `ifconfig` shows a `can0` node. Refer to the FlexCAN device chapter in the *User Manual* for testing.
