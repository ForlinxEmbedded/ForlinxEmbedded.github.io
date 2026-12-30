# OKA40i Kernel Configuration Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/03/2021 | V1.0 | Initial Version |
| 21/08/2023 | V1.1 | Added an introduction to adding and porting drivers. |
| 21/11/2024 | V1.2 | Added an introduction to changing the print message level. |

## Overview

This document introduces how to configure the kernel on the OKA40i-C development board; users can refer to it for operation.

## I. Adding and Porting Drivers

First, obtain the driver source code and place it under the kernel driver source path. Some driver sources are simple with only one `.c` file, while others are more complex with multiple files.

For example, the MCP2515 SPI-to-CAN driver is a single `mcp251x.c` file, whereas the GT9xx capacitive touch driver consists of multiple files in the `gt9xxnew` folder.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372231562-5b8c42e2-6b3b-4d3e-aa95-e7054004462d.png)

Most Linux drivers are generic and can be used directly. After placing the driver in the source path, it must be configured before it can be compiled. For a single-file driver such as `mcp251x.c`, edit `Kconfig` and `Makefile` in that directory directly. For drivers such as GT9xx, the manufacturer provides `Kconfig` and `Makefile` inside the folder, which usually work as-is; we mainly modify `Kconfig` and `Makefile` in the parent directory.

## 1. First, Let's Look at the Kconfig File.

Kconfig is used to configure the kernel: it is the source of the various configuration interfaces. The kernel configuration tool reads each Kconfig file, generates the configuration interface for developers to configure the kernel, and finally produces the `.config` file.

Take `linux-3.10/drivers/input/touchscreen/gt9xxnew/Kconfig` as an example to understand common Kconfig entries.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372231809-b3f4f194-7c25-4130-8cc8-f21d6f1b8347.png)

⚫ Add a configuration macro in Kconfig. `config`: keyword indicating the start of a configuration option, followed by the option name `TOUCHSCREEN_GT9XXNEW_TS` (the `CONFIG_` prefix is omitted).

⚫ Select the CONFIG macro variable type

`tristate`: the macro can be set to `y` (built into kernel), `m` (built as module), or `n` (not built).

`bool`: the macro can only be `y` or `n`, not `m`.

The string `"gt9xxnew touchscreen driver"` is the prompt message.

⚫ Select dependencies

`depends on`: dependency (optional). `depends on XXX` means the current macro can be set only if `CONFIG_XXX` is enabled. It can also depend on a macro being disabled. (Note: dependency parameters are effective only for `bool` or `tristate` config symbols.)

`select`: reverse dependency (optional), the opposite of `depends on`. `select XXX` means if the current macro is `y` or `m`, `XXX` is automatically set to `y` or `m`. (Note: effective only for `bool` or `tristate`.)

⚫ `default`: default build state (optional), e.g. `default m` (built as module by default).

⚫ `help`: help text (optional), informational only.

This shows how to write Kconfig content. How does the kernel configuration tool know this Kconfig file exists? Look at the parent directory's `linux-3.10/drivers/input/touchscreen/Kconfig`; at the end you can see it uses `source` to include lower-level Kconfig files. Kconfig files reference one another level by level through `source`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372232019-e0b00030-6c13-4f2c-bb33-b647bdc8cf2d.png)

From this, we basically know what content to add to Kconfig when adding a driver.

## 2. Next, Let's Look at the Makefile File.

The Makefile defines a set of rules specifying the compilation process.

For drivers like GT9xx, the manufacturer has already written the Makefile and we can use the default rules. `mcp251x.c` must be added manually; what does that rule look like?

In `linux-3.10/drivers/net/can/Makefile` (the MCP2515 driver path), we added the line `obj-$(CONFIG_CAN_MCP251X) += mcp251x.o`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372232226-46e112c9-fe91-4f2c-88fe-b2f94873c9d8.png)

`obj-$(CONFIG_CAN_MCP251X)` refers to the macro `CONFIG_CAN_MCP251X`, formed by adding the `CONFIG_` prefix to the Kconfig config symbol. The kernel configuration tool adds that prefix to Kconfig symbols and generates `.config`; during compilation, the build method specified in `.config` is used.

Sometimes it is also written as `obj-y += mcp251x.o` or `obj-m += mcp251x.o`, which ignores `.config` and builds directly into the kernel or as a module.

Like Kconfig, Makefiles must also be linked together: in the parent Makefile you can find `obj-$(CONFIG_CAN) += can/`, and in the GT9xx parent Makefile `obj-$(CONFIG_INPUT_TOUCHSCREEN) += gt9xxnew/`. In this way, Makefile builds drivers in subdirectories after handling the current directory.

## 3. Configuring with the Kernel Configuration Tool

Based on the above, configure and add the driver in Kconfig and Makefile. Then run `make sun8iw11p1smp_oka40i_c_defconfig` and `make menuconfig ARCH=arm` in `linux-3.10` to open the graphical configuration interface. Help text at the top explains selection, exit, and search operations.

Search for the driver you want to configure by pressing `/` and entering `can_mcp251x` (case-insensitive) to find the current `CAN_MCP251X` setting.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372232492-e1bd4be3-21c4-400f-88c2-008e85944c9c.png)

Press Esc to exit search, then follow the prompts to select Networking support > CAN bus subsystem support > CAN Device Drivers to see `<*> Microchip MCP251x SPI CAN controllers`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719373771744-2abb756a-da6e-47da-983f-5397ecdf3d0e.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719373814172-181cf9b0-516e-4136-8308-2c3515bedce5.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719373955297-7944df4b-e5e6-4b38-8a84-73fce970107a.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372233492-0c2e58ae-f5fa-48a1-9a7b-3875627534fe.png)

Alternatively, without exiting search, press 1 based on the search result to enter the CAN bus subsystem support screen, enable CAN bus subsystem support, and return to the search screen.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372233692-447c5557-97ae-4aaa-9358-b92a0e5b95b3.png)

Press 1 again to select the build mode for Microchip MCP251x SPI CAN controllers.

Choose `*` (built into kernel), `M` (built as module), or leave empty (not built) as needed. After selection, press Esc to save and exit; the configuration is saved to `linux-3.10/.config`.

Compile the source code; the driver is built into the kernel or as a module according to the configuration.

## II. Trimming Drivers

Once you understand adding and porting drivers, trimming drivers becomes easy.

The relevant files are `linux-3.10/.config`, Makefile, Kconfig, and the kernel driver configuration file `linux-3.10/arch/arm/configs/sun8iw11p1smp_oka40i_c_defconfig`.

## Method 1: Directly Modifying the Configuration File

1. First locate the network driver files; check the Software Manual to find the driver location in the kernel.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372233910-de41c84c-e259-44cc-9450-8fa1268cfdc1.png)

2. View the Makefile in the driver's folder to find the kernel configuration macros used by the driver.

As shown in the figure, the two macros for the Ethernet port are `CONFIG_SUN4I_EMAC` and `CONFIG_SUNXI_GMAC`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372234155-480894e8-5f53-4d02-8510-941fa9c8abca.png)

3. Generate the `.config` file.

Copy `linux-3.10/arch/arm/configs/sun8iw11p1smp_oka40i_c_defconfig` to `linux-3.10` and rename it to `.config`, or run `make sun8iw11p1smp_oka40i_c_defconfig`. If the source has already been compiled, no action is needed.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372234362-3e2853fb-b11e-4f17-9243-6cdb9079f582.png)

4. Directly edit `.config` to change the two macros required for building the network driver as follows:

Open `.config`, find `CONFIG_SUN4I_EMAC` and `CONFIG_SUNXI_GMAC`, comment them out and leave them unset, as shown in the figure.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372234585-4a9bcd2d-a7e9-4e25-acee-315bca97eebc.png)

5. Save and exit, then compile the kernel, package the image, and flash it.

Check whether an `eth0` node exists under `/sys/class/net` on the board; if not, the network driver was trimmed successfully.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372234807-8b3749a6-ed9a-4e14-b452-be128e10a3af.png)

## Method 2: Modifying with the Kernel Configuration Tool

1. Open the kernel configuration tool and find the driver configuration.

In `linux-3.10/`, run `make sun8iw11p1smp_oka40i_c_defconfig` and `make menuconfig ARCH=arm` to open the kernel configuration tool with a graphical interface.

Search for `SUNXI_EMAC`; location is as follows:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372235105-166a0936-ad1f-43b9-b72a-6adf10da73ee.png)

Search for `SUNXI_GMAC`; location is as follows:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372235351-c6d87578-931e-4fd4-a2a1-3f67602b9a6a.png)

2. Deselect the two build options below.

These two options are the build switches for the EMAC and GMAC drivers. Use the spacebar to deselect them: `*` means built into kernel, `M` means built as module, and empty means not built.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372235561-d6dcdbaa-1d34-4039-a086-be20964c184c.png)

3. Press ESC to save and exit the menu, which updates `.config`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372235837-04c36626-1297-42fc-b0b5-8f704560144f.png)

Open `.config` to see that the two build options are now commented out.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372236096-7b2110e3-aebc-41da-9bdf-865395ff71cc.png)

4. Compile the kernel, package the image, and flash it.

Check whether an `eth0` node exists under `/sys/class/net` on the board; if not, the network driver was trimmed successfully.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719372236399-3cb2d492-311a-4c9c-8d7e-2e55c59e7636.png)

Of course, after trimming a driver it is best to also remove the NIC configuration from the kernel device tree and configuration files to avoid error messages.

## III. Changing the Printk Log Level

In the factory A40i image, the print log level defaults to the lowest value 0, which affects obtaining key debug information during development. You can change the log level using either of the following two methods.

## Method 1: Configuring in U-Boot

Enter the U-Boot command line at device startup. After entering the display selection menu, press `0` to enter the command line, then configure as follows.

```text
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
3:select touchscreen
---------------------------------------------
##
0
##
sunxi#env print loglevel
loglevel=0
sunxi#env set loglevel 8
sunxi#env print loglevel
loglevel=8
sunxi#env save
Saving Environment to SUNXI...
saveenv storage_type = 2
```

After modification, reboot the device; debug messages are now printed to the debug terminal.

## Method 2: Configuring in the Source Code

Modify the default environment variables in `tools/pack/chips/sun8iw11p1/configs/default/env.cfg` and change `loglevel` to `8`.

```text
#kernel command arguments
...
init=/init
loglevel=8
cma=60M
...
```
