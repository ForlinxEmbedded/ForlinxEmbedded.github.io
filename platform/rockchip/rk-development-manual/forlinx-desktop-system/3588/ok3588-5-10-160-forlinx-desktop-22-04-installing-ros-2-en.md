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
```text
### 1.2 Run the One-Line Multi-ROS Environment Installer

```text
wget http://fishros.com/install -O fishros && bash fishros
```text
Before running this command, make sure the system time is accurate, because it must match the time of the remote repository.

![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1733109043578-f721419b-e7e3-49d4-9f57-5dc3571e3cb7.png)

### 1.3 Change the System Package Repository

![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1733109135621-e1e8f309-5335-42a2-b2d1-78f1ce08d8d0.png)

Result after changing the download source:

![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1733109367949-ccad4eb7-fa32-40c2-a176-c1557349e62f.png)

### 1.4 Install ROS 2

After changing the repository, run the command again and select `1`:

```text
wget http://fishros.com/install -O fishros && bash fishros
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1733109186240-592f0391-39e3-475a-b655-44c441e8b018.png)

Then select `3`: this is the version officially recommended by ROS 2 for Ubuntu 22.04, offering the best compatibility and long-term support (LTS).

![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1733109335610-b34bf2da-ca57-41ef-98ba-9cc418668e1e.png)

Name the `humble` container and select the recommended local installation package.

![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1733109346667-76559654-5801-4d08-bc49-7fe276e78255.png)

### 1.5 Installation Result

![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1733109317245-bff58980-d020-4a31-b9d2-a37a066dd11a.png)

## 2. Verifying the ROS 2 Installation

### 2.1 Activate the Environment

```text
source /opt/ros/humble/setup.bash
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1733109404340-fa589c78-69aa-45d7-b9ea-09942f684bad.png)

### 2.2 Install turtlesim

```text
sudo apt update
sudo apt install ros-humble-turtlesim
```text
Check whether the package is installed:

```text
ros2 pkg executables turtlesim
```text
If successful, the following is printed:

```text
turtlesim draw_square
turtlesim mimic
turtlesim turtle_teleop_key
turtlesim turtlesim_node
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1733109454307-4bb28f65-73db-437b-a7d5-b29fe8c97408.png)

### 2.3 Run turtlesim

In the terminal where the environment is configured, run:

```text
ros2 run turtlesim turtlesim_node
```text
Open another terminal, configure the environment, and run:

```text
ros2 run turtlesim turtle_teleop_key
```text
You should now see three windows: two terminals and a graphical window. Use the arrow keys on the numeric keypad to move the turtle.

![](https://cdn.nlark.com/yuque/0/2024/png/45781369/1733109503765-28863ced-28c4-480c-b9a0-83a0c7841cd3.png)
