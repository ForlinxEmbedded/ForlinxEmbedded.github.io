# OK3576 Ubuntu 24.04 Chromium GPU Graphics Rendering

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 15/06/2026 | V1.0 | Initial release |


## Overview

The built-in Chromium browser on OK3576 Ubuntu 24.04 fails to launch properly and cannot use the GPU for graphics rendering. Applies to both R1 and R2 source code. Firefox is not currently supported.

## Procedure

Attachment: [libjpeg.so.62.3.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/60079601/1781484070572-1f6afae9-a2ea-4372-90d5-b7fc3cabd444.rar)

1. Flash the Ubuntu 24.04 image and connect to the network, then copy `libjpeg.so.62.3.0` to the board and run the following four commands in the serial terminal as `root`.
2. Adjust the source path according to where you placed the file; the remaining commands can be copied and pasted directly:

```text
cp /data/libjpeg.so.62.3.0 /usr/lib/aarch64-linux-gnu/
```text
3.

```text
ln -s /usr/lib/aarch64-linux-gnu/libjpeg.so.62.3.0 /usr/lib/aarch64-linux-gnu/libjpeg.so.62
```text
4.

```text
usermod -aG video forlinx
```text
5.

```text
usermod -aG render forlinx
```text
6. **Reboot the development board!**

7. Open the built-in Chromium Browser. If prompted for an account and password, enter `forlinx` / `forlinx`.

![Chromium browser prompt](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-ubuntu-24-04-chromium-gpu-graphics-rendering-en/1781484017539_5b5c3eca_36f7_40cf_825e_5eeee63b83a5.png)

Test URLs:

```text
https://webglsamples.org/aquarium/aquarium.html
```text
```text
https://toolwa.com/vsbm/
```text
Check GPU utilization:

```text
watch -n 1 "cat /sys/devices/platform/27800000.gpu/devfreq/27800000.gpu/load"
```text
## Results

![GPU rendering test result 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-ubuntu-24-04-chromium-gpu-graphics-rendering-en/1781484177397_fcd0430c_6421_4abc_81d8_1d1b5abd1f73.png)

![GPU rendering test result 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-ubuntu-24-04-chromium-gpu-graphics-rendering-en/1781484180128_9f86427c_b020_46de_a5ce_4119267166c6.png)

The display is smooth and the GPU is used normally.
