# OK1028A-C Ubuntu 18.04 Compiling Kernel Modules Separately

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx OK1028A-C Ubuntu 18.04 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/11/2022 | V1.0 | Initial Version |

## **1.1 Writing a Hello World Driver**

Create a `hello` folder, create a `helloWorld.c` file inside it, and enter the following content.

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

## **1.2 Writing the Makefile**

```text

export ARCH=arm64
export CROSS_COMPILE=aarch64-linux-gnu-   //set environment variables
obj-m += helloWorld.o   //build the driver as a module
KDIR:=/home/forlinx/work/ls1028/OK1028-linux-fs/build/linux/linux/arm64/LS/output/ //the compiled kernel files are stored in this directory
/*      /home/forlinx/work/ls1028/OK1028-linux-fs/packages/linux/linux      //kernel source path; however, the kernel files used during compilation are not in this directory    */
PWD:=$(shell pwd)       //get the current path
all:
      make -C $(KDIR) M=$(PWD) modules

```

When specifying the include directory, use the path of your own source code; do not copy it verbatim.

After writing, run `make` directly inside the `hello` folder to generate the `helloworld.ko` module.

## **1.3 Verification**

Copy the generated `helloworld.ko` to the development board, load it, and check the result.

```text

root@forlinx:~# rmmod helloworld.ko 
root@forlinx:~# insmod helloworld.ko 
root@forlinx:~# dmesg | grep hello     
[  172.948012] hello world
root@forlinx:~# dmesg | grep goodbye
[  174.251172] goodbye world

```
