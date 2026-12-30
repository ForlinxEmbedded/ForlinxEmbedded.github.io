# OKA40i Audio Interface Application Note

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
| 30/09/2022 | V1.0 | Initial Version |
| 01/07/2024 | V1.1 | Corrected the operations in tinymix. |

## Overview

This document introduces the audio interface on the OKA40i-C development board; users can refer to it for operation.

## Using Audio Tools

The mainstream audio architecture in Linux is ALSA (Advanced Linux Sound Architecture). ALSA provides `alsa-driver` at the kernel driver layer and `alsa-lib` at the application layer; applications only need to call the APIs provided by `alsa-lib` to operate the underlying hardware.

Common low-level debugging tools in tinyalsa include `tinymix`, `tinypcminfo`, `tinyplay`, and `tinycap`.

## 1、tinymix

We mainly use `tinymix`; its usage is introduced in detail below.

First, you can view the sound cards in the system with the following command. Card 0 is selected by default, while Card 1 controls audio when an HDMI display is connected.

```text
# aplay -l
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-audio-interface/1719796042693_60158f47_25f1_4c48_9507_17d5080defdb.png)

As shown in the figure below, entering the following command directly displays the various configuration parameters related to the audio path. You can also add parameters:

```text
# tinymix -D 0
```

to modify the configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-audio-interface/1719796061947_f37763c7_80fc_47f0_9d75_6dd8fc49a68a.png)

`Tinymix` has five member variables:

1. The ID of the `ctl` member

2. `type`: type (INT, BOOL, ENUM string form, BYTE 8-bit hexadecimal array)

3. `num`: `num_value` (the number of values in the fifth member `value`)

4、name

5、value

As shown in the figure below, entering `tinymix` directly displays the various configuration parameters related to the audio path. You can also add parameters to modify the configuration:

Enabling speaker playback

```text
# tinymix –D 0 47 1  //enable the function of ID 47 on card 0
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-audio-interface/1719796080331_d45b55c3_d346_4d9c_8a78_b82d5e83cb50.png)

Setting the volume

```text
# tinymix –D 0 1 44  //change the value of ID 1 on card 0 to 44
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-audio-interface/1719796104013_3da3614b_f7c0_4612_9bb9_9531c83bd760.png)

To save the configuration so that the default configuration is not restored at the next boot, add the configuration to `/etc/init.d/rcS` following the format shown below.

To synchronize the change into the source code, modify `out/sun8iw11p1/linux/common/buildroot/target/etc/init.d/rcS`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-audio-interface/1719796143819_e1d08fc8_6c9f_405e_bfda_37a4a763d90f.png)

Other low-level tinyalsa debugging tools include `tinypcminfo`, `tinyplay`, and `tinycap`; their usage is briefly introduced below.

usage methods.

## 2、tiypcminfo

`tinypcminfo` is used to view information about PCM channels.

Enter:

```text
# tinypcminfo -D /proc/asound/cards
```

The result is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-audio-interface/1719796165829_f7523a2f_e0f9_4c87_81f1_cdcf7a52609e.png)

From the information above you can obtain the PCM sample rate, number of channels, sample points, and so on.

The parameter following `-D` is the sound card file, normally located at `/proc/asound/cards`. You can use the following command to view the current sound cards:

```text
# cat /proc/asound/cards
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-audio-interface/1719796179218_488b6544_c4b1_440e_9296_1843a4f4a349.png)

## 3、tinyplay

`tinyplay` is a simple music player, generally used for playback testing.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-audio-interface/1719796194048_384ca20d_50e6_4ebb_a43f_f72fad03f814.png)

## 4、tinycap

`tinycap` is a simple recording program, generally used for recording tests.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-audio-interface/1719796210288_c9e70db0_6c12_4833_98c7_239fbf597869.png)
