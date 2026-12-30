# T536 Linux 5.10 GPIO Suspend and Resume Solution

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok536 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

![](https://cdn.nlark.com/yuque/0/2026/png/28753519/1776909779989-b8febb17-31aa-481d-9819-cde4599b6c3f.png)

## 1. Selecting the Wake-Up Source I/O

According to the vendor documentation, only GPIOs in the `cpus` domain can be used as wake-up sources, i.e., I/Os in the PL group. Find a suitable I/O on the T536 base board; PL8 is selected here as the wake-up source.

![](https://cdn.nlark.com/yuque/0/2026/png/28753519/1776910342729-0a714ed1-4660-4fa3-bc69-fd6d5e6244da.png)

## 2. Modifying the Device Tree

Note: on Ubuntu, change the key value to `143`.

```text
diff --git a/device/config/chips/t536/configs/OKT536-C/linux-5.10-origin/OKT536-C-Common.dtsi b/device/config/chips/t536/configs/OKT536-C/linux-5.10-origin/OKT536-C-Common.dtsi
index 81c42386..66351230 100644
--- a/device/config/chips/t536/configs/OKT536-C/linux-5.10-origin/OKT536-C-Common.dtsi
+++ b/device/config/chips/t536/configs/OKT536-C/linux-5.10-origin/OKT536-C-Common.dtsi
@@ -219,7 +219,29 @@
                        gpios = <&pio PB 8 GPIO_ACTIVE_LOW>;
                };
        };
-
+WAKEUP_EVENT {
+                compatible = "gpio-keys";
+
+                wakeup_key {
+                        label = "pl8_wakeup";
+                        /* assign a standard Linux key code, e.g. 116 for KEY_POWER */
+                        linux,code = <143>; 
+                        
+                        /* 1. the pin controller must be r_pio (bank 0, pin 8 for the PL group) */
+                        gpios = <&r_pio 0 8 GPIO_ACTIVE_LOW>;
+                        
+                        /* 2. the interrupt parent must point to r_pio, not the default GIC */
+                        interrupt-parent = <&r_pio>;
+                        
+                        /* 3. configure the interrupt trigger: bank 0, pin 8, active-low */
+                        /* the last 8 here represents IRQ_TYPE_LEVEL_LOW (active-low trigger) */
+                        /* if your device tree includes <dt-bindings/interrupt-controller/irq.h>, you can use IRQ_TYPE_LEVEL_LOW */
+                        interrupts = <0 8 8>; 
+                        
+                        /* 4. declare this as a system wake-up source */
+                        wakeup-source;
+                };
+        };
        POWER_DETECT_EVENT {
                compatible = "gpio-keys";

@@ -260,6 +282,19 @@
};
};
&r_pio {
+       wakeup_pl8_pin: wakeup-pl8-pin {
+        pins = "PL8";
+        function = "gpio_in";    /* set as input; some BSPs may require "s_eint8" */
+        bias-disable;            /* internal pull-up; choose pull-up or pull-down according to your external circuit */
+    };
uart15_pins_a: uart15_pins@0 {
pins = "PL10", "PL11", "PL12", "PL13";
function = "s_uart0";
@@ -1008,17 +1048,17 @@
function = "gpio_in";
};
```

## 3. Testing

echo mem > /sys/power/state

Then ground PL8 to wake up the system ![](https://cdn.nlark.com/yuque/0/2026/png/28753519/1776913303031-8ca8cd83-708e-4af1-927f-2e8e90ff3abc.png)
