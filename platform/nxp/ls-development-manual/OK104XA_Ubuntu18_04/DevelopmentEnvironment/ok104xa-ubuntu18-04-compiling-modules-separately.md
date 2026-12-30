# OK104xA Ubuntu 18.04 Compiling Kernel Modules Separately

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx OK104xA-C3 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/06/2023 | V1.0 | Initial Version |

## 1. Overview

When compiling a module according to the LS104x compilation manual, you need to run **flex-builder -i clean-linux** to clear previous build output and then configure the kernel, followed by **flex-builder -c linux -a arm64 -m ls1046ardb** to rebuild the entire kernel, which takes a long time. To avoid this, the following describes a method for compiling a module separately.

## 2. Modification Procedure

## **2.1 Preparations**

Before compiling a module separately, perform a full build using the official Forlinx source code and ensure it succeeds. After the build, the `flexbuild/build/linux/linux/arm64/output` directory is generated; this is the path on which the following files depend.

## **2.2 Writing the Module**

Create a `hello` folder in any path, create a `hello.c` file inside it, and enter the following content.

```text

#include <linux/init.h>
#include <linux/module.h>

static int hello_init(void)
{
printk("hello world");
return 0;
}

static void hello_exit(void)
{
printk("goodbye world");
}

module_init(hello_init);      //entry function 
module_exit(hello_exit);      //exit function

MODULE_LICENSE("GPL");

```

Create a `Makefile` and enter the following content.

```text

export ARCH=arm64
export CROSS_COMPILE=aarch64-linux-gnu-
obj-m += hello.o
KDIR:= /home/forlinx/work/ls1043/ubuntu/OK10xx-linux-fs/flexbuild/build/linux/linux/arm64/output
PWD:=$(shell pwd)
all:
make -C $(KDIR) M=$(PWD) modules

```

When specifying the include directory, use the path of your own source code; do not copy it verbatim.

After writing, run `make` directly inside the `hello` folder to generate `hello.ko`.

Copy the generated `hello.ko` to the development board, load it, and check the result.

```text

root@forlinx:~# rmmod hello.ko 
root@forlinx:~# insmod hello.ko 
root@forlinx:~# dmesg | grep hello     
[  172.948012] hello world
root@forlinx:~# dmesg | grep goodbye
[  174.251172] goodbye world

```
