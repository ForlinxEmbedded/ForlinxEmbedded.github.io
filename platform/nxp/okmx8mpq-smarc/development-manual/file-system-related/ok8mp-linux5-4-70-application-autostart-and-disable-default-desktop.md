# OK8MP Linux 5.4.70 Application Autostart and Disabling the Default Desktop Configuration Guide

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/11/2026 | V1.0 | Initial Version |

## Overview

This document describes how to configure an arbitrary power-on autostart program using systemd on the OKMX8MP Linux 5.4.70 system, and how to disable or restore the factory default desktop (Matrix GUI / lighttpd / Weston).

---

## 1. Overview and Reading Guide

### 1.1 Scope of This Manual

This manual applies only to the **Linux 5.4.70** factory image and covers three topics:

1. Disabling or keeping the factory default desktop (Matrix GUI / lighttpd / Weston);
2. Autostarting your own application (background program or Qt graphical program);
3. Baking the configuration into the flash image for mass production.

> The Weston startup mechanism, Wayland variables, Matrix browser implementation, and image baking procedure differ in Linux 6.1.36. Refer to *[OK8MP-Linux6.1.36-Application Autostart and Disabling the Default Desktop Configuration Guide](https://forlinx-book.yuque.com/okypkp/rca4it/zgvs9g8zb6awyqqd)* and do not mix commands from the two manuals.
>

Check the system version:

```shell
uname -a                  #
systemctl --version       #
cat /etc/issue            #
```

### 1.2 Factory Default Boot Chain

`default.target` points to `multi-user.target`:

```plain
systemd (default.target -> multi-user.target)
 ├─ udev: card0/fb0
 │    └─ weston@root.service  (tty7, /usr/bin/weston,
 ├─ lighttpd.service          (Matrix GUI
 ├─ matrix.service            (Matrix GUI
 │    └─ /usr/bin/forlinx/matrix-browser.sh
 ├─ autorun.service           (
 │    └─ /etc/init.d/autorun.sh
 ├─ rc-local.service          (
 │    └─ /etc/rc.local
 └─
```

> In 5.4.70, Weston is **not** started directly by `multi-user.target`; instead the udev rule `/etc/udev/rules.d/71-weston-drm.rules` triggers `weston@root.service` when DRM device `card0` / `fb0` appears. Therefore you must use `systemctl mask` to disable Weston; simply running `disable` has no effect.
>

### 1.3 Choosing Sections by Requirement

First determine the desktop policy, then choose the autostart method, and finally combine them for your scenario:

| Requirement | Action | Section |
| --- | --- | --- |
| Disable only the Matrix UI and keep Weston | Disable `matrix` and `lighttpd` | 2.1 |
| Background program only, no GUI | Disable `matrix`, `lighttpd`, Weston, and configure a background service | 4.1 |
| Replace Matrix full-screen with your own Qt program | Disable `matrix`, `lighttpd`, keep Weston, configure a Qt service | 4.2 |
| Keep factory Matrix and add one background program | Keep the desktop and configure a background service | 4.3 |
| Do not use Weston; Qt displays directly via eglfs | Disable `matrix`, `lighttpd`, Weston, configure an eglfs service | 4.4 |
| Restore the factory desktop | Start lighttpd, Weston, then Matrix in order | 2.3 |
| Bake changes into the mass-production image | Modify the SDK rootfs and repackage | Chapter 5 |
| Boot failure troubleshooting | Check status, logs, and dependency chain | Chapter 6 |

### 1.4 Key Paths and Parameters

| Item | Linux 5.4.70 |
| --- | --- |
| init system | systemd 243 |
| Default boot target | `multi-user.target` |
| Weston version | 9 |
| Weston startup | Triggered by udev rule to start `weston@root.service` |
| Wayland socket | `/run/user/0/wayland-0` (owner root, `/run/user/0` mode 0700) |
| Default desktop program | `matrix.service` -> `/usr/bin/forlinx/matrix-browser.sh` (QtWebKit) |
| Web service | `lighttpd.service` |
| Reserved autostart script | `/etc/init.d/autorun.sh` |
| Qt version | Qt 5.15 |
| Qt platform plugins | `/usr/lib/plugins/platforms` |

---

## 2. Step 1: Handling the Default Desktop

This chapter only deals with the factory Matrix, lighttpd, and Weston. Once the desktop policy is decided, configure your own application in Chapter 3.

### 2.1 Disabling Only Matrix and lighttpd (Keep Weston)

**Applies when:** You want to keep Weston as the display server and replace Matrix with your own Qt/Wayland program.

Matrix is the factory demo interface: `lighttpd` serves web pages and `matrix-browser` (QtWebKit) displays `127.0.0.1` full screen.

```shell
#
systemctl disable --now matrix.service

#
systemctl disable --now lighttpd.service
```

Verification:

```shell
systemctl is-enabled matrix.service lighttpd.service
ps -ef | grep -E "matrix-browser|lighttpd" | grep -v grep
```

> After this section, Weston is still running and the screen keeps the Weston background. You can directly configure your own Qt program next (3.2.2).
>

### 2.2 Disabling Matrix, lighttpd, and Weston (Command Line Only)

**Applies when:** Background programs only, Qt eglfs direct rendering, or no GUI at all.

> Disable Matrix before Weston; otherwise `matrix-browser` will repeatedly restart because it cannot connect to Wayland.
>

```shell
# 1.

systemctl disable --now matrix.service
systemctl disable --now lighttpd.service

# 2.

systemctl stop weston@root.service

# 3.

systemctl mask weston@root.service
```

Verification:

```shell
systemctl is-enabled matrix.service lighttpd.service
systemctl is-enabled weston@root.service     #
ps -ef | grep -E "weston|matrix-browser|lighttpd" | grep -v grep
```

> `mask` creates `/etc/systemd/system/weston@root.service -> /dev/null`. `mask` affects subsequent boots only; to stop Weston immediately in the current session, still run `systemctl stop weston@root.service` first.
>

If you also want to disable the udev rule (choose one of the two options; suitable for projects that will never use Weston):

```shell
mv /etc/udev/rules.d/71-weston-drm.rules /root/
udevadm control --reload-rules
```

### 2.3 Restoring the Factory Desktop

Start in the order "Web service first, then Weston, finally Matrix":

```shell
# 1.

systemctl unmask weston@root.service
systemctl enable matrix.service lighttpd.service

# 2.

systemctl start lighttpd.service

# 3.

systemctl start weston@root.service
i=0; while [ ! -S /run/user/0/wayland-0 ] && [ $i -lt 100 ]; do
    sleep 0.2; i=$((i+1))
done

# 4.

systemctl start matrix.service
```

> `enable` only restores autostart at boot and does not start the service immediately. If the Matrix page shows a connection failure after restoration, `lighttpd` is usually not running yet; rerun the commands above in order.
>

If you previously moved away the udev rule, restore it:

```shell
mv /root/71-weston-drm.rules /etc/udev/rules.d/
udevadm control --reload-rules
```

---

## 3. Step 2: Configuring Application Autostart

### 3.1 Choosing Between the Two Methods

| Method | Scenario | Automatic Restart | Log View | Recommendation |
| --- | --- | --- | --- | --- |
| Custom systemd service | Mass production, formal projects | Yes (`Restart=`) | `journalctl -u` | **Recommended** |
| Forlinx reserved `autorun.sh` | Quick verification, single program | No | System log | Temporary |

For production projects, use the systemd service method in 3.2 directly.

### 3.2 Method A: Custom systemd Service (Recommended)

#### 3.2.1 Background Program (No GUI)

**Step 1: Prepare the program**

For example, place the program at `/opt/myapp/myapp`:

```shell
chmod +x /opt/myapp/myapp
```

**Step 2: Create the service file** `/etc/systemd/system/myapp.service`

```properties
[Unit]
Description=My Application
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/opt/myapp
ExecStart=/opt/myapp/myapp
Restart=on-failure
RestartSec=2
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

**Step 3: Enable and start**

```shell
systemctl daemon-reload
systemctl enable myapp.service
systemctl start myapp.service
```

**Step 4: Verify**

```shell
systemctl status myapp.service --no-pager
journalctl -u myapp.service -b --no-pager
reboot      #
```

#### 3.2.2 Qt / Wayland Graphical Program

**Prerequisite:** Weston must remain running (see 2.1 for the desktop policy).

A graphical program must wait until Weston is ready and explicitly set the Wayland environment variables (systemd does not load scripts under `/etc/profile.d`). Linux 5.4.70 uses:

| Environment Variable | Value |
| --- | --- |
| `XDG_RUNTIME_DIR` | `/run/user/0` |
| `WAYLAND_DISPLAY` | `wayland-0` |
| `QT_QPA_PLATFORM` | `wayland` |

**Service example** `/etc/systemd/system/myqtapp.service`

```properties
[Unit]
Description=My Qt Application
After=weston@root.service
Wants=weston@root.service

[Service]
Type=simple
User=root
Group=root
Environment=XDG_RUNTIME_DIR=/run/user/0
Environment=WAYLAND_DISPLAY=wayland-0
Environment=QT_QPA_PLATFORM=wayland
WorkingDirectory=/opt/myapp
ExecStartPre=/bin/sh -c 'i=0; while [ ! -S /run/user/0/wayland-0 ] && [ $i -lt 100 ]; do sleep 0.2; i=$((i+1)); done; [ -S /run/user/0/wayland-0 ]'
ExecStart=/opt/myapp/myqtapp
Restart=on-failure
RestartSec=2
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

> In 5.4.70, `weston@root.service` is `Type=simple` and does not wait for Weston initialization to complete, so `ExecStartPre` is added to wait for `/run/user/0/wayland-0` to appear.
>

Enable:

```shell
systemctl daemon-reload
systemctl enable myqtapp.service
systemctl start myqtapp.service
```

**Full-screen display**

+ Qt Widgets: call `showFullScreen()`;
+ Qt Quick/QML: set `visibility: Window.FullScreen` or call `showFullScreen()`;

**Qt WebEngine Applications**

For applications using Qt WebEngine, add the following to the service:

```properties
Environment=QTWEBENGINE_DISABLE_SANDBOX=1
Environment=QTWEBENGINE_CHROMIUM_FLAGS=--disable-pinch
```

> The 5.4.70 Matrix browser uses QtWebKit and does not read these variables; however the image includes the Qt WebEngine 5.15 runtime libraries, so self-built WebEngine applications work normally.
>

#### 3.2.3 Common Service Management Commands

| Operation | Command |
| --- | --- |
| Reload unit files | `systemctl daemon-reload` |
| Enable at boot | `systemctl enable myapp.service` |
| Disable at boot | `systemctl disable myapp.service` |
| Start now | `systemctl start myapp.service` |
| Stop now | `systemctl stop myapp.service` |
| Disable and stop | `systemctl disable --now myapp.service` |
| Check status | `systemctl status myapp.service` |
| View logs | `journalctl -u myapp.service -b --no-pager` |
| Check boot order | `systemd-analyze critical-chain myapp.service` |

#### 3.2.4 Precautions

1. **User:** Weston runs as root; the Wayland socket is `/run/user/0/wayland-0`, owned by root, with `/run/user/0` mode 0700 and socket mode `srwxr-xr-x root:root`. Use `User=root` for application services as well. With another user, changing only `/run/user/0` permissions still fails to connect (EACCES) because the socket has no write permission for others; run both `chmod o+x /run/user/0` and `setfacl -m u:<username>:rw /run/user/0/wayland-0` (or `chmod 0777 /run/user/0/wayland-0`). The socket is recreated when Weston restarts, so authorization must be reapplied after each boot.
2. **Runtime directory:** `XDG_RUNTIME_DIR=/run/user/0` is root's runtime directory; if `User` is changed to a non-root user, use that user's own directory (for example `/run/user/<UID>`).
3. **Working directory:** Relative paths read by the program depend on `WorkingDirectory`; prefer absolute paths throughout.
4. **Type:** Use `Type=simple` for foreground programs; use `Type=forking` only when the program forks itself into the background. Do not append `&` to a `Type=simple` program.
5. **Automatic restart:** `Restart=on-failure` together with `RestartSec` is recommended to avoid filling logs with rapid restarts.
6. **Network dependency:** If the program requires networking, add `After=network-online.target` and `Wants=network-online.target` in `[Unit]`.
7. **UTF-8 locale:** If Qt logs show `Detected locale 'C' ... Qt depends on a UTF-8 locale`, add `Environment=LANG=en_US.UTF-8` and `Environment=LC_ALL=en_US.UTF-8` to the service. This warning does not affect program execution.

### 3.3 Method B: Forlinx Reserved `autorun.sh`

**Applies when:** Quick verification or launching a single simple program.

+ Script: `/etc/init.d/autorun.sh`
+ Service: `autorun.service` (already enabled, `ExecStart=/etc/init.d/autorun.sh`)

> **Important:** `autorun.service` does not set `Type=`, so systemd treats it as `Type=simple`; it also does not set `RemainAfterExit=` (default `no`) or `KillMode=` (default `control-group`). The script is the service's main process; once it exits with `exit 0`, systemd kills all processes in the same cgroup according to `control-group`. **Programs launched in the background with `&` are killed as well, so autostart does not actually work.** The script must stay running using `wait`, or add `RemainAfterExit=yes` as in 3.3.1.
>

Edit `/etc/init.d/autorun.sh`:

```shell
#!/bin/sh

#
/opt/myapp/myapp &

#
export XDG_RUNTIME_DIR=/run/user/0
export WAYLAND_DISPLAY=wayland-0
export QT_QPA_PLATFORM=wayland

i=0
while [ ! -S /run/user/0/wayland-0 ] && [ $i -lt 100 ]; do
    sleep 0.2
    i=$((i+1))
done

/opt/myapp/myqtapp &

#
#
wait
```

Make sure it is executable after saving:

```shell
chmod +x /etc/init.d/autorun.sh
```

> `autorun.service` has `After=basic.service X.service thermal-zone-init.service` and does not wait for Weston; graphical programs must wait for the socket themselves as shown above.
>

**Pros and Cons**

| Advantages | Disadvantages |
| --- | --- |
| Simple to modify, no new unit required | No automatic restart after a crash |
| Preset entry point for quick verification | No dependency control or resource limits |
| — | Script must stay running (`wait`) |

#### 3.3.1 Letting the Script Exit Immediately After Launch (Optional)

If you want to keep launching programs in the background with `&` and have the script exit immediately, add a drop-in for `autorun.service`:

```shell
mkdir -p /etc/systemd/system/autorun.service.d
cat > /etc/systemd/system/autorun.service.d/override.conf <<'EOF'
[Service]
RemainAfterExit=yes
EOF
systemctl daemon-reload
```

In this way the service stays `active (exited)` after the main script exits, systemd does not clean up the service cgroup, and background programs keep running; `systemctl stop autorun.service` still terminates them according to `KillMode=control-group`. Note that systemd no longer tracks the state of background programs in this mode, and the service still shows `active (exited)` even if a program crashes.

---

## 4. Typical Scenarios: From Zero to Running

This chapter gives the complete sequence for each scenario. Desktop commands come from Chapter 2 and service templates from Chapter 3; only the essential steps are kept here to avoid repetition.

### 4.1 Scenario A: Background Program Only

**Goal:** No GUI; run only your own background program.

```shell
# 1.

systemctl disable --now matrix.service
systemctl disable --now lighttpd.service
systemctl stop weston@root.service
systemctl mask weston@root.service

# 2.

# 3.

systemctl daemon-reload
systemctl enable --now myapp.service

# 4.

systemctl status myapp.service --no-pager
journalctl -u myapp.service -b --no-pager
```

### 4.2 Scenario B: Replacing Matrix with Your Own Qt Program (Recommended for Production)

**Goal:** Disable Matrix but keep Weston so your Qt program displays full screen.

```shell
# 1.

systemctl disable --now matrix.service
systemctl disable --now lighttpd.service

# 2.

# 3.

systemctl daemon-reload
systemctl enable --now myqtapp.service

# 4.

systemctl status myqtapp.service --no-pager
ps -ef | grep myqtapp | grep -v grep
```

> Weston is started automatically by udev; do not run `systemctl enable weston@root.service`.
>

### 4.3 Scenario C: Keeping Matrix and Adding a Background Program

**Goal:** Keep the factory UI unchanged and add one background service.

```shell
# 1.

# 2.

# 3.

systemctl daemon-reload
systemctl enable --now myapp.service

# 4.

systemctl status myapp.service --no-pager
journalctl -u myapp.service -b --no-pager
```

### 4.4 Scenario D: Qt eglfs Direct Rendering (Without Weston)

**Goal:** Do not use Weston; let the Qt program take over DRM display directly.

```shell
# 1.

systemctl disable --now matrix.service
systemctl disable --now lighttpd.service
systemctl stop weston@root.service
systemctl mask weston@root.service

# 2.

#
#    [Service]

#    Environment=QT_QPA_PLATFORM=eglfs

#    ExecStart=/opt/myapp/myqtapp

# 3.

ls /usr/lib/plugins/platforms/libqeglfs.so

# 4.

systemctl daemon-reload
systemctl enable --now myqtapp.service
```

> eglfs takes exclusive ownership of the DRM device and must run only when Weston is completely stopped, otherwise errors such as `Could not create the DRM device` occur.
>

---

## 5. Baking Changes into the Flash Image

Modifications made directly on the board apply only to that board. For mass production, modify the SDK and repackage.

### 5.1 SDK Build Flow

The 5.4.70 SDK directly packages the `OK8MP-linux-fs/rootfs/` directory; modify that directory:

```shell
cd OK8MP-linux-sdk

# 1.

#    OK8MP-linux-fs/rootfs/etc/systemd/system/myapp.service

#    OK8MP-linux-fs/rootfs/etc/systemd/system/multi-user.target.wants/myapp.service

#    OK8MP-linux-fs/rootfs/opt/myapp/myapp

#
#    OK8MP-linux-fs/rootfs/etc/systemd/system/multi-user.target.wants/matrix.service

#    OK8MP-linux-fs/rootfs/etc/systemd/system/multi-user.target.wants/lighttpd.service

#
#

# 2.

cd OK8MP-linux-fs/rootfs/etc/systemd/system/multi-user.target.wants
ln -sf /etc/systemd/system/myapp.service myapp.service
cd -

# 3.

./build.sh mkfw
#
```

> In `tools/fakeroot.fs`, the ext4 partition size is fixed by default at 7864320 KB (about 7.5 GB); the 1 GB RAM version uses `./build.sh mkfw 1G` (6815744 KB). Make sure your added files do not exceed this size.
>

---

## 6. Verification and Troubleshooting

### 6.1 Verifying Autostart

```shell
#
systemctl is-enabled myapp.service

#
systemctl status myapp.service --no-pager

#
journalctl -u myapp.service -b --no-pager

#
ps -ef | grep myapp | grep -v grep

#
systemd-analyze critical-chain myapp.service
```

Run the commands above again after reboot to confirm.

### 6.2 Common Issues

| Symptom | Cause | Solution |
| --- | --- | --- |
| Works manually but fails at boot | Missing environment variables / different working directory | Set `Environment=` and `WorkingDirectory=` in the unit |
| Graphical program exits immediately after launch | Weston not ready or wrong `WAYLAND_DISPLAY` | Check Weston status; wait for `/run/user/0/wayland-0` (see 3.2.2) |
| Image/background still visible after disabling Matrix | Weston still running | Disable Weston as in 2.2 |
| Weston reappears after reboot | Restarted by udev rule | Use `systemctl mask weston@root.service` or disable the udev rule (see 2.2) |
| Service restarts continuously | Program crash / dependency not ready | Check `journalctl -u`; adjust `RestartSec` and add wait logic |
| Qt program shows a black or corrupted screen | Conflict between eglfs and Weston | Choose one: keep Weston for Wayland programs; stop Weston first for eglfs programs (see 4.4) |
| Unit changes have no effect | `daemon-reload` not run | Run `systemctl daemon-reload` and restart the service |
| Board changes lost after reflashing/updating the image | Changes existed only on the board, not baked into the image | Bake into the image as in Chapter 5 |
| Login prompt appears on screen | `getty@tty1` is running | Optionally run `systemctl disable getty@tty1.service` (keep serial getty for debugging) |
| Program launched with `&` in `autorun.sh` does not run | Script ends with `exit 0` and systemd cleans up the control group | Keep the script running with `wait`, or set `RemainAfterExit=yes` (see 3.3) |
| Non-root user cannot connect to Wayland | socket owned by root mode 0755, directory mode 0700 | `chmod o+x /run/user/0` + `setfacl`/`chmod 0777` on the socket (see 3.2.4) |
| `systemctl --failed` shows `imx8-isp.service` failed | ISP/camera not used or ISP firmware not loaded | Does not affect autostart; ignore if camera is unused |

---

**End of Document**
