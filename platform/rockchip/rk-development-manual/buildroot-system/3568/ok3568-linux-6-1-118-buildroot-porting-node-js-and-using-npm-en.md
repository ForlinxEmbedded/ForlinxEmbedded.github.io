# OK3568 Linux 6.1.118 Buildroot Porting Node.js and Using npm

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 16/12/2026 | V1.0 | Initial release |

## 1. Overview
This document describes how to enable Node.js and npm in the OK3568 Linux 6.1 Buildroot source tree, rebuild and package the filesystem, and flash it to the development board so that the board has the native `node` runtime and `npm` package manager. It also describes how to use npm on the board.

## 2. Enabling Node.js and npm

### 2.1 Using menuconfig
Run the following command in the SDK source directory to open the Buildroot configuration interface:

![Buildroot configuration interface](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-porting-node-js-and-using-npm-en/1797397929712_c6cd4c75_8c10_4a73_b74c_f8fbeeaf754b.png)

Enable the Node.js and npm options in the configuration menu.

## 3. Building

### 3.1 Building the Node.js Package

```text
forlinx@ubuntu:~/OK3568-linux-source/buildroot$ make O=output/rockchip_ok3568-c nodejs
```

After the build completes, the artifacts are automatically installed in the Buildroot target directory:

```text
forlinx@ubuntu:~/OK3568-linux-source/buildroot$ ls -lh output/rockchip_ok3568-c/target/usr/bin/node
-rwxr-xr-x 1 forlinx forlinx 48M target/usr/bin/node
forlinx@ubuntu:~/OK3568-linux-source/buildroot$ ls output/rockchip_ok3568-c/target/usr/bin/npm -la
lrwxrwxrwx 1 forlinx forlinx 38 target/usr/bin/npm -> ../lib/node_modules/npm/bin/npm-cli.js
```

![Node.js build result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-porting-node-js-and-using-npm-en/1797398100364_07c0bede_75e1_4752_852a_8f9b7c99d89d.png)

### 3.2 Possible Build Error
The `configure.py` script of Node.js requires host Python 3 with `bz2` support. If the host Python 3 in the `output` directory was built with an older configuration (without `BR2_PACKAGE_HOST_PYTHON3_BZIP2`), the configure stage fails:

```text
ModuleNotFoundError: No module named '_bz2'
make[1]: *** [.../build/nodejs-src-20.11.1/.stamp_configured] Error 1
```

To fix this, clean the host Python 3 so that it is rebuilt with the new configuration, then continue building Node.js:

```text
forlinx@ubuntu:~/OK3568-linux-source/buildroot$ make O=output/rockchip_ok3568-c host-python3-dirclean
forlinx@ubuntu:~/OK3568-linux-source/buildroot$ make O=output/rockchip_ok3568-c nodejs
```

### 3.3 Repackaging the Filesystem Image
Perform a full build or build the filesystem separately:

```text
forlinx@ubuntu:~/OK3568-linux-source$ ./build.sh updateimg
```

## 4. Verification on the Board
After flashing, the root filesystem includes `node` and `npm`. Verify over the serial console:

```text
root@OK3568-C-buildroot:~# node -v
v20.11.1
root@OK3568-C-buildroot:~# npm -v
10.2.4
root@OK3568-C-buildroot:~# node -e 'console.log("hello from", process.arch, process.platform)'
hello from arm64 linux
```

![Node.js verification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-porting-node-js-and-using-npm-en/1797398267918_96ced5e0_36a7_4f3e_9bf9_72cd0bb76a61.png)

Run a comprehensive test:

```text
root@OK3568-C-buildroot:~# node -e 'const crypto=require("crypto"); const os=require("os"); console.log(os.platform(), os.arch(), crypto.createHash("sha256").update("ok3568").digest("hex").slice(0,12))'
```

![Comprehensive test](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-porting-node-js-and-using-npm-en/1797398301813_3fe651cd_f1fc_4ac1_b723_ea71c6a376b7.png)

## 5. Using npm

### 5.1 Online Installation
When DNS and the gateway are configured correctly on the board, npm can be used directly. The default registry is the official npm registry; a domestic mirror can be used to speed up downloads.

```text
npm install express          # official registry
npm config set registry https://registry.npmmirror.com   # use a domestic mirror (optional)
```

### 5.2 Offline Installation
Method 1: Install a single `.tgz` package offline. Use npm on an x86 virtual machine to download and package the module, copy it to the board, and install it locally:

```text
forlinx@ubuntu:~$ npm pack ms@2.1.3        # generates ms-2.1.3.tgz
# After copying to the board:
root@OK3568-C-buildroot:~# mkdir -p /data/npmtest && cd /data/npmtest
root@OK3568-C-buildroot:/data/npmtest# npm install /data/ms-2.1.3.tgz --no-audit --no-fund
added 1 package in 2s
root@OK3568-C-buildroot:/data/npmtest# node -e 'const ms=require("ms"); console.log(ms("2 days"))'
172800000
```

![Offline installation](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-linux-6-1-118-buildroot-porting-node-js-and-using-npm-en/1797398647403_79b651d8_3e8f_4ea2_8592_a2d6ade7fef4.png)
