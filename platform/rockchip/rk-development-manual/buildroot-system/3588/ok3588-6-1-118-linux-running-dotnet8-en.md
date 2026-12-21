# OK3588 Linux 6.1.118 Running .NET 8

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/12/2026 | V1.0 | Initial release |

## Overview

.NET is a free, open-source, and cross-platform development platform from Microsoft. It is widely used to build many types of applications, supports multiple programming languages such as C#, F#, and Visual Basic, and provides rich class libraries and toolchains.

This manual describes how to deploy and test the .NET 8 runtime environment on the OK3588 development board running the Buildroot 6.1.118 system. The current OK3588 SDK configuration already supports and enables the ICU library by default, so developers do not need to handle underlying dependencies separately and can deploy directly on the board.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/12/2026 | V1.0 | Initial release |

## Viewing the Source Code

```bash
forlinx@ubuntu:~/3588-6.1.118/OK3588-linux-source$ ./build.sh bconfig
```

```bash
Target packages  --->
    Libraries  --->
        Text and terminal handling  --->
            [*] icu
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-6-1-118-linux-running-dotnet8-en/1796108047063_a9cf3c34_a76b_42f2_a5cc_cc1ffcd0e646.png)

You can see that the current OK3588 SDK configuration already supports and enables ICU by default, and it is forcibly enabled.

Checking on the board, OK3588 Linux 6.1.118 supports ICU by default and all dependent library files are present.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-6-1-118-linux-running-dotnet8-en/1796107724118_0c2acd6d_47ad_43e8_aefa_5cbec4d5aded.png)

## Board Deployment

1. Download the .NET source package.

[Download .NET 8.0 SDK (v8.0.428) - Linux Arm64 Binaries](https://dotnet.microsoft.com/zh-cn/download/dotnet/thank-you/sdk-8.0.428-linux-arm64-binaries-targz)

Transfer it to the board, create a `dotnet` directory, and extract it.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-6-1-118-linux-running-dotnet8-en/1796107691715_e7c2b507_e222_4248_b409_69d91a2dbca3.png)

2. Add environment variables.

```bash
root@OK3588-C-buildroot:~/dotnet# echo 'export DOTNET_ROOT=$HOME/dotnet' >> ~/.bashrc
root@OK3588-C-buildroot:~/dotnet# echo 'export PATH=$PATH:$HOME/dotnet' >> ~/.bashrc
root@OK3588-C-buildroot:~/dotnet#

# apply the environment variables
root@OK3588-C-buildroot:~/dotnet# source ~/.bashrc
```

3. Verification: if `.NET SDKs installed: 8.0.428` is output, the environment deployment is complete.

```bash
root@OK3588-C-buildroot:~/dotnet# dotnet --info
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-6-1-118-linux-running-dotnet8-en/1796107600167_348ba343_e90d_4d8f_9fbd_c91a4a31dca4.png)

## Testing

1. Run `dotnet new console -o hwapp` in the command line to generate a sample program.

```bash
# point XDG_RUNTIME_DIR to a directory where .NET has permission to create mutex files
root@OK3588-C-buildroot:~/dotnet# export XDG_RUNTIME_DIR=/tmp/xdg-runtime
root@OK3588-C-buildroot:~/dotnet# mkdir -p $XDG_RUNTIME_DIR
root@OK3588-C-buildroot:~/dotnet# dotnet new console -o hwapp
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-6-1-118-linux-running-dotnet8-en/1796107090194_0ea0187c_606c_4911_9f13_113a302ec827.png)

2. Run the sample program to view the result. If `Hello, World!` appears, the addition is complete.

```bash
root@OK3588-C-buildroot:~/dotnet# ls
LICENSE.txt  ThirdPartyNotices.txt  dotnet  dotnet-sdk-8.0.428-linux-arm64.tar.gz  host  hwapp  metadata  packs  sdk  sdk-manifests  shared  templates
root@OK3588-C-buildroot:~/dotnet# cd hwapp/
root@OK3588-C-buildroot:~/dotnet/hwapp# dotnet restore
  Determining projects to restore...
  All projects are up-to-date for restore.
root@OK3588-C-buildroot:~/dotnet/hwapp# dotnet run
Hello, World!
root@OK3588-C-buildroot:~/dotnet/hwapp#
```

## Common Errors

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-6-1-118-linux-running-dotnet8-en/1796107298560_e0a72eb6_c0f3_4896_8770_cfdb19083f88.png)

Cause: On first run, .NET tries to create a named mutex called `NuGet-Migrations` to prevent multiple processes from migrating configuration simultaneously. However, the Buildroot system may lack the necessary directory structure or permissions, causing creation to fail.

Solution:

```bash
# point XDG_RUNTIME_DIR to a directory where .NET has permission to create mutex files
root@OK3588-C-buildroot:~/dotnet# export XDG_RUNTIME_DIR=/tmp/xdg-runtime
root@OK3588-C-buildroot:~/dotnet# mkdir -p $XDG_RUNTIME_DIR
```
