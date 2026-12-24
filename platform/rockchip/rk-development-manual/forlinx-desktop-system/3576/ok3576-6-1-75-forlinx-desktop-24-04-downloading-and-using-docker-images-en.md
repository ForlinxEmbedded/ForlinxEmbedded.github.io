# OK3576 6.1.75 Forlinx Desktop 24.04 Downloading and Using Docker Images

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

Downloading and using Docker images on OK3576 6.1.75 Forlinx Desktop 24.04.

**Requirement:** The current virtual machine runs Ubuntu 18.04, but compiling the OK3576 source requires Ubuntu 22.04. Since other platforms' source code is also maintained on this VM, upgrading the VM is undesirable; therefore Docker is used to switch the build environment.

## 1. Prepare Network Access

Logging in to the Docker download site requires access to external networks; configure Clash with the appropriate profile and proxy.

## 2. Log In to the Docker Download Site

```text
https://hub.docker.com/search?q=ubuntu22.04
```text
## 3. Select and Download the Required Image

An Ubuntu 22.04 image is needed here:

```text
docker pull homebrew/ubuntu22.04

forlinx@forlinx:/T_2T/forlinx/ok3576/docker$ sudo docker images
[sudo] password for forlinx:
REPOSITORY                                          TAG          IMAGE ID       CREATED          SIZE
# This is the image we just pulled
homebrew/ubuntu22.04                                latest       80fdda227e1a   7 days ago       1.58GB
ubuntu                                              22.04        5a81c4b8502e   8 months ago     77.8MB
<none>                                              <none>       990c7d4bdad8   12 months ago    1.12GB
okt507-android7.1-docker18_09_3-ubuntu14_04_6_lts   latest       f4b83c391255   2 years ago      693MB
jianghaiyang/ubuntu12.04                          static_web   c3cbc44231c0   7 years ago      228MB
```text
After downloading, you can list the images:

```text
docker image
```text
## 4. Mount Source Code in a Docker Container and Build

```text
sudo docker run --privileged=True --rm --mount type=bind,source=/T_2T/forlinx/ok3588/Linux-code/OK3588_Linux_fs,target=/mnt -i -t 80fdda227e1a
```text
`source` is the path of the source code to mount, `target` is the mount destination inside the container, and `80fdda227e1a` is the ID of the downloaded Docker image. If you only need the Docker environment to build source code, `cd /mnt/` and run the full build command for the SDK. A freshly pulled image usually lacks some tools needed for the SDK build, so additional tools must be installed. Once installed, the container can build successfully, but all changes are lost when you exit the container. See Section 6 for how to save the container.

## 5. Delete a Single Image

```text
sudo docker rmi homebrew/ubuntu22.04
```text
## 6. Saving a Configured Container (Cloud or Local)

### 6.1 Saving to the Cloud (Requires External Network Access)

A freshly pulled Docker image usually lacks many tools. After installing the required tools, commit a new image and push it to the cloud.

Register your own repository on `https://hub.docker.com` in advance, for example `forlinx123/linux_3576` (username/repository name). The commit uses this username and repository name.

1. Start a container:

```text
forlinx@forlinx:sudo docker run --privileged=True --rm --mount type=bind,source=/T_2T/forlinx/ok3588/Linux-code/OK3588_Linux_fs,target=/mnt -i -t 80fdda227e1a
# dbd2586e6e36 is the ID of this new container
linuxbrew@dbd2586e6e36:~$
```text
2. Install your tools:

```text
linuxbrew@dbd2586e6e36:~$sudo apt-get install build-essential libncurses* lzop net-tools
```text
3. Commit the container locally from another terminal:

```text
sudo docker commit -m="linux_3576" -a="forlinx123" dbd2586e6e36 forlinx123/linux_3576:v1
```text
`-m`: commit description; `-a`: image author; `dbd2586e6e36`: container ID; `forlinx123/linux_3576:v1`: target image name (author/repository:tag, matching your Docker Hub account).

Log in to Docker Hub:

```text
sudo docker login -u forlinx123 -p <your-password>
```text
Then push to your repository:

```text
sudo docker push forlinx123/linux_3576:v1
```text
Next time you open a virtual machine, simply pull the image:

```text
docker pull forlinx123/linux_3576:v1
```text
You can check the upload status in your repositories on Docker Hub. This preserves your build environment even when switching computers.

### 6.2 Saving Locally

Local saving does not require external network access; it saves the container as a tar archive, similar to the cloud method.

1. Start a container and install your tools (same as steps 1–2 above).
2. Commit the container locally from another terminal:

```text
sudo docker commit -m="linux_3576" -a="forlinx123" ea8ac5931344 forlinx123/linux_3576:v1
```text
3. Save the image as a tar file:

```text
sudo docker save -o linux_3576_v1.tar forlinx123/linux_3576:v1
```text
`-o`: output tar file name; `forlinx123/linux_3576:v1`: full name of the image to save.

With this tar file you can load the same container on another virtual machine. The following is an example container based on `homebrew/ubuntu22.04` for building Forlinx OK3576/OK3568 AMP (about 3 GB):

```text
Shared via Baidu Netdisk: linux_3576_v1.tar
Link: https://pan.baidu.com/s/1wuZJiZ2wfizjdvm5J6QLbA?pwd=h13x
Extraction code: h13x
```text
4. Load the container:

```text
sudo docker load -i linux_3576_v1.tar
```text
## 7. Common Docker Commands

List all images:

```text
sudo docker images
```text
Delete a single image:

```text
sudo docker rmi forlinx123/linux_3576:v1
```text
List running containers:

```text
sudo docker ps
```text
