# OK62xx-C GPMC Usage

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

## 1. Reading and Writing FPGA RAM over the GPMC Bus

### 1.1 Hardware Connection

The FPGA used in this test is the Xilinx XC7A100T. Connect the I/O port of the XC7A100T base board to the GPMC signal lines of the OK62xx base board P34 connector using jumper wires,

and connect the GND of the FPGA test board to the GND of the OK62xx base board P34 connector.

Note: the FPGA must NOT be powered from the OK62xx base board P34 connector!

The connection is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpmc-usage/1732693803015_7718d7f1_15fe_4230_99c6_a0d297967ecd.png)

### 1.2 Software Modifications

Manually apply `0001-OK62xx-gpmc-fpga.patch` from the attachment, regenerate the image and device tree, and replace the original image.

According to the FPGA schematic, determine the I/O pins connected to the GPMC signal lines and modify the pin constraint file, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpmc-usage/1732693838079_cdefeb19_4f64_4626_994d_45e9bac57474.png)

In addition, modify the PLL IP and BRAM IP in the HDL file according to the FPGA board actually used. Refer to the `fpga_ram` test source code.

code.

After generating the bitstream file and programming it into the FPGA, you can proceed with the subsequent tests.

### 1.3 Test Method

From the modified device tree file,

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpmc-usage/1732693868349_54f10778_2ffc_4fcc_888b_9c15e6d83d26.png)

we know that the address space controlled by GPMC CS0 starts at `0x02000000` with a base address of `0x50000000`. In the FPGA HDL code,

the GPMC address lines are used as the FPGA memory address lines, so the BRAM on the FPGA board is logically connected to the OK62xx over the GPMC bus.

The base address of the BRAM in the OK62xx address space is `0x50000000`. Thus, the ARM user space can read and write the FPGA BRAM data.

user space to read and write the FPGA BRAM data.

Use the `devmem2` tool on OK62xx to read from and write to the FPGA BRAM. The usage of `devmem2` is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpmc-usage/1732693885857_2d877813_26fb_42da_8f0f_144b0975dd39.png)

To read the data at FPGA BRAM addresses 8–15, run the following command:

root@OK62xx:/# devmem2 0x50000008 l

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpmc-usage/1732693902289_de44a651_feb9_4aca_817f_4abf8eddb50f.png)

The contents of BRAM addresses 8–15 are all 0.

Write `0xa` to the 8-byte space at addresses 8–15 as follows:

root@OK62xx:/# devmem2 0x50000008 l 0xaaaaaaaaaaaaaaaa

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpmc-usage/1732693913897_53101ee5_9fe1_4b5c_ba1b_8eed6717f4a4.png)

Read the data at FPGA BRAM addresses 8–15 again, as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-gpmc-usage/1732693921574_6f771fe3_70da_47b0_ba21_551df320b247.png)

The data in FPGA BRAM addresses 8–15 are now all `0xa`.
