# Summary of Kernel Driver Compilation Methods

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2024 | V1.0 | Initial release |

## Building the Driver into the Kernel
Create a hello folder in the kernel driver source, add hello.c and Makefile, modify the parent directory /kernel/drivers/Makefile, and perform a full build.

The modifications are as follows:

/hello/Makefile content is as follows:

```makefile
obj-y += hello.o
```

Add the following code to /kernel/drivers/Makefile:

```makefile
obj-y += hello/
```

Once added, run ./build.sh kernel in the SDK directory to compile the corresponding driver into the kernel.

## Building the Driver as a Module
### Method 1:
Create a hello folder under kernel source /drivers, add hello.c and Makefile, modify the parent directory /kernel/drivers/Makefile, and perform a full build.

The modifications are as follows:

/drivers/hello/Makefile content is as follows:

```makefile
obj-m += hello.o
```

Add the following code to /kernel/drivers/Makefile:

```makefile
obj-y += hello/
```

Then run the ./build.sh kernel script to build the kernel; the ko module will be generated in the /drivers/hello directory.

### Method 2:
Create a hello folder in the kernel driver source, add hello.c and Makefile, modify /kernel/drivers/Makefile, edit /kernel/Makefile to add the architecture and cross-compiler, and run make modules.

The modifications are as follows:

/hello/Makefile content is as follows:

```makefile
obj-m += hello.o
```

Add the following code to /kernel/drivers/Makefile:

```makefile
obj-y += hello/
```

Add the following code to /kernel/Makefile:

```makefile
ARCH		?= arm64
CROSS_COMPILE	?= $(srctree)/../prebuilts/gcc/linux-x86/aarch64/gcc-linaro-6.3.1-2017.05-x86_64_aarch64-linux-gnu/bin/aarch64-linux-gnu-
```


Advantage: running make modules only builds modules, shortening build time.

Disadvantage: the driver source must be placed inside the kernel tree, making it less convenient to locate and modify; in addition, make modules will build all source configured as modules.

Possible issues:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/summary-of-kernel-driver-compilation-methods-en/1723682714018_6f8f0272_3273_4c77_9a33_89c822319d68.png)

Solution: specify the architecture and cross-compiler in the top-level kernel Makefile.

### Method 3:
Create a hello folder at any path, add hello.c and Makefile, add the architecture and cross-compiler to /hello/Makefile, and run make in the directory containing hello.c.

Write the following code in /hello/Makefile.

```makefile
KERNELDIR := /home/forlinx/3568-5.10/OK3568_Linux_fs/kernel/
CURRENT_PATH := $(shell pwd)

obj-m := hello.o

build: kernel_modules

kernel_modules:
$(MAKE) -C $(KERNELDIR) M=$(CURRENT_PATH) modules \
ARCH=arm64 \
CROSS_COMPILE=/home/forlinx/3568-5.10/OK3568_Linux_fs/prebuilts/gcc/linux-x86/aarch64/gcc-arm-10.3-2021.07-x86_64-aarch64-none-linux-gnu/bin/aarch64-none-linux-gnu-

clean:
$(MAKE) -C $(KERNELDIR) M=$(CURRENT_PATH) clean
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/summary-of-kernel-driver-compilation-methods-en/1734572969276_15d779ae_e053_4b95_89dd_f2f3db48f0e3.png)

Advantage: simply run make; only the hello.c driver file is built separately.

Possible issues:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/summary-of-kernel-driver-compilation-methods-en/1723682714604_7a98776d_0162_44bd_8600_777b29300b24.png)

Solution: specify the architecture and cross-compiler in the top-level kernel Makefile.

## Appendix: hello.c Driver Test Program
```c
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
