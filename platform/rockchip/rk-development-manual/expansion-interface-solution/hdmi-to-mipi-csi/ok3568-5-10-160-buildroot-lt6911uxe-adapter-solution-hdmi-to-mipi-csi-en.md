# OK3568 5.10.160 Buildroot LT6911UXE Adapter Solution (HDMI to MIPI-CSI Capture)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2025/03/17 | V1.0 | Initial release |

## Overview

Porting of the OK3568 LT6911UXE converter chip (HDMI to MIPI-CSI) and handling of key issues encountered during the process.

## Requirements
The RK3568 needs to receive HDMI signals, but the CPU does not natively support HDMI input, so an HDMI-to-MIPI converter chip is used.

## 1. Partial Schematic Diagram
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/hdmi-to-mipi-csi/ok3568-5-10-160-buildroot-lt6911uxe-adapter-solution-hdmi-to-mipi-csi-en/d06_img001.png)

## 2. Source Code Modification
### 2.1 Driver
Use the built-in kernel driver `drivers/media/i2c/lt6911uxe.c`. Select the driver via `make ARCH=arm64 menuconfig`, then run `cp .config arch/arm64/configs/OK3568-C-linux_defconfig` to save it as the default configuration and ensure the driver is built into the kernel.

### 2.2 Device Tree Modification
The device tree changes are as follows:

```text
/ {

	model = "Forlinx OK3568-C Board";
	compatible = "forlinx,ok3568", "rockchip,rk3568-evb1-ddr4-v10", "rockchip,rk3568";

	ext_lt6911uxe_clk: external-lt6911uxe-clock {
		compatible = "fixed-clock";
		clock-frequency = <24000000>;
		clock-output-names = "CLK_CAMERA_24MHZ";
		#clock-cells = <0>;
   	};
// Add the clock description under the root node
}

// Add the device description under the device tree bus node
&i2c5 {
	status = "okay";

    lt6911uxe: lt6911_hdmi@2b {
        compatible = "lontium,lt6911uxe";
        status = "disabled";
        reg = <0x2b>;

        clocks = <&ext_lt6911uxe_clk>;
        clock-names = "xvclk";
        power-domains = <&power RK3568_PD_VI>;
        reset-gpios = <&gpio3 RK_PC5 GPIO_ACTIVE_HIGH>;

        rockchip,camera-module-index = <1>;
        rockchip,camera-module-facing = "back";
        rockchip,camera-module-name = "forlinx";
        rockchip,camera-module-lens-name = "default";
        port {
            lt6911uxe_out: endpoint {
                remote-endpoint = <&lt6911_in_dphy1>;
                data-lanes = <1 2>;
            };
        };
    };

};

&csi2_dphy0 {
	status = "disabled";
};

&csi2_dphy1 {
	status = "okay";

	ports {
		#address-cells = <1>;
		#size-cells = <0>;
		port@0 {
			reg = <0>;
			#address-cells = <1>;
			#size-cells = <0>;

            lt6911_in_dphy1: endpoint@1 {
                reg = <1>;
                remote-endpoint = <&lt6911uxe_out>;
                data-lanes = <1 2>;
            };

			dphy1_mipi_in_lt9211: endpoint@2 {
				reg = <2>;
				remote-endpoint = <&cam1_lt9211_out>;
				data-lanes = <1 2>;
			};
		};
		port@1 {
			reg = <1>;
			#address-cells = <1>;
			#size-cells = <0>;

			csidphy_out: endpoint@0 {
				reg = <0>;
				remote-endpoint = <&isp0_in>;
			};
		};
	};
};
```

### 2.3 LT6911 Firmware Flashing
Flash the firmware to the LT6911 using the Windows tool over a USB-to-I2C adapter.

Windows tool: [LT Programmer_20231026.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2025/rar/45387297/1742180168866-852694fe-7817-4c4f-99c8-88f81a6267ce.rar)

LT6911 firmware: [LT6911UXE_CSI_YUV422_8BIT_MipiClkBurst_2Lane_Ver24053001.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45387297/1742180210075-fc62c963-e30b-4876-b95f-0b654bb2d8ec.zip)

## 3. Function Verification
After the driver is loaded, a `video` node is created; test it with the `gst-launch` command.

```text
media-ctl -p -d /dev/media0  /* Check the topology */
gst-launch-1.0 v4l2src device=/dev/video16  io-mode=2 ! videoconvert ! video/x-raw,format=NV12, width=1920, height=1080,framerate=30/1  ! autovideosink
/* After locating the virtual node, preview the node image with gst */
```

## 4. Annex
Kernel driver file (included in the default kernel; kept here for verification): [lt6911uxe.c](https://forlinx-book.yuque.com/attachments/yuque/0/2025/c/45387297/1742180259236-939b845c-3a7f-4046-8656-d4d2c8a91813.c)

## 5. Troubleshooting
### 5.1 Incorrect Lane Count
No image can be captured, and the following error occurs during preview:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/hdmi-to-mipi-csi/ok3568-5-10-160-buildroot-lt6911uxe-adapter-solution-hdmi-to-mipi-csi-en/d06_img002.png)

The driver loads successfully but no image is captured; re-flash the LT6911 with the 2-lane firmware.
