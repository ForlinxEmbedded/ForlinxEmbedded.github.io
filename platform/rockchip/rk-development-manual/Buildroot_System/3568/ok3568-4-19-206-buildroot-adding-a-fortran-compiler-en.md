# OK3568 4.19.206 Buildroot Adding a Fortran Compiler

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2024 | V1.0 | Initial release |

## Adding Fortran Compilers

**I. Buildroot Configuration**

1. Open the graphical configuration interface by going to/3568/OK3568-linux-source/buildroot/output/OK3568;

2. After entering the graphical configuration interface, enter/search fortran and press 1 on the keyboard.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Adding_Fortran_Compilers/1722820748129_bd297689_dd0e_4756_b5a7_1bf011f099b3.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Adding_Fortran_Compilers/1722820782207_5a4d1f6a_9125_433c_99f5_ab18ade011b0.png)

3. Press Y to select the enable fortran support and save it.

4. Go back to the/3568/OK3568-linux-source path to compile the file system. Select n when compiling.

Go after compiling.

```text
/home/forlinx/3568/OK3568-linux-source/buildroot/output/OK3568/host/bin
```

Check for aarch64-linux-gfortran under the path.

**II. Possible Problems**

The aarch64-linux-gfortran is not generated.

```text
/home/forlinx/3568/OK3568-linux-source/buildroot/output/OK3568/build
```

Delete host-gcc-final-9.3.0 in the path.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Adding_Fortran_Compilers/1722820798304_ebb622d7_e554_43da_becb_4613c7c57588.png)

Recompile buildroot.

The final generated compiler is:

aarch64-linux-gfortran
