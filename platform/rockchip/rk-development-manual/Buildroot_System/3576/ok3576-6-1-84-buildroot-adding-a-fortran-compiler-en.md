# OK3576 6.1.84 Buildroot Adding a Fortran Compiler

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/08/2025 | V1.0 | Initial release |

## Overview
This document describes how to add a Fortran compiler to the OK3576 6.1.84 Buildroot system.

Note: perform a full build of the source code before modifying Buildroot.

## 1. Buildroot Configuration
1. Enter the `3576/OK3576-linux-source/` directory and run `./build.sh bconfig` to open the graphical configuration interface.

2. In the configuration interface, press `/` and search for `fortran`, then press `1`.

   ![Searching for fortran](https://cdn.nlark.com/yuque/0/2025/png/45535139/1755825340914-3a3264f1-f691-497d-866d-0fded1170827.png)![Search result](https://cdn.nlark.com/yuque/0/2025/png/45535139/1755825394102-ccf1f663-f6f4-4057-a2d9-9ed023c2eed5.png)

3. Press `Y` to select `enable fortran support`, then save.

   ![Enabling Fortran support](https://cdn.nlark.com/yuque/0/2025/png/45535139/1755825413229-5f7c6984-656a-471f-aacd-99c83c65963c.png)

   Press Enter to confirm.

   ![Confirmation](https://cdn.nlark.com/yuque/0/2025/png/45535139/1755825444960-c2ffcf8e-ec34-47d6-8efa-f66cfb7e38ef.png)

   Press Enter to confirm again.

   ![Second confirmation](https://cdn.nlark.com/yuque/0/2025/png/45535139/1755825463763-c065fd28-e2cc-46c0-a730-8814c2078b4d.png)

   Press `Esc` repeatedly to exit the configuration interface.

4. Return to the `/3576/OK3576-linux-source` directory and run `./build.sh buildroot` to build the filesystem.

After the build, check whether `aarch64-linux-gfortran` exists in:

```text
OK3576-linux-source/buildroot/output/rockchip_ok3576/host/bin
```

![Checking for aarch64-linux-gfortran](https://cdn.nlark.com/yuque/0/2025/png/45535139/1755825640658-5e742478-2c31-4997-84a9-5ec0b8b205d0.png)

## 2. Troubleshooting

### aarch64-linux-gfortran Is Not Generated
In:

```text
3576/OK3576-linux-source/buildroot/output/rockchip_ok3576/build
```

delete `host-gcc-final-12.4.0`, then rebuild Buildroot.

![Deleting host-gcc-final-12.4.0](https://cdn.nlark.com/yuque/0/2025/png/45535139/1755825751302-6cbbe275-ad8f-4acc-9a3b-560ba1f95a62.png)

The final generated compiler is `aarch64-linux-gfortran`.
