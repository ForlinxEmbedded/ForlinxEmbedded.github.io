# OK3576 6.1.75 Buildroot Adding a Startup Application to the System Source Code

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/01/2024 | V1.0 | Initial release |

## Overview
This article applies to the OK3576 Buildroot source code. Other platforms can use it as a reference, but the paths will differ slightly.

## Background
Some customers need to deploy their changes into the source code so that later batch flashing and change tracking are easier.

## 1. Modification Method
Before modifying the source code, you can deploy the changes once on the development board and, after the test succeeds, deploy them into the source code. This step is not demonstrated here.

Modification directory: `OK3576_linux_source/buildroot/board/rockchip/rk3576/fs-overlay`

## 2. Adding the rcS File
```text
OK3576_linux_source/buildroot/board/rockchip/rk3576/fs-overlay$ mkdir -p etc/init.d/
OK3576_linux_source/buildroot/board/rockchip/rk3576/fs-overlay$ cd etc/init.d/
OK3576_linux_source/buildroot/board/rockchip/rk3576/fs-overlay/etc/init.d$ vi rcS

# File contents:
#!/bin/sh

DIR_INIT=${1:-/etc/init.d}

# Start all init scripts in /etc/init.d
# executing them in numerical order.
#
for i in ${DIR_INIT}/S??* ;do

     # Ignore dangling symlinks (if any).
     [ ! -f "$i" ] && continue

     case "$i" in
        *.sh)
            # Source shell script for speed.
            (
                trap - INT QUIT TSTP
                set start
                . $i
            )
            ;;
        *)
            # No sh extension, so fork subprocess.
            $i start
            ;;
    esac
done

/root/forlinx.sh &

OK3576_linux_source/buildroot/board/rockchip/rk3576/fs-overlay/etc/init.d$ chmod 755 rcS
OK3576_linux_source/buildroot/board/rockchip/rk3576/fs-overlay$ mkdir root/
OK3576_linux_source/buildroot/board/rockchip/rk3576/fs-overlay$ cd root/
OK3576_linux_source/buildroot/board/rockchip/rk3576/fs-overlay/root$ vi forlinx.sh

# File contents:
#!/bin/bash

echo "`date`:forlinx test" > /root/test.txt

OK3576_linux_source/buildroot/board/rockchip/rk3576/fs-overlay/root$ chmod +x forlinx.sh
```

## 3. Building the Buildroot Source Code
```text
OK3576_linux_source$ ./build.sh
```

The image is located at `OK3576_linux_source/ockdev/update.img`.

## 4. Flashing
Refer to the flashing chapter of the user manual for the flashing procedure.

## 5. Checking the Result
```text
root@ok3576-buildroot:/# cd root/
root@ok3576-buildroot:/root# ls
forlinx.sh  test.txt
root@ok3576-buildroot:/root# cat test.txt
Thu Jan  1 00:00:04 UTC 1970:forlinx test
```
