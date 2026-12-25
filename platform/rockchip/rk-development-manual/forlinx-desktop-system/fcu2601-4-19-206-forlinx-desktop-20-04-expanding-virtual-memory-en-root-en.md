# FCU2601 4.19.206 Forlinx Desktop 20.04 Expanding virtual memory

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 17/06/2025 | V1.0 | Initial release |

## Overview

This method applies to the FCU2601 Forlinx Desktop 20.04 R3 system.
It creates swap space to expand virtual memory.

## 1. Introduction
On the FCU2601 Forlinx Desktop 20.04 system, the recommended way to build applications is to compile source code directly on the device rather than cross-compiling. When building large Qt applications, compilation has been interrupted due to insufficient memory.

When this happens, use this method to expand virtual memory so large programs can compile successfully.

## 2. Procedure
It is recommended to create an auto-start script so swap space is activated automatically on every boot.

Refer to the following document to create an auto-start script:

[FCU2601 4.19.206 Forlinx Desktop 20.04 Creating an Auto-Start Script](https://forlinx-book.yuque.com/rh74yu/rkword/mxffp6vdy4e41tfg)

The recommended auto-start script content is as follows:

```plain
#!/bin/bash

# Ensure the /swap directory exists (create the directory first whether or not the file exists, to avoid failures in later steps)
mkdir -p /swap/

# Use the file test operator to check whether the swap file exists (recommended)
if [ -f "/swap/swap0" ]; then
    echo "Swap file already exists: /swap/swap0"
else
    echo "Swap file does not exist, creating..."
    # Create a 4 GB empty file (bs=64M, count=64 -> 64M x 64 = 4096M = 4 GB)
    dd if=/dev/zero of=/swap/swap0 bs=64M count=64 status=progress
    # Set permissions (readable and writable by root only, for better security)
    chmod 0600 /swap/swap0
fi

# Format the swap file (whether newly created or not, to ensure the correct format)
mkswap /swap/swap0
```

This method creates a swap file and, via auto-start, formats and activates the swap space on every boot to expand virtual memory.

## 3. Verification
Run the script directly or reboot the system. After the swap file is created and activated, use the following command to check whether virtual memory has been expanded:

```plain
root@FCU2601:~# free -h
```

Virtual memory not expanded:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-expanding-virtual-memory-en-root-en/d31_img001.png)


Virtual memory expanded:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-expanding-virtual-memory-en-root-en/d31_img002.png)


## 4. FAQ
On the first run, the script creates the swap file. Because the file is large, the command line may appear unresponsive while it is being created.

Please wait patiently and do not terminate the program midway; otherwise the swap file may be corrupted or smaller than the configured size.
