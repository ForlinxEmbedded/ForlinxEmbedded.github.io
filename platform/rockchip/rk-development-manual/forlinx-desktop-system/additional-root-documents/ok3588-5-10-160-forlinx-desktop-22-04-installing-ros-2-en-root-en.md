# OK3588 5.10.160 Forlinx Desktop 22.04 Installing ROS 2

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |


## Overview

Installing ROS 2 on OK3588 5.10.160 Forlinx Desktop 22.04.

## 1. Installing ROS 2

### 1.1 Configure the Network

```text
nmcli con mod 'Wired connection 1' ipv4.method manual ipv4.addresses 172.20.2.112/24 ipv4.gateway 172.20.2.254 ipv4.dns 114.114.114.114 connection.autoconnect yes
# Configure IP address, gateway, and DNS
nmcli con up 'Wired connection 1'

ifconfig eth0
```
### 1.2 Run the One-Line Multi-ROS Environment Installer

```text
wget http://fishros.com/install -O fishros && bash fishros
```
Before running this command, make sure the system time is accurate, because it must match the time of the remote repository.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-installing-ros-2-en-root-en/1733109043578_f721419b_e7e3_49d4_9f57_5dc3571e3cb7.png)

### 1.3 Change the System Package Repository

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-installing-ros-2-en-root-en/1733109135621_e1e8f309_5335_42a2_b2d1_78f1ce08d8d0.png)

Result after changing the download source:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-installing-ros-2-en-root-en/1733109367949_ccad4eb7_fa32_40c2_a176_c1557349e62f.png)

### 1.4 Install ROS 2

After changing the repository, run the command again and select `1`:

```text
wget http://fishros.com/install -O fishros && bash fishros
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-installing-ros-2-en-root-en/1733109186240_592f0391_39e3_475a_b655_44c441e8b018.png)

Then select `3`: this is the version officially recommended by ROS 2 for Ubuntu 22.04, offering the best compatibility and long-term support (LTS).

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-installing-ros-2-en-root-en/1733109335610_b34bf2da_ca57_41ef_98ba_9cc418668e1e.png)

Name the `humble` container and select the recommended local installation package.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-installing-ros-2-en-root-en/1733109346667_76559654_5801_4d08_bc49_7fe276e78255.png)

### 1.5 Installation Result

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-installing-ros-2-en-root-en/1733109317245_bff58980_d020_4a31_b9d2_a37a066dd11a.png)

## 2. Verifying the ROS 2 Installation

### 2.1 Activate the Environment

```text
source /opt/ros/humble/setup.bash
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-installing-ros-2-en-root-en/1733109404340_fa589c78_69aa_45d7_b9ea_09942f684bad.png)

### 2.2 Install turtlesim

```text
sudo apt update
sudo apt install ros-humble-turtlesim
```
Check whether the package is installed:

```text
ros2 pkg executables turtlesim
```
If successful, the following is printed:

```text
turtlesim draw_square
turtlesim mimic
turtlesim turtle_teleop_key
turtlesim turtlesim_node
```
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-installing-ros-2-en-root-en/1733109454307_4bb28f65_73db_437b_a7d5_b29fe8c97408.png)

### 2.3 Run turtlesim

In the terminal where the environment is configured, run:

```text
ros2 run turtlesim turtlesim_node
```
Open another terminal, configure the environment, and run:

```text
ros2 run turtlesim turtle_teleop_key
```
You should now see three windows: two terminals and a graphical window. Use the arrow keys on the numeric keypad to move the turtle.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-installing-ros-2-en-root-en/1733109503765_28863ced_28c4_480c_b9a0_83a0c7841cd3.png)
