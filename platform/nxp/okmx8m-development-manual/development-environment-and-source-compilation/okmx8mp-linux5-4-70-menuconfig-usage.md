# OKMX8MP Linux 5.4.70 Using menuconfig

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to open the menuconfig interface and use menuconfig to configure and build a specified driver on the OKMX8MP Linux 5.4.70 system.

## 1.1 Installing menuconfig

**Note: Some users prefer the graphical configuration interface (menuconfig), but the development environment provided by Forlinx lacks the required libraries and cannot run menuconfig directly. Use the following method.**

1. Install the libraries required by menuconfig:

```plain
forlinx@ubuntu:~$ cd /opt/fsl-imx-xwayland/5.4-zeus/sysroots/aarch64-poky-linux/usr/lib/pkgconfig/
forlinx@ubuntu:/opt/fsl-imx-xwayland/5.4-zeus/sysroots/aarch64-poky-linux/usr/lib/pkgconfig$ sudo rm -rf ncurses*.pc
forlinx@ubuntu:/opt/fsl-imx-xwayland/5.4-zeus/sysroots/aarch64-poky-linux/usr/lib/pkgconfig$ sudo apt-get install libncurses5-devcd
forlinx@ubuntu:/opt/fsl-imx-xwayland/5.4-zeus/sysroots/aarch64-poky-linux/usr/lib/pkgconfig$ sudo apt-get install libncurses*
```

2. Enter the kernel source directory and set up the environment variables:

```plain
forlinx@ubuntu:~$ cd home/forlinx/work/OK8MP-linux-sdk
forlinx@ubuntu:~/work/OK8MP-linux-sdk$ . /opt/fsl-imx-xwayland/5.4-zeus/environment-setup-a\arch64-poky-linux
forlinx@ubuntu:~/work/OK8MP-linux-sdk$ . environment-setup-aarch64-poky-linux
```

3. Enter the `OK8MP-linux-kernel` directory and run `make menuconfig`:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk$ cd OK8MP-linux-kernel
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ make menuconfig
scripts/kconfig/mconf  Kconfig
drivers/hello/Kconfig:7:warning: ignoring unsupported character '�'
drivers/hello/Kconfig:7:warning: ignoring unsupported character '�'
drivers/hello/Kconfig:7:warning: ignoring unsupported character '�'
drivers/hello/Kconfig:7:warning: ignoring unsupported character '�'

*** End of the configuration.
*** Execute 'make' to start the build or try 'make help'.
```

The menuconfig interface will now open, as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719393580974-9f181f96-ad81-429a-8cd1-c465f76a7b83.png)

If you still get the error shown below after following the steps above:

`scripts/Makefile.host:9: recipe for target 'scripts/kconfig/lexer.lex.c' failed`

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719393581256-e8a8670e-5e0c-4167-bae5-f156ef30b965.png)

Try installing:

```plain
forlinx@ubuntu:~$ sudo apt-get install bison
forlinx@ubuntu:~$ sudo apt-get install flex
```

## 1.2 Using menuconfig

**Notes:**

+ **The options shown in the graphical interface opened by `make menuconfig` are generated from the `.config` file. We generally recommend modifying the `defconfig` file, because our build uses `defconfig` to overwrite `.config`.**
+ **Experienced menuconfig users can simply follow their usual workflow.**
+ **If changes made in menuconfig do not take effect, modify `defconfig` as described below.**
+ **Options set in `defconfig` are displayed in `make menuconfig`.**

Take `IIO callback buffer used for push in-kernel interfaces` as an example:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719393581482-7f9e3d31-26a3-4b28-a5bc-83eec757b531.png)

+ **Method 1:**
1. First search for the keyword to locate the source of this description:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ grep "IIO callback buffer used for push in-kernel interfaces" ./ -nr
./drivers/iio/buffer/Kconfig:8:	tristate "IIO callback buffer used for push in-kernel interfaces"
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$
```

2. Open the `Kconfig` file found by the search and check the corresponding configuration:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ vi drivers/iio/buffer/Kconfig
```

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719393581642-788421f0-e740-4055-83b9-8f15e171ab32.png)

You can see that the corresponding option is `IIO_BUFFER_CB`. Add this option to `defconfig` to complete the configuration.

+ Configuration file path: `OK8MP-linux-sdk/OK8MP-linux-kernel/arch/arm64/configs/OK8MP-C_defconfig`

+ **Method 2:**
1. Save the `.config` before `make menuconfig` and the `.config` after selecting the item above in `make menuconfig`, then compare them. The following line is added:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719393581816-8bec57fd-5105-4597-aa91-dd83f1d79a6a.png)

2. Open `defconfig` and manually add the configuration:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ vi arch/arm64/configs/defconfig
```

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719393582033-107f6c31-391b-474f-9239-abb690f7b8e7.png)

Checking `defconfig` shows that neither `CONFIG_IIO_BUFFER` nor `CONFIG_IIO_BUFFER_CB` is currently present, so both lines must be added manually.

3. Save and build the driver:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ make modules
  CALL    scripts/checksyscalls.sh
  CALL    scripts/atomic/check-atomics.sh
[…]
CC [M]  drivers/iio/buffer/industrialio-buffer-cb.o
[…]
  SYSMAP  System.map
  Building modules, stage 2.
  MODPOST 537 modules
  CC [M]  drivers/iio/buffer/industrialio-buffer-cb.mod.o
  LD [M]  drivers/iio/buffer/industrialio-buffer-cb.ko
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$
```

After the build completes, the corresponding driver files are generated:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719393582278-9822b7a9-d009-4fe7-b026-784afa51ff63.png)
