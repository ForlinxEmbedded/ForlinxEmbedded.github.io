# OK3568 4.19.206 Forlinx Desktop 20.04 Installing ROS 2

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

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164985817-ac2c5ed0-6702-4b8e-97c0-9bc30b8e2095.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_25%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_894%2Climit_0)

## 2. Installation Method

### 2.1 Log In as root

After flashing, **log in as `root`**. (The `forlinx` user was not tested; you may test it following the same steps.)

The board must have internet access: set the IP address, connect the Ethernet cable, and confirm you can **ping an external site** before continuing.

### 2.2 Installation Steps

1. Update the package index:

```text
apt update
```text
2. Ensure UTF-8 support:

```text
locale
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164986154-f30fbb62-9519-4f6d-8185-586273cf7f9d.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_9%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_186%2Climit_0)

```text
apt install locales
locale-gen en_US en_US.UTF-8
update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8
locale
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164986359-206cd6c9-eac3-46e9-ac68-27f6044797cd.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_9%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_192%2Climit_0)

3. Install the following tools (enter `y` when prompted):

```text
apt install curl gnupg2 lsb-release aptitude
```text
4. Add the public key:

```text
curl http://repo.ros2.org/repos.key | sudo apt-key add -
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164986537-36db8869-6e4b-441c-a6ef-2a99f23b5e03.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_18%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_640%2Climit_0)

5. Add the ROS 2 repository:

```text
sudo sh -c 'echo "deb http://packages.ros.org/ros2/ubuntu `lsb_release -cs` main" > /etc/apt/sources.list.d/ros2-latest.list'
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164986752-146d69ea-2b4d-42c7-8f9a-384226153672.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_32%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_937%2Climit_0)

Update the package index:

```text
apt update
```text
6. Install the ROS 2 desktop version:

```text
apt install ros-foxy-desktop
```text
Dependency installation errors may occur:

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164986945-3d94f2e1-0c44-42e5-a237-e9affef0dafe.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_22%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_788%2Climit_0)

Use `aptitude` to resolve dependencies:

```text
aptitude install ros-foxy-depthimage-to-laserscan
```text
The command displays options:

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164987113-2b093fbb-f339-4349-9549-756dca987b47.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_18%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_637%2Climit_0)

If `[ Not installed ]` does **not** appear among the dependencies under **Keep**, select `y`:

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164987290-57b373a6-1214-4b17-ac0c-135eef0ad401.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_13%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_299%2Climit_0)

Accept this solution, select `y` for subsequent prompts, and wait for installation to complete. Then re-run:

```text
apt install ros-foxy-desktop
```text
Check whether any dependencies still cannot be installed; if so, resolve them as above. For example:

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164987459-c1bc928b-6971-431b-be28-e9e88f553d97.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_21%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_751%2Climit_0)

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164987628-983d0b3c-4a8e-4349-8e96-dee0fab29c04.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_13%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_460%2Climit_0)

Check whether **Keep** contains `ros-foxy-pcl-conversions [Not Installed]`:

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164988018-bacf4ef2-dac6-42f8-98eb-9de05d18b2bd.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_19%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_650%2Climit_0)

If present, select `n`, review subsequent options, and select `y` once that entry is gone:

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164988219-16a1b810-5ef9-40a1-8e12-3ec4aef217b7.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_19%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_654%2Climit_0)

Then re-run:

```text
apt install ros-foxy-desktop
```text
If there are no errors, select `y` for any prompts until installation completes.

If the following error occurs:

![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164988449-f606898a-581f-4167-82b3-8b92751e7eb3.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_21%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_729%2Climit_0)

Install with `aptitude` instead:

```text
aptitude install ros-foxy-desktop
```text
Follow the same selection procedure **until `ros-foxy-desktop [Not Installed]` no longer appears under Keep**, then select `y` until installation finishes.

7. Set the environment variable after installation:

```text
source /opt/ros/foxy/setup.bash
```text
Run a sample program to check the installation:

```text
ros2 run demo_nodes_cpp talker
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164988624-45f7fbe2-6034-4311-94f1-dbbc951125a3.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_16%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_566%2Climit_0)

## 3. Verification

Open another terminal and remotely log in to the development board. After sourcing the environment, run:

```text
ros2 run demo_nodes_cpp listener
```text
![](https://cdn.nlark.com/yuque/0/2024/png/45444988/1723164988789-796bb828-8fa5-40d1-89b4-f0d463334676.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_16%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_572%2Climit_0)

It receives the messages sent by `talker`.
