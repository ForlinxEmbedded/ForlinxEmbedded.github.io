# OK3568 4.19.206 Forlinx Desktop 20.04 Disabling Desktop Auto-Suspend and Lock Screen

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

This document applies primarily to the Forlinx OK3568-C platform running Linux 4.19.206 with Forlinx Desktop 20.04. Other platforms may use it as a reference, but differences exist and customers should adapt the steps to their own systems.

## 1. Temporary Verification on the Board

```bash
export DISPLAY=:0
export XAUTHORITY=/var/run/lightdm/root/:0

# Stop the running xscreensaver (the lock screen / animation disappears immediately)
xscreensaver-command -exit 2>/dev/null || pkill -u forlinx -x xscreensaver

# Disable X server blanking and DPMS
xset s off
xset -dpms
xset s noblank

# If the screen is still black, force the display to wake up
xset dpms force on
```

**Note:** `xset s off` only affects the X server's own blank timer; it does not stop the screensaver animation launched by `xscreensaver`. Therefore you must first run `xscreensaver-command -exit` or `pkill xscreensaver`, otherwise xscreensaver will still take over screen protection. `xset -dpms` prevents the monitor from powering off.

Verify that the change has taken effect:

```bash
ps -ef | grep xscreensaver | grep -v grep     # should be empty
DISPLAY=:0 XAUTHORITY=/var/run/lightdm/root/:0 xset q | grep -i dpms
```

## 2. Permanent Modification on the Board

Note that a user-level override file exists (83 bytes) and takes precedence over `/etc/xdg/lxsession/LXDE/autostart`. The permanent modification must be applied to this user-level file; changing only the system-level file will have no effect.

```bash
root@ok3568:~# ls -l /home/forlinx/.config/lxsession/LXDE/autostart
    -rwxrw-rw- 1 forlinx forlinx 83 Nov  4  2025 /home/forlinx/.config/lxsession/LXDE/autostart
```

Add a script on the board with the following contents:

```bash
#!/bin/sh
F=/home/forlinx/.config/lxsession/LXDE/autostart

# Back up (preserving original permissions and ownership)
sudo cp -p "$F" "$F.bak"

# Comment out the xscreensaver auto-start entry
sudo sed -i 's/^@xscreensaver/#&/' "$F"

# Append commands to disable blanking/DPMS
printf '@xset s off\n@xset -dpms\n@xset s noblank\n' | sudo tee -a "$F" >/dev/null

# Restore ownership (sed -i may change it to root)
sudo chown forlinx:forlinx "$F"

# Also update the system-level file
G=/etc/xdg/lxsession/LXDE/autostart
sudo cp -p "$G" "$G.bak"
sudo sed -i 's/^@xscreensaver/#&/' "$G"
printf '@xset s off\n@xset -dpms\n@xset s noblank\n' | sudo tee -a "$G" >/dev/null
```

Run `chmod 777 xx.sh` to grant execute permission, then run `./xx.sh`, execute `sync`, and power-cycle the board to verify:

```bash
ps -ef | grep xscreensaver | grep -v grep     # should be empty
DISPLAY=:0 XAUTHORITY=/var/run/lightdm/root/:0 xset q | grep -i dpms
```

## 3. Modifying rootfs.img in the Development Environment

Mount the image from the directory containing `rootfs.img` (`/mnt/rootfs` is used here as the mount point; create your own mount path as needed). After mounting `rootfs.img`, run the following commands (equivalent to the board-side script):

```bash
sudo mount -o loop rootfs.img /mnt/rootfs

# 1) User level (critical)
F=/mnt/rootfs/home/forlinx/.config/lxsession/LXDE/autostart
sudo cp -p "$F" "$F.bak"
sudo sed -i 's/^@xscreensaver/#&/' "$F"
printf '@xset s off\n@xset -dpms\n@xset s noblank\n' | sudo tee -a "$F" >/dev/null
sudo chown 1000:1000 "$F"
sudo chmod 766 "$F"        # preserve original permissions on the board

# 2) System level
G=/mnt/rootfs/etc/xdg/lxsession/LXDE/autostart
sudo cp -p "$G" "$G.bak"
sudo sed -i 's/^@xscreensaver/#&/' "$G"
printf '@xset s off\n@xset -dpms\n@xset s noblank\n' | sudo tee -a "$G" >/dev/null
sudo chown 0:0 "$G"

sudo sync
sudo umount /mnt/rootfs
```
