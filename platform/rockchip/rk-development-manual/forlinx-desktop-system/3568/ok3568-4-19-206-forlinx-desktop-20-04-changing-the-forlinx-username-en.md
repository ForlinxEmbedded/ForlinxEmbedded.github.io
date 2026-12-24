# OK3568 4.19.206 Forlinx Desktop 20.04 Changing the forlinx Username

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Scope

This manual applies primarily to the Forlinx OK3568-C platform running Linux 4.19.206. Other platforms may use it as a reference, but details differ between platforms and customers should adapt the steps accordingly.

## Changing the forlinx Username

### 1. Create a New Account `bbb`

```text
ok3568 login: root
Password: root

root@ok3568:~# adduser bbb

Adding user `bbb' ...
Adding new group `bbb' (1001) ...
Adding new user `bbb' (1001) with group `bbb' ...
Creating home directory `/home/bbb' ...
Copying files from `/etc/skel' ...
New password: <enter the password for user bbb>
Retype new password: <re-enter the password for user bbb>
passwd: password updated successfully

Changing the user information for bbb
Enter the new value, or press ENTER for the default
        Full Name []: bbb
        Room Number []: bbb
        Work Phone []: bbb
        Home Phone []: bbb
        Other []: bbb
Is the information correct? [Y/n] y
```text
### 2. Grant root Privileges to `bbb`

```text
vi /etc/sudoers
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-changing-the-forlinx-username-en/1719554272432_b9fae21b_e901_49da_bc9b_15bb1c516820.png)

Edit with `vi` and save using `:wq!` (or force-quit with `:q!` if needed).

### 3. Change the Auto-Login User to `bbb`

Edit the Ubuntu desktop auto-login user:

```text
vi /etc/lightdm/lightdm.conf

[SeatDefaults]
user-session=lxqt
autologin-user=bbb
autologin-user-timeout=0
greeter-session=lightdm-gtk-greeter
```text
Edit the serial console auto-login user:

```text
vi /lib/systemd/system/serial-getty\@.service
```text
Change the username in the `[Service]` section:

```text
[Service]
ExecStart=-/sbin/agetty -o '-p -- \u' --autologin bbb --keep-baud 115200,38400,9600 %I $TERM
```text
### 4. Rename the `forlinx` User

Reboot to auto-login as `bbb`, then rename `forlinx`:

```text
bbb@forlinx:/home/forlinx# usermod -l newname forlinx
```text
### 5. Rename the Home Directory

1. Edit `/etc/passwd`:

```text
vi /etc/passwd
```text
Change the home directory in the entry for the renamed user, for example:

```text
newname:x:1000:1000::/home/newname:/bin/bash
```text
2. Rename the directory:

```text
mv -i forlinx/ newname
```text
3. Check `/etc/passwd`, `/etc/group`, and `/etc/shadow` for any remaining `forlinx` references and replace them with `newname`.
4. Repeat step 3 so that Ubuntu desktop and the serial console auto-login as `newname`.
5. Reboot to auto-login as `newname`, then delete the temporary user `bbb`:

```text
userdel -r bbb
```text
Remove the `bbb` privilege entry from `/etc/sudoers`.

### 6. Resolve the Startup Error

After these changes, an error may appear on each reboot:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-changing-the-forlinx-username-en/1719554272702_0367b219_5236_47bd_b20b_c8228442e3bf.png)

To fix it, create `/home/forlinx/Downloads`, reboot, and run in the serial console:

```text
sudo blueman-services
```text
A window opens on the display:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-changing-the-forlinx-username-en/1719554273100_83cb63c8_2d28_4bb4_8964_7de18a7c49cd.png)

Select **Other**, then choose the `Downloads` folder under the `newname` home directory.

### 7. Fix Desktop Icons

At this point the basic change is complete, but desktop icons may display incorrectly. Right-click each icon on the Ubuntu desktop and replace it with the corresponding file from the `img` directory under the `newname` home directory.
