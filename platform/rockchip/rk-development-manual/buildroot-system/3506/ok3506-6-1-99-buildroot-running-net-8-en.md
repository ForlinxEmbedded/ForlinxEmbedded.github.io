# OK3506 6.1.99 Buildroot Running .NET 8

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/03/2025 | V1.0 | Initial release |

## 1. Source Package

[Download .NET 8.0 SDK (v8.0.407) - Linux Arm32 Binaries](https://dotnet.microsoft.com/zh-cn/download/dotnet/thank-you/sdk-8.0.407-linux-arm32-binaries)

## 2. Build Procedure

Add the `icu` dependency to the filesystem:

![Adding the icu dependency in menuconfig](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-running-net-8-en/1742885909011_cce30193_b9d3_4f3a_9b2b_ae4c3c66b81e.png)

Rebuild the filesystem. When the following build output appears, the dependency has been added successfully.

![icu being built](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-running-net-8-en/1742886072310_ebbe9b42_99f5_4533_99b3_cee13deb7045.png)

The `icu` dependency is added in the virtual machine. Afterwards, flash `rootfs.ext2` to the SoM following the step-by-step flashing procedure.

![Flashing rootfs.ext2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-running-net-8-en/1742886288135_bf524014_1fa0_4946_a5e6_f15b8e678f26.png)

The following steps are performed on the development board:

1. Copy `dotnet-sdk-8.0.407-linux-arm.tar.gz` to the SoM.

![SDK archive on the board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-running-net-8-en/1742885337832_544ab799_0b57_4c66_91b0_a8b2d63770d3.png)

2. Create the `dotnet` folder and extract `dotnet-sdk-8.0.407-linux-arm.tar.gz`:

```text
root@ok3506-buildroot:/# mkdir -p $HOME/dotnet && tar zxf dotnet-sdk-8.0.407-linux-arm.tar.gz -C $HOME/dotnet
```

3. Add the environment variables:

```text
root@ok3506-buildroot:/# export DOTNET_ROOT=$HOME/dotnet
root@ok3506-buildroot:/# export PATH=$PATH:$HOME/dotnet
```

## 3. Test Method

1. Run `dotnet new console -o hwapp` on the command line to generate sample code:

```text
root@ok3506-buildroot:/# dotnet new console -o hwapp
```

![Sample project generated](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-running-net-8-en/1742886447815_ccbf369f_ac6a_42a7_8ad8_1e2686a1c557.png)

2. Run the sample code. `Hello, World!` confirms the setup is complete:

```text
root@ok3506-buildroot:/# cd hwapp/
root@ok3506-buildroot:/hwapp# dotnet restore
  Determining projects to restore...
  All projects are up-to-date for restore.
root@ok3506-buildroot:/hwapp# dotnet run
Hello, World!
```

## 4. Attachment

[dotnet-sdk-8.0.407-linux-arm.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2025/gz/45576790/1742886768667-b1a8a525-f1b9-4fe0-a834-70426b7e1c70.gz)
