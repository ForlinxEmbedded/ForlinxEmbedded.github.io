# OKMX8MP Linux 5.4.70 Porting a Driver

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
| 20/02/2025 | V1.0 | Initial Version |

## Overview

This document describes how to port a driver on the OKMX8MP Linux 5.4.70 system.

**Note: This chapter demonstrates the driver porting process using a simple `hello` driver as an example. Customers who need to port their own driver can follow the same method.**

1. Enter the `drivers` directory of the kernel source and create a directory named `hello`:

```plain
forlinx@ubuntu:~ $ cd /home/forlinx/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers$ mkdir hello
```

2. Enter the `hello` directory and create `hello.c`:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers$ cd hello
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/hello$ vi hello.c
```

Write the following content into `hello.c`:

```plain
#include <linux/init.h>
#include <linux/module.h>
static int hello_init(void)
{
printk(KERN_ALERT "Hello world\n");
return 0;
}
static void hello_exit(void)
{
printk(KERN_ALERT "Goodbye world\n");
}
module_init(hello_init);
module_exit(hello_exit);
MODULE_LICENSE("Dual BSD/GPL");
```

**Meaning of the program:** prints `Hello world` when the driver is loaded with `insmod` and `Goodbye world` when it is unloaded with `rmmod`.

3. Create two files, `Kconfig` and `Makefile`, in this folder.

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/hello$ vi Kconfig
```

Write the following content into `Kconfig`:

```plain
config  HAVE_HELLO
tristate        "hello driver"
    help
        This hello driver is just to show how to develop driver process.

        This driver can also be built as a module. If so, the module will be called .
    default y
#endmenu
```

This means that if `CONFIG_HAVE_HELLO` is enabled in the kernel configuration file, the `hello drivers` menu is shown and the driver is built into the kernel by default:

`y`: build into the kernel

`m`: build as a loadable `.ko` module

`n`: do not build (disabled)

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/hello$ vi Makefile
```

Write the following content into `Makefile`:

```plain
obj-$(CONFIG_HAVE_HELLO)        +=      hello.o
```

Note that the macro name must match the one in `Kconfig`. Add the source filename to be built; because the kernel automatically adds the `CONFIG` prefix, add `CONFIG_` here as well. This means that when `CONFIG_HAVE_HELLO` is enabled, the build rule compiles `hello.c`.

Set permissions on the three added files:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/hello$ chmod 777 hello.c
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/hello$ chmod 777 Kconfig
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/hello$ chmod 777 Makefile
```

4. Edit the top-level `Kconfig` and `Makefile` in `drivers`.

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers/hello$ cd ..
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers$ vi Kconfig
```

Write the following content into `Kconfig`:

```plain
source "drivers/counter/Kconfig"
source "drivers/mxc/Kconfig"
source "drivers/hello/Kconfig"
endmenu
```

This makes the configuration system parse the `Kconfig` under the `hello` folder.

Edit `Makefile`:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers$ vi Makefile
```

Write the following content into `Makefile`:

```plain
obj-$(CONFIG_COUNTER)           += counter/
obj-y                           += mxc/
obj-$(CONFIG_HAVE_HELLO)        +=      hello/
```

This tells the build where to find the source files when `CONFIG_HAVE_HELLO` is enabled. Together with the module `Makefile` in the `hello` folder, this forms a hierarchical Makefile. Do not omit the trailing `/`; add the custom folder name to build this folder into the kernel.

5. Build

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/drivers$ cd ../..
forlinx@ubuntu:~/work/OK8MP-linux-sdk$ . /opt/fsl-imx-xwayland/5.4-zeus/environment-setup-aarch64-poky-linux
forlinx@ubuntu:~/work/OK8MP-linux-sdk$ . environment-setup-aarch64-poky-linux
forlinx@ubuntu:~/work/OK8MP-linux-sdk$ cd OK8MP-linux-kernel
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel$ make modules
scripts/kconfig/conf  --syncconfig Kconfig
drivers/hello/Kconfig:7:warning: ignoring unsupported character '�'
drivers/hello/Kconfig:7:warning: ignoring unsupported character '�'
drivers/hello/Kconfig:7:warning: ignoring unsupported character '�'
drivers/hello/Kconfig:7:warning: ignoring unsupported character '�'
*
* Restart config...
*
*
* Device Drivers
*
Trust the bootloader to initialize Linux's CRNG (RANDOM_TRUST_BOOTLOADER) [N/y/?] n
Platform support for Chrome hardware (transitional) (MFD_CROS_EC) [Y/n/m/?] y
Trusted Execution Environment support (TEE) [Y/n/m/?] y
hello driver (HAVE_HELLO) [Y/n/m/?] (NEW) m
  CALL    scripts/checksyscalls.sh
  CALL    scripts/atomic/check-atomics.sh
  CHK     include/generated/compile.h
  GZIP    kernel/config_data.gz
  CC      kernel/configs.o
  AR      kernel/built-in.a
  CC [M]  drivers/hello/hello.o
  GEN     .version
  CHK     include/generated/compile.h
  UPD     include/generated/compile.h
  CC      init/version.o
  AR      init/built-in.a
  LD      vmlinux.o
  MODPOST vmlinux.o
  MODINFO modules.builtin.modinfo
  LD      .tmp_vmlinux.kallsyms1
  KSYM    .tmp_vmlinux.kallsyms1.o
  LD      .tmp_vmlinux.kallsyms2
  KSYM    .tmp_vmlinux.kallsyms2.o
  LD      vmlinux
  SORTEX  vmlinux
  SYSMAP  System.map
  Building modules, stage 2.
  MODPOST 536 modules
  CC [M]  drivers/hello/hello.mod.o
  LD [M]  drivers/hello/hello.ko
```

After the build completes, the generated driver can be found in `OK8MP-linux-kernel/drivers/hello`:

```plain
forlinx@ubuntu:~/work/OK8MP-linux-sdk/OK8MP-linux-kernel/$ ls drivers/hello
hello.c  hello.ko  hello.mod  hello.mod.c  hello.mod.o  hello.o  Kconfig  Makefile  modules.order
```

6. Copy `hello.ko` to the development board via a USB drive or TF card for verification:

```plain
root@OK8MP:~# cd /run/media/sda1/
root@OK8MP:/run/media/sda1# insmod hello.ko
[  138.679964] Hello world
root@OK8MP:/run/media/sda1# rmmod hello.ko
[  142.022115] Goodbye world
root@OK8MP:/run/media/sda1#
```

The test above shows that the `hello.ko` driver runs properly.
