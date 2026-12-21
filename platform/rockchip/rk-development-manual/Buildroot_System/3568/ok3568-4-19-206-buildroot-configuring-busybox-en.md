# OK3568 4.19.206 Buildroot Configuring BusyBox

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Configuring BusyBox
This example shows how to add the `-z` option to the `tar` command.

1. Change to `OK3568-linux-source/buildroot/output/OK3568/` and run `make busybox-menuconfig`. Select the two options shown below.

   ![BusyBox option 1](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719647369109-aefdeff1-c48a-4707-a8a2-de98b1f89c32.png)
   ![BusyBox option 2](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719647369314-6473f9fc-f460-4c6c-b477-68c253f2585f.png)

2. Run `./build.sh buildroot`.

3. Copy `/OK3568-linux-source/buildroot/output/OK3568/build/busybox-1.27.2/busybox` to the `/bin` directory on the development board, replacing the existing `busybox` file.

4. Run `chmod +x /bin/busybox` to add execute permission.

Before replacement:

![Before replacement](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719647369530-26c7ad08-9556-4a43-b9bc-bb5b696f2965.png)

After replacement:

![After replacement](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719647369702-65b6d87e-209e-432a-92aa-e93a261d0f72.png)
