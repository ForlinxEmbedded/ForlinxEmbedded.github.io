# OK62xx-C UART Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK62xx platforms running Linux 6.1.33. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## 1. Using the M-Core UART on the A-Core

1. Modify the device tree as follows:

```text
diff --git a/arch/arm64/boot/dts/ti/OK62xx.dtsi b/arch/arm64/boot/dts/ti/OK62xx.dtsi
index dad7f8e98..2c9bc040e 100644
--- a/arch/arm64/boot/dts/ti/OK62xx.dtsi
+++ b/arch/arm64/boot/dts/ti/OK62xx.dtsi
@@ -673,6 +673,12 @@ spidev1: spi@0 {
     };
 };

+&mcu_uart0{
+        pinctrl-names = "default";
+        pinctrl-0 = <&mcu_uart0_pins_default>;
+        status = "okay";
+};
+
/* wkup_uart0 is reserved for firmware usage */
&wkup_uart0 {
pinctrl-names = "default";

/* If the mcu_uart0_pins_default node does not exist in this file, add the following code under &mcu_pmx0 */

mcu_uart0_pins_default: mcu-uart0-pins-default {
pinctrl-single,pins = <
AM62X_MCU_IOPAD(0x014, PIN_INPUT, 0) /* (B5) MCU_UART0_RXD */
AM62X_MCU_IOPAD(0x018, PIN_OUTPUT, 0) /* (A5) MCU_UART0_TXD */
>;
};
```

2. After modifying the device tree, build and flash it.

3. Test as follows:

Short the two pins shown in the figure: ![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-uart-usage/1718323659140_fbb40847_2106_4a01_890f_c74a0d71cb50.png)

Perform a loopback test on the development board using the commands shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-uart-usage/1718323659337_1a8d95ff_30b9_4ef4_a259_293a7a01fdc1.png)

#
