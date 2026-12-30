# OK1043A Ubuntu 18.04 Compiling a Driver Module with menuconfig

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx **LS1043 and LS1046** platforms. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/05/2022 | V1.0 | Initial Version |

## 1. Overview

Customers need to add custom modules during LS104x development. This document uses OK1043A-C3 as an example.

Source module path: `OK10xx-linux-fs/flexbuild/packages/linux/OK10xx-linux-kernel/drivers`

Generated module path: `OK10xx-linux-fs/flexbuild/build/linux/linux/arm64/output/drivers`

Generated `.config` path: `OK10xx-linux-fs/flexbuild/build/linux/linux/arm64/output/.config`

## 2. Modification Procedure

## **2.1 Creating the hello Configuration Files**

Step 1: Create a `hello` folder in the source tree:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild/packages/linux/OK10xx-linux-kernel/drivers$ 
sudo mkdir hello

```

Step 2: Add a `hello.c` file in the `hello` folder with the following content:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild/packages/linux/OK10xx-linux-kernel/drivers/hello$ 
sudo vi hello.c

```

```text

#include <linux/init.h>
#include <linux/module.h>
MODULE_LICENSE("Dual BSD/GPL");
static int hello_init(void)
{
printk(KERN_ALERT "Hello World enter\n");
return 0;
}
static void hello_exit(void)
{
printk(KERN_ALERT "Hello World exit\n");
}
module_init(hello_init);
module_exit(hello_exit);
MODULE_DESCRIPTION("A Sample Hello World Module");
MODULE_ALIAS("A Sample module");

```

Step 3: Create a `Makefile` in the `hello` folder with the following content:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild/packages/linux/OK10xx-linux-kernel/drivers/hello$ 
sudo vi Makefile

```

```text

obj-$(CONFIG_HELLO) += hello.o

```

Step 4: Create a `Kconfig` file in the `hello` folder with the following content:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild/packages/linux/OK10xx-linux-kernel/drivers/hello$
sudo vi Kconfig

```

```text

menu "ADD_SUB"

config HELLO
	tristate "hello module test"
	help
	  Say Y here if you want to use a Winchiphead CH341 single port
	  USB to serial adapter.

	  To compile this driver as a module, choose M here: the
	  module will be called ch341.
	default y
endmenu

```

+ `menu`: used to generate a menu header, while `endmenu` marks the end of the menu; here it generates an "ADD_SUB" menu.
+ `config`: followed by a keyword such as `HELLO`. If `HELLO` is enabled, `CONFIG_HELLO` is generated in `.config`
+ `tristate`: specifies the type of the variable "hello module test".

This variable has three configuration options: - `y`: built into the kernel - `m`: built as a `.ko` module - `n`: not built (disabled).

+ `help`: help text.
+ `default`: the default value of "hello module test" when not configured.

Step 5: Add the following line at the end of the parent directory's `Makefile`:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild/packages/linux/OK10xx-linux-kernel/drivers$
sudo vi Makefile

```

```text

obj-$(CONFIG_HELLO)+=hello/

```

Step 6: Add the following to the parent directory's `Kconfig` file:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild/packages/linux/OK10xx-linux-kernel/drivers$
sudo vi Kconfig

```

```text

source "drivers/hello/Kconfig"

```

## **2.2 Compiling Separately as a Module**

Before compiling separately, set environment variables and clean previously built files:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ sudo source setup.env
forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ sudo flex-builder -i clean-linux

```

Configure the kernel and open menuconfig:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ sudo flex-builder -c linux:custom -m ls1043ardb -a arm64

```

Modify the menuconfig configuration:

```text

Device Drivers  ---> 
	ADD_SUB  --->
		<M> hello module test

```

Note: `[*]` built into the kernel; `[M]` module

After saving and exiting, the printed information is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/DevelopmentEnvironment/ok1043a-ubuntu18-04-compiling-driver-with-menuconfig/1721981457279_b7f46d2f_011e_4af3_aacb_e0821d0ffe5c.png)

The generated configuration file is `build/linux/linux/arm64/output/.config`. You can overwrite `packages/linux/linux/arch/arm64/configs/ls1043_defconfig` with the modified file.

Command to compile the kernel separately:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ sudo flex-builder -c linux -a arm64 -m ls1043ardb ls1043ardb

```

Copy `hello.ko` from `OK10xx-linux-fs/flexbuild/build/linux/linux/arm64/output/drivers/hello` to the development board for verification.

```text

root@localhost:~# cp /run/media/sda1/hello.ko ./
root@localhost:~# ls
DI  hello.ko  Net_Tools
root@localhost:~# insmod hello.ko          //load the hello.ko module
[   86.464548] Hello World enter
root@localhost:~# rmmod hello.ko          //unload the hello.ko module
[  101.807584] Hello World exit

```

## **2.3 Compiling Separately into the Kernel**

Before compiling separately, set environment variables and clean previously built files:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ sudo source setup.env
forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ sudo flex-builder -i clean-linux

```

Configure the kernel and open menuconfig:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ sudo flex-builder -c linux:custom -m ls1043ardb -a arm64

```

Modify the menuconfig configuration:

```text

Device Drivers  ---> 
	ADD_SUB  --->
		<*> hello module test

```

After saving, compile the kernel separately:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ sudo flex-builder -c linux -a arm64 -m ls1043ardb ls1043ardb

```

Copy the compiled kernel and device tree files to the `build/images` directory:

```text

forlinx@ubuntu:~/work/OK10xx-linux-fs/flexbuild$ sudo flex-builder -i genboot -m ls1043ardb

```

Replace the contents of the `boot` folder in `OK10xx-linux-fs/flexbuild/build/images` on the flashing card, then flash.

Check whether the module is loaded with the following command:

```text

root@localhost:~# dmesg | grep Hell*
[    3.640919] Hello World enter

```

The `dmesg` output shows that the Hello module has been loaded into the kernel successfully.
