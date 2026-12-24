# OK3588 5.10.160 Forlinx Desktop 22.04 Installing VNC Remote Desktop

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

Installing VNC remote desktop on OK3588 5.10.160 Forlinx Desktop 22.04.

## VNC

Virtual Network Computing (VNC) is a technology for remotely controlling another computer using the Remote Framebuffer (RFB) protocol, providing functionality similar to TeamViewer or Sunlogin.

VNC uses a client/server model: the VNC client is installed on the local computer, and the VNC server runs on the remote system to be managed. The server transmits a copy of the remote display to the viewer (client).

This manual describes how to install and configure a VNC server on Ubuntu 22.04. `x11vnc` is a remote-control package: configure `x11vnc` on the remote board, then connect from Windows using VNC Viewer or another VNC client.

## 1. Installing x11vnc

```text
sudo apt-get update
sudo apt-get install -y x11vnc
```text
Create a password (using `root` as an example):

```text
sudo x11vnc -storepasswd
```text
![](https://cdn.nlark.com/yuque/0/2025/png/27963280/1761613322999-8ea728be-1dea-4d36-bcf2-9e3b0db827bf.png)

## 2. Installing LightDM

Ubuntu 22.04 LTS uses GDM3 as its default display manager, with which `x11vnc` does not work; therefore LightDM is required.

Install and switch to LightDM, select `lightdm` in the configuration screen, and press Enter to confirm:

```text
sudo apt install -y lightdm
sudo dpkg-reconfigure lightdm
```text
![](https://cdn.nlark.com/yuque/0/2025/png/27963280/1761613455260-1345c7eb-1e25-4d67-bb02-5fe349df737a.png)

## 3. Enabling x11vnc at Boot

```text
sudo vi /etc/systemd/system/x11vnc.service
```text
Add the following to `x11vnc.service`:

```text
[Unit]
Description=x11vnc (Remote access)
After=network-online.target

[Service]
Type=simple
ExecStart=/usr/bin/x11vnc -auth guess -display :0 -rfbauth /root/.vnc/passwd -rfbport 5901 -forever -loop -noxdamage -repeat -shared -capslock -nomodtweak
ExecStop=/bin/kill -TERM $MAINPID
ExecReload=/bin/kill -HUP $MAINPID
KillMode=control-group
Restart=on-failure

[Install]
WantedBy=graphical.target
```text
`/root/.vnc/passwd` is the password file created by the command above. After editing, run:

```text
sync
sudo reboot
```text
After rebooting, the login screen changes:

![](https://cdn.nlark.com/yuque/0/2025/jpeg/27963280/1761613967690-5d06bc58-a72e-4d95-8e10-e2e65493cca7.jpeg)

## 4. Starting the x11vnc Service

```text
sudo systemctl start x11vnc
sudo systemctl status x11vnc
```text
### 4.1 Checking with ps

Run `ps -aux | grep x11vnc` to check whether the VNC service is running.

OK3588 Ubuntu 22.04 (X11 display framework):

![](https://cdn.nlark.com/yuque/0/2025/png/27963280/1761614885713-d845131e-6d17-4e77-9584-71e60d4db96d.png)

OK3576 Ubuntu 20.04 (X11 display framework):

![](https://cdn.nlark.com/yuque/0/2026/png/45535139/1772084945698-73b73945-ecab-431f-a134-e91b2d02e12a.png)

### 4.2 Checking Whether Port 5901 Is Listening

Normal startup looks like this:

![](https://cdn.nlark.com/yuque/0/2026/png/45535139/1772084727068-cb6795cc-b2ee-46d7-8850-6ed31811261b.png)

If the result matches the image above, skip to section 4.3.

Abnormal case (VNC fails to start):

![](https://cdn.nlark.com/yuque/0/2026/png/45535139/1772084843514-0b85870f-8b4b-42be-93ca-f17efcf4a136.png)

In this case, `ps` shows the `x11vnc` process, but it has not bound the port successfully.

### Troubleshooting

Run `x11vnc` directly without the service and without complex parameters to inspect the output:

```text
killall x11vnc
x11vnc -display :0 -nopw -forever -rfbport 5901
```text
![](https://cdn.nlark.com/yuque/0/2026/png/45535139/1772085205470-bb239c8a-25e6-4a1b-8a25-9063b03e358a.png)

The key error is `XOpenDisplay(":0") failed.`, meaning the correct display was not found. Moreover, X11 uses **MIT-MAGIC-COOKIE** authentication, and `root` cannot read the desktop user `forlinx`'s `.Xauthority` by default.

Running the command shown below reveals that `:1` is the actual X11 display:

![](https://cdn.nlark.com/yuque/0/2026/png/45535139/1772085532836-0e3364d0-1263-4081-9752-8ec797c7e1e1.png)

With this display number, remote desktop works as the desktop user (`forlinx`); see section 4.3:

```text
x11vnc -display :1 -nopw -forever -rfbport 5901
```text
If you must start remote desktop from the serial console, first find the `Xauthority` path:

```text
ps aux | grep Xorg
```text
![](https://cdn.nlark.com/yuque/0/2026/png/45535139/1772086986555-f745073b-2216-483a-96c3-90ee2ff421be.png)

You see something like:

```text
-auth /run/user/1000/gdm/Xauthority
```text
Then start remote desktop with:

```text
x11vnc -display :1 -auth /run/user/1000/gdm/Xauthority -rfbport 5901 -forever
```text
### Correcting the x11vnc Service

```text
root@ok3576:~# sudo vi /etc/systemd/system/x11vnc.service
```text
```text
[Unit]
Description=x11vnc (Remote access)
After=network-online.target

[Service]
Type=simple
ExecStart=/usr/bin/x11vnc -auth /run/user/1000/gdm/Xauthority -display :1 -rfbauth /root/.vnc/passwd -rfbport 5901 -forever -loop -noxdamage -repeat -shared -capslock -nomodtweak
ExecStop=/bin/kill -TERM $MAINPID
ExecReload=/bin/kill -HUP $MAINPID
KillMode=control-group
Restart=on-failure

[Install]
WantedBy=graphical.target
```text
Restart the service:

```text
root@ok3576:~# systemctl daemon-reload
root@ok3576:~# systemctl restart x11vnc
root@ok3576:~# ps -aux | grep x11vnc
root      150445  0.5  0.1  23292  6248 ?        Ss   14:27   0:00 /usr/bin/x11vnc -auth /run/user/1000/gdm/Xauthority -display :1 -rfbauth /root/.vnc/passwd -rfbport 5901 -forever -loop -noxdamage -repeat -shared -capslock -nomodtweak
root      150446  3.0  1.0  97960 41708 ?        S    14:27   0:00 /usr/bin/x11vnc -auth /run/user/1000/gdm/Xauthority -display :1 -rfbauth /root/.vnc/passwd -rfbport 5901 -forever -loop -noxdamage -repeat -shared -capslock -nomodtweak
root      150449  0.0  0.0   4728   608 ttyFIQ0  S+   14:27   0:00 grep --color=auto x11vnc
```text
### Supplement: Headless Mode

`x11vnc` can also be used with no physical display connected.

Without a monitor attached, **automatic desktop login must be enabled**, otherwise the desktop cannot start:

```text
root@ok3576:~# who
root     ttyFIQ0      2024-06-18 04:31
root@ok3576:~# sudo vi /etc/gdm3/custom.conf

# Uncomment these two lines
AutomaticLoginEnable = true
AutomaticLogin = forlinx  # Auto-login as forlinx
# Save and exit, then:
root@ok3576:~# systemctl restart gdm3
root@ok3576:~# who
root     ttyFIQ0      2024-06-18 04:31
forlinx  :0           2024-06-18 04:34 (:0
```text
After determining the display number, edit `/etc/systemd/system/x11vnc.service`:

```text
[Unit]
Description=x11vnc (Remote access)
After=network-online.target

[Service]
Type=simple
ExecStart=/usr/bin/x11vnc -auth /run/user/1000/gdm/Xauthority -display :0 -rfbauth /root/.vnc/passwd -rfbport 5901 -forever -loop -noxdamage -repeat -shared -capslock -nomodtweak
ExecStop=/bin/kill -TERM $MAINPID
ExecReload=/bin/kill -HUP $MAINPID
KillMode=control-group
Restart=on-failure

[Install]
WantedBy=graphical.target
```text
At this point, starting `x11vnc` gives a black screen in the remote desktop:

```text
root@ok3576:~# xrandr
No protocol specified
Can't open display :0

root@ok3576:~# su forlinx
forlinx@ok3576:/root$ export DISPLAY=:0
forlinx@ok3576:/root$ xrandr
Screen 0: minimum 320 x 200, current 1024 x 768, maximum 16384 x 16384
HDMI-1 disconnected primary (normal left inverted right x axis y axis)
DP-1 disconnected (normal left inverted right x axis y axis)
```text
On Ubuntu 20.04 + GNOME + GDM3, when all outputs are `disconnected`, GNOME does not actually enable framebuffer rendering, so the compositor outputs nothing and VNC sees a black screen.

#### Solution: Install the Dummy Driver

```text
apt install xserver-xorg-video-dummy
```text
Create `/etc/X11/xorg.conf` with:

```text
Section "Device"
    Identifier  "DummyDevice"
    Driver      "dummy"
    VideoRam    256000
EndSection

Section "Monitor"
    Identifier  "DummyMonitor"
    HorizSync   28-80
    VertRefresh 48-75
EndSection

Section "Screen"
    Identifier  "DummyScreen"
    Device      "DummyDevice"
    Monitor     "DummyMonitor"
    DefaultDepth 24
    SubSection "Display"
        Depth 24
        Modes "1280x800"
    EndSubSection
EndSection

Section "ServerLayout"
    Identifier  "DummyLayout"
    Screen      "DummyScreen"
EndSection
```text
Restart GDM3:

```text
systemctl restart gdm3
```text
[View the Yuque card](https://www.yuque.com/docs/183194533#O5tsT)

Then run `systemctl restart x11vnc` again.

## 4.3 Connecting from Windows

Besides downloading a VNC client on Windows, you can also use MobaXterm to connect remotely:

![](https://cdn.nlark.com/yuque/0/2025/png/27963280/1761614071178-4da33a9c-ede0-4d6e-9a12-a8c2bc780cba.png)

![](https://cdn.nlark.com/yuque/0/2025/png/27963280/1761614510126-1dfff086-010e-4352-88aa-b0665e848b54.png)

![](https://cdn.nlark.com/yuque/0/2025/png/27963280/1761614527116-cf4d0232-387a-4bc3-a770-b884eb7198ed.png)
