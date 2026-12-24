# OK3588 5.10.209 Desktop 22.04 Enabling WebGL in Chromium

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/01/2026 | V1.0 | Initial release |


## Overview

The procedure for enabling WebGL in Chromium is the same on OK3588 Forlinx Desktop 22.04 and other systems. Depending on the browser version, the available options may differ slightly.

## Detailed Steps

1. Open the browser (the preinstalled Chromium or an installed Google Chrome is recommended) and enter the following address in the address bar:

```text
chrome://flags
```text
Press Enter to open the experimental features page.

2. Search for **WebGL** or **Override**, and set the following three options:

   - **Override software rendering list** (ignore the GPU blocklist) → **Enabled**
   - **WebGL Draft Extensions** → **Enabled**
   - **WebGL 2.0** or **WebGL Developer Extensions** (if present) → **Enabled**

Other options can be adjusted as needed.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-desktop-22-04-enabling-webgl-in-chromium-en/1769656154239_f0c5f5ac_a408_4eeb_a85e_c047d11f13e7.png)

3. After making the changes, click **Relaunch** at the bottom right of the page to restart the browser.

4. Verify that hardware acceleration is active. After restarting, open a new tab and enter:

```text
chrome://gpu
```text
Check that the following items show **Hardware accelerated**:

   - WebGL
   - WebGL2
   - Canvas
   - Compositing / Rasterization

If **Hardware accelerated** is displayed, GPU acceleration has been enabled successfully.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-desktop-22-04-enabling-webgl-in-chromium-en/1769656123516_c644df20_1c36_449b_8ce2_804e6e37b6fa.png)

5. Run a performance test on a standard WebGL benchmark page:

[https://get.webgl.org/](https://get.webgl.org/) — if the rotating cube is displayed normally, WebGL is working.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-desktop-22-04-enabling-webgl-in-chromium-en/1769655977020_bcd02821_7cc7_4304_ba5c_05ec7ff21960.png)

You can also try a stress test: [https://toolwa.com/vsbm/](https://toolwa.com/vsbm/)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-desktop-22-04-enabling-webgl-in-chromium-en/1769656022967_ca5f4fe0_533e_4b61_9634_7c1a4c7487aa.png)

While the test is running, observe GPU utilization:

```text
watch -n 1 "cat /sys/devices/platform/fb000000.gpu/devfreq/fb000000.gpu/load"
```text
Output similar to the following is expected:

```text
100@300000000Hz
```text
This indicates **100%** GPU utilization at a clock locked to 300 MHz (or higher), confirming that rendering has been offloaded to the GPU.
