# FCU2601 4.19.206 Forlinx Desktop 20.04 Modifying the Screen Saver Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/06/2025 | V1.0 | Initial release |


## Overview

This method applies to the FCU2601 Forlinx Desktop 20.04 R3 system. It can be used to disable the screen saver, change the screen saver start time, and set the screen saver to a blank screen.

## 1. Introduction

By default, FCU2601 Forlinx Desktop 20.04 starts the screen saver after 10 minutes without any input.

The screen saver program consumes considerable CPU and memory resources. If you do not want to use it, or do not want the system to start it, follow the configuration below.

## 2. Configuration Method

First, open the screen saver settings panel: click the Start button in the lower-left corner → Preferences → Screensaver.

![](https://cdn.nlark.com/yuque/0/2025/jpeg/45471259/1750406335538-bd2bd284-abeb-46e1-b7cb-1358fc83ad18.jpeg)

### 2.1 Disable the screen saver

Wait for the screen saver settings panel to open, then select the mode shown below.

![](https://cdn.nlark.com/yuque/0/2025/png/45471259/1750406625584-ec8a6553-81fa-43b5-b70f-e8267fd6483f.png)

Select **Disable Screen Saver** and close the window. The screen saver will no longer start.

![](https://cdn.nlark.com/yuque/0/2025/png/45471259/1750406771299-4697863d-f8a5-4344-a574-5c06a047f8ee.png)

### 2.2 Use a blank screen only

If you still need a screen saver but do not want it to consume resources, select **Blank Screen Only** in the settings panel to use a plain black screen.

![](https://cdn.nlark.com/yuque/0/2025/png/45471259/1750407059237-fb738adb-545a-4b76-be20-db6abe1bb811.png)

### 2.3 Change the screen saver delay and cycle time

This option sets how long the system waits without input before starting the screen saver:

![](https://cdn.nlark.com/yuque/0/2025/png/45471259/1750407274398-7580cd0a-63f9-495c-978d-8137f52d360d.png)

This option sets how long a screen saver runs before switching to the next one:

![](https://cdn.nlark.com/yuque/0/2025/png/45471259/1750407402328-2d8b7ae1-2c75-4870-be01-68a0053efb45.png)

### 2.4 Apply the change in the system image

The screen saver configuration is stored as a text file in the local file system:

```text
/backup/home/forlinx/.xscreensaver
```text
To apply the same configuration to all FCU2601 units flashed with a given image, save this configuration file from a configured FCU2601 Forlinx Desktop 20.04 system and include it in a new image by modifying the firmware.

For details on modifying the firmware, see:

[FCU2601 4.19.206 Forlinx Desktop 20.04 Modifying the Firmware](https://forlinx-book.yuque.com/rh74yu/rkword/tq7wp2vh4gtza2p8)

## 3. Verification

Set the screen saver delay to the minimum of 1 minute, then leave the mouse and keyboard untouched and confirm that the screen saver starts as configured.

## 4. Common Issues

The screen saver on FCU2601 Ubuntu cannot be changed directly to display images. These screen savers are executable programs launched by a command when the configured delay expires.

If you have a special requirement, you can develop your own program that displays an image and exits when the mouse is moved.
