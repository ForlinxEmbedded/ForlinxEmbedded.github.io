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

![](https://cdn.nlark.com/yuque/0/2024/png/45441153/1732693803015-7718d7f1-15fe-4230-99c6-a0d297967ecd.png)

### 1.2 Software Modifications

Manually apply `0001-OK62xx-gpmc-fpga.patch` from the attachment, regenerate the image and device tree, and replace the original image.

According to the FPGA schematic, determine the I/O pins connected to the GPMC signal lines and modify the pin constraint file, as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/45441153/1732693838079-cdefeb19-4f64-4626-994d-45e9bac57474.png)

In addition, modify the PLL IP and BRAM IP in the HDL file according to the FPGA board actually used. Refer to the `fpga_ram` test source code.

code.

After generating the bitstream file and programming it into the FPGA, you can proceed with the subsequent tests.

### 1.3 Test Method

From the modified device tree file,

![](https://cdn.nlark.com/yuque/0/2024/png/45441153/1732693868349-54f10778-2ffc-4fcc-888b-9c15e6d83d26.png)

we know that the address space controlled by GPMC CS0 starts at `0x02000000` with a base address of `0x50000000`. In the FPGA HDL code,

the GPMC address lines are used as the FPGA memory address lines, so the BRAM on the FPGA board is logically connected to the OK62xx over the GPMC bus.

The base address of the BRAM in the OK62xx address space is `0x50000000`. Thus, the ARM user space can read and write the FPGA BRAM data.

user space to read and write the FPGA BRAM data.

Use the `devmem2` tool on OK62xx to read from and write to the FPGA BRAM. The usage of `devmem2` is as follows:

![](https://cdn.nlark.com/yuque/0/2024/png/45441153/1732693885857-2d877813-26fb-42da-8f0f-144b0975dd39.png)

To read the data at FPGA BRAM addresses 8–15, run the following command:

root@OK62xx:/# devmem2 0x50000008 l

![](https://cdn.nlark.com/yuque/0/2024/png/45441153/1732693902289-de44a651-feb9-4aca-817f-4abf8eddb50f.png)

The contents of BRAM addresses 8–15 are all 0.

Write `0xa` to the 8-byte space at addresses 8–15 as follows:

root@OK62xx:/# devmem2 0x50000008 l 0xaaaaaaaaaaaaaaaa

![](https://cdn.nlark.com/yuque/0/2024/png/45441153/1732693913897-53101ee5-9fe1-4b5c-ba1b-8eed6717f4a4.png)

Read the data at FPGA BRAM addresses 8–15 again, as follows:

![](https://cdn.nlark.com/yuque/0/2024/png/45441153/1732693921574-6f771fe3-70da-47b0-ba21-551df320b247.png)

The data in FPGA BRAM addresses 8–15 are now all `0xa`.
