# OK3568 4.19.206 Forlinx Desktop 20.04 Installing ROS 2 (Alternate)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/09/2024 | V1.0 | Initial release |


## Overview

Installing ROS 2 on the OK3568 development board.

## 1. Introduction

### 1.1 Objective

This manual provides an approach for installing ROS 2 on the OK3568 development board.

### 1.2 Board Environment

The verification was performed with the following image flashed to the RK3568 development board:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164985817_ac2c5ed0_6702_4b8e_97c0_9bc30b8e2095.webp)

## 2. Installation Method

### 2.1 Log In as root

After flashing, **log in as `root`**. (The `forlinx` user was not tested; you may test it following the same steps.)

The board must have internet access: set the IP address, connect the Ethernet cable, and confirm you can **ping an external site** before continuing.

### 2.2 Installation Steps

1. Update the package index:

```text
apt update
```
2. Ensure UTF-8 support:

```text
locale
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164986154_f30fbb62_9519_4f6d_8185_586273cf7f9d.webp)

```text
apt install locales
locale-gen en_US en_US.UTF-8
update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8
locale
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164986359_206cd6c9_eac3_46e9_ac68_27f6044797cd.webp)

3. Install the following tools (enter `y` when prompted):

```text
apt install curl gnupg2 lsb-release aptitude
```
4. Add the public key:

```text
curl http://repo.ros2.org/repos.key | sudo apt-key add -
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164986537_36db8869_6e4b_441c_a6ef_2a99f23b5e03.webp)

5. Add the ROS 2 repository:

```text
sudo sh -c 'echo "deb http://packages.ros.org/ros2/ubuntu `lsb_release -cs` main" > /etc/apt/sources.list.d/ros2-latest.list'
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164986752_146d69ea_2b4d_42c7_8f9a_384226153672.webp)

Update the package index:

```text
apt update
```
6. Install the ROS 2 desktop version:

```text
apt install ros-foxy-desktop
```
Dependency installation errors may occur:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164986945_3d94f2e1_0c44_42e5_a237_e9affef0dafe.webp)

Use `aptitude` to resolve dependencies:

```text
aptitude install ros-foxy-depthimage-to-laserscan
```
The command displays options:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164987113_2b093fbb_f339_4349_9549_756dca987b47.webp)

If `[ Not installed ]` does **not** appear among the dependencies under **Keep**, select `y`:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164987290_57b373a6_1214_4b17_ac0c_135eef0ad401.webp)

Accept this solution, select `y` for subsequent prompts, and wait for installation to complete. Then re-run:

```text
apt install ros-foxy-desktop
```
Check whether any dependencies still cannot be installed; if so, resolve them as above. For example:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164987459_c1bc928b_6971_431b_be28_e9e88f553d97.webp)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164987628_983d0b3c_4a8e_4349_8e96_dee0fab29c04.webp)

Check whether **Keep** contains `ros-foxy-pcl-conversions [Not Installed]`:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164988018_bacf4ef2_dac6_42f8_98eb_9de05d18b2bd.webp)

If present, select `n`, review subsequent options, and select `y` once that entry is gone:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164988219_16a1b810_5ef9_40a1_8e12_3ec4aef217b7.webp)

Then re-run:

```text
apt install ros-foxy-desktop
```
If there are no errors, select `y` for any prompts until installation completes.

If the following error occurs:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164988449_f606898a_581f_4167_82b3_8b92751e7eb3.webp)

Install with `aptitude` instead:

```text
aptitude install ros-foxy-desktop
```
Follow the same selection procedure **until `ros-foxy-desktop [Not Installed]` no longer appears under Keep**, then select `y` until installation finishes.

7. Set the environment variable after installation:

```text
source /opt/ros/foxy/setup.bash
```
Run a sample program to check the installation:

```text
ros2 run demo_nodes_cpp talker
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164988624_45f7fbe2_6034_4311_94f1_dbbc951125a3.webp)

## 3. Verification

Open another terminal and remotely log in to the development board. After sourcing the environment, run:

```text
ros2 run demo_nodes_cpp listener
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-installing-ros-2-en-root-v2-en/1723164988789_796bb828_8fa5_40d1_89b4_f0d463334676.webp)

It receives the messages sent by `talker`.
