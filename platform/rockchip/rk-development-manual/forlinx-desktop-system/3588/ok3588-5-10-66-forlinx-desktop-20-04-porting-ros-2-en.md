# OK3588 5.10.66 Forlinx Desktop 20.04 Porting ROS 2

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

Port ROS 2 to OK3588 5.10.66 Forlinx Desktop 20.04 (Ubuntu 22.04 / ROS 2 Humble).

## Procedure

```text
$ sudo apt update
$ sudo apt install locales
$ sudo locale-gen en_US en_US.UTF-8
$ sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
$ export LANG=en_US.UTF-8

# Verify that the Ubuntu Universe repository is enabled
$ apt-cache policy | grep universe
# Expected output:
500 http://security.ubuntu.com/ubuntu jammy-security/universe amd64 Packages
     release v=22.04,o=Ubuntu,a=jammy-security,n=jammy,l=Ubuntu,c=universe,b=amd64
# If no such line appears, run the following commands in order:
$ sudo apt install software-properties-common
$ sudo add-apt-repository universe

$ sudo apt update && sudo apt install curl gnupg lsb-release
$ sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
# You may hit this issue due to DNS pollution:
curl: (7) Failed to connect to raw.githubusercontent.com port 443 after 4 ms: Connection refused
# Add the following mappings to /etc/hosts
199.232.68.133 raw.githubusercontent.com
199.232.68.133 user-images.githubusercontent.com
199.232.68.133 avatars2.githubusercontent.com
199.232.68.133 avatars1.githubusercontent.com

$ echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(source /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

# If updating the repository fails, add more DNS servers in /etc/resolv.conf
vim /etc/resolv.conf
+ nameserver 222.222.222.202
+ nameserver 114.114.114.114
+ nameserver 8.8.8.8
:wq

$ sudo apt update
# Desktop installation is recommended
$ sudo apt install ros-humble-desktop
# Installation may take some time; Ubuntu 22.04 uses ROS 2 Humble

# Set the environment variables
$ source /opt/ros/humble/setup.bash
$ echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
```text
