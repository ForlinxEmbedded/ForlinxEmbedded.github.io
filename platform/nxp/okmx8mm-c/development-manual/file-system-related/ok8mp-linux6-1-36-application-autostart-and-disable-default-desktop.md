# OK8MP Linux 6.1.36 Application Autostart and Disabling the Default Desktop Configuration Guide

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
| 24/11/2026 | V1.0 | Initial Version |

## Overview

This document describes how to configure an arbitrary power-on autostart program using systemd on the OKMX8MP Linux 6.1.36 system, and how to disable or restore the factory default desktop (Matrix GUI / lighttpd / Weston).

---

## 1. Overview and Reading Guide

### 1.1 Scope of This Manual

This manual applies only to the **Linux 6.1.36** factory image and covers three topics:

1. Disabling or keeping the factory default desktop (Matrix GUI / lighttpd / Weston);
2. Autostarting your own application (background program or Qt graphical program);
3. Baking the configuration into the flash image for mass production.

> The Weston startup mechanism, Wayland variables, Matrix browser implementation, and baking procedure differ in Linux 5.4.70. Refer to *[OK8MP-Linux5.4.70-Application Autostart and Disabling the Default Desktop Configuration Guide](https://forlinx-book.yuque.com/okypkp/rca4it/sfpuxvmgcdvtbkq5)* and do not mix commands from the two manuals.
>

Check the system version:

```shell
uname -a                  #
systemctl --version       #
cat /etc/issue            #
```

### 1.2 Factory Default Boot Chain

`default.target` points to `graphical.target`:

```plain
systemd (default.target -> graphical.target)
 ├─ weston.socket             (/run/wayland-0)
 ├─ weston.service            (tty7, /usr/bin/weston,
 ├─ default.target.wants/parsec.service
 ├─ multi-user.target
 │    ├─ matrix.service       -> /usr/bin/matrix-browser.sh
 │    ├─ lighttpd.service
 │    ├─ autorun.service      -> /etc/autorun.sh (After=basic.service weston.service)
 │    ├─ autoconfig.service   -> /etc/autoconfig.sh (
 │    ├─ bluetooth.service / obex.service
 │    ├─ gpuconfig.service / imx8-isp.service
 │    └─ connman、systemd-networkd、avahi、atd、crond、nfs、ofono、ntpd、...
 └─ rc-local.service          -> /etc/rc.local
```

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
| Bake changes into the mass-production image | Modify the overlay and rebuild | Chapter 5 |
| Boot failure troubleshooting | Check status, logs, and dependency chain | Chapter 6 |

### 1.4 Key Paths and Parameters

| Item | Linux 6.1.36 |
| --- | --- |
| init system | systemd 253 |
| Default boot target | `graphical.target` |
| Weston version | 11 |
| Weston startup | `graphical.target` starts `weston.service` with `weston.socket` |
| Wayland socket | `/run/wayland-0` (owner `weston`, group `wayland`, mode 0775) |
| Default desktop program | `matrix.service` -> `/usr/bin/matrix-browser.sh` (Qt WebEngine) |
| Web service | `lighttpd.service` |
| Reserved autostart script | `/etc/autorun.sh` |
| Qt version | Qt 6.5 |
| Qt platform plugins | `/usr/lib/plugins/platforms` |

---

## 2. Step 1: Handling the Default Desktop

This chapter only deals with the factory Matrix, lighttpd, and Weston. Once the desktop policy is decided, configure your own application in Chapter 3.

### 2.1 Disabling Only Matrix and lighttpd (Keep Weston)

**Applies when:** You want to keep Weston as the display server and replace Matrix with your own Qt/Wayland program.

Matrix is the factory demo interface: `lighttpd` serves web pages and `matrix-browser` (Qt WebEngine) displays `127.0.0.1` full screen.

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

> Disable Matrix before Weston; otherwise `matrix-browser` will repeatedly restart.
>

```shell
# 1.

systemctl disable --now matrix.service
systemctl disable --now lighttpd.service

# 2.

systemctl disable --now weston.service

# 3.

systemctl mask weston.service

# 4.

systemctl disable --now weston.socket
```

If you only need the command line and no graphical service at all, you can also switch the default target:

```shell
systemctl set-default multi-user.target
```

Verification:

```shell
systemctl is-enabled matrix.service lighttpd.service weston.service weston.socket
ps -ef | grep -E "weston|matrix-browser|lighttpd" | grep -v grep
```

> In 6.1.36, `matrix.service` belongs to `multi-user.target`, so `set-default multi-user.target` **does not** disable Matrix GUI; you still need `systemctl disable matrix.service`.
>

### 2.3 Restoring the Factory Desktop

Start in the order "Web service first, then Weston, finally Matrix":

```shell
# 1.

systemctl unmask weston.service
systemctl unmask weston.socket
systemctl unmask lighttpd.service     #
systemctl enable weston.service weston.socket
systemctl enable matrix.service lighttpd.service

# 2.

systemctl set-default graphical.target

# 3.

systemctl start lighttpd.service
systemctl start weston.service matrix.service
```

> `enable` only restores autostart at boot and does not start the service immediately. If the Matrix page shows a connection failure after restoration, `lighttpd` is usually not running yet; rerun the commands above in order.
>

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

A graphical program must wait until Weston is ready and explicitly set the Wayland environment variables (systemd does not load scripts under `/etc/profile.d`). Linux 6.1.36 uses:

| Environment Variable | Value |
| --- | --- |
| `XDG_RUNTIME_DIR` | `/run/user/0` |
| `WAYLAND_DISPLAY` | `/run/wayland-0` |
| `QT_QPA_PLATFORM` | `wayland` |

**Service example** `/etc/systemd/system/myqtapp.service`

```properties
[Unit]
Description=My Qt Application
After=weston.service
Wants=weston.service

[Service]
Type=simple
User=root
Group=root
Environment=XDG_RUNTIME_DIR=/run/user/0
Environment=WAYLAND_DISPLAY=/run/wayland-0
Environment=QT_QPA_PLATFORM=wayland
WorkingDirectory=/opt/myapp
ExecStart=/opt/myapp/myqtapp
Restart=on-failure
RestartSec=2
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

> `weston.service` is `Type=notify` (Weston includes `systemd-notify.so`), so `After=weston.service` guarantees Weston is fully ready before the application starts; no extra wait is needed.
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

> These variables apply only to Qt WebEngine programs; the Matrix browser in Linux 6.1.36 is also based on Qt WebEngine.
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

1. **User and socket permissions:** The Weston process runs as root; `/run/wayland-0` is created by `weston.socket` with owner `weston`, group `wayland`, and mode 0775. Use `User=root` for application services as well; if another user is used, add that user to the `wayland` group.
2. **Runtime directory:** `XDG_RUNTIME_DIR=/run/user/0` is root's runtime directory; if `User` is changed to a non-root user, use that user's own directory (for example `/run/user/<UID>`).
3. **Working directory:** Relative paths read by the program depend on `WorkingDirectory`; prefer absolute paths throughout.
4. **Type:** Use `Type=simple` for foreground programs; use `Type=forking` only when the program forks itself into the background. Do not append `&` to a `Type=simple` program.
5. **Automatic restart:** `Restart=on-failure` together with `RestartSec` is recommended to avoid filling logs with rapid restarts.
6. **Network dependency:** If the program requires networking, add `After=network-online.target` and `Wants=network-online.target` in `[Unit]`.
7. **UTF-8 locale:** If Qt logs show `Detected locale 'C' ... Qt depends on a UTF-8 locale`, add `Environment=LANG=en_US.UTF-8` and `Environment=LC_ALL=en_US.UTF-8` to the service. This warning does not affect program execution.

### 3.3 Method B: Forlinx Reserved `autorun.sh`

**Applies when:** Quick verification or launching a single simple program.

+ Script: `/etc/autorun.sh`
+ Service: `autorun.service` (already enabled, `ExecStart=/etc/autorun.sh`, `After=basic.service weston.service`)

> **Important:** `autorun.service` does not set `Type=`, so systemd treats it as `Type=simple`; it also does not set `RemainAfterExit=` (default `no`) or `KillMode=` (default `control-group`). The script is the service's main process; once it exits with `exit 0`, systemd kills all processes in the same cgroup according to `control-group`. **Programs launched in the background with `&` are killed as well, so autostart does not actually work.** The script must stay running using `wait`, or add `RemainAfterExit=yes` as in 3.3.1.
>

Edit `/etc/autorun.sh`:

```shell
#!/bin/sh

export XDG_RUNTIME_DIR=/run/user/0
export WAYLAND_DISPLAY=/run/wayland-0
export QT_QPA_PLATFORM=wayland

#
/opt/myapp/myapp &

#
/opt/myapp/myqtapp &

#
#
wait
```

Make sure it is executable after saving:

```shell
chmod +x /etc/autorun.sh
```

> `autorun.service` already has `After=weston.service`, so graphical programs normally do not need to wait for the socket themselves.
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
systemctl disable --now weston.service
systemctl mask weston.service
systemctl disable --now weston.socket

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

> Weston is started automatically by `graphical.target`; no additional enable step is needed.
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
systemctl disable --now weston.service
systemctl mask weston.service
systemctl disable --now weston.socket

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

In 6.1.36, every `build.sh rootfs` re-extracts the original rootfs image, so **modifying `ok-mx8mp-c-fs/` directly will be lost on the next build**. Modify `overlay_8mp/` instead:

```shell
cd OK8MP-linux-sdk

# 1.

#    overlay_8mp/etc/systemd/system/myapp.service

#    overlay_8mp/opt/myapp/myapp

# 2.

mkdir -p overlay_8mp/etc/systemd/system/multi-user.target.wants
ln -sf /etc/systemd/system/myapp.service \
       overlay_8mp/etc/systemd/system/multi-user.target.wants/myapp.service

# 3.

rm -f overlay_8mp/etc/systemd/system/multi-user.target.wants/matrix.service

# 4.

#
ln -sf /dev/null overlay_8mp/etc/systemd/system/lighttpd.service

# 5.

#
ln -sf /dev/null overlay_8mp/etc/systemd/system/weston.service
ln -sf /dev/null overlay_8mp/etc/systemd/system/weston.socket
#
ln -sfn /lib/systemd/system/multi-user.target \
        overlay_8mp/etc/systemd/system/default.target

# 6.

#
#    build_image

#
#
./build.sh kernel
#
./build.sh rootfs
./build.sh image
#
#
# mdir -i images/boot.img ::/

```

> The 6.1.36 `build_rootfs` flow is: extract `forlinx-image-qt6-full-*.rootfs.tar.zst` -> delete the original `boot` and `lib/modules/6.1.36*` -> overlay `overlay_8mp/` using `rsync` -> generate `images/rootfs.ext4`. Therefore **overlay_8mp is the recommended place to make changes**.
>
> Note: `rsync` overlay can only add or overwrite files, **not delete files already present in the original rootfs**. The original rootfs already enables `lighttpd.service`, `weston.service`, and `weston.socket`, so disable them by masking with `/etc/systemd/system/<unit> -> /dev/null` rather than deleting symlinks in the overlay (the original `/etc/systemd/system/*.wants/` links still exist).
>
> Only the `matrix.service` unit file and its enable symlink come from the overlay (they do not exist in the original rootfs), so deleting the link in the overlay works for Matrix.
>
> To restore the default boot: first restore the Matrix enable symlink deleted in step 3 with `ln -sf /lib/systemd/system/matrix.service overlay_8mp/etc/systemd/system/multi-user.target.wants/matrix.service` (and confirm `overlay_8mp/lib/systemd/system/matrix.service` still exists; if the SDK is a git repository you can also use `git checkout -- overlay_8mp/etc/systemd/system/multi-user.target.wants/matrix.service`), then remove the corresponding mask symlinks (`lighttpd.service`, `weston.service`, `weston.socket`) and the `default.target` override symlink from the overlay, and rebuild.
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
| Graphical program exits immediately after launch | Weston not ready or wrong `WAYLAND_DISPLAY` | Check Weston status; 6.1.36 uses `/run/wayland-0` (see 3.2.2) |
| Image/background still visible after disabling Matrix | Weston still running | Disable Weston as in 2.2 |
| Weston is started again after being stopped | Activated by `weston.socket` | `systemctl mask weston.service`; optionally disable `weston.socket` (see 2.2) |
| Matrix still starts after switching to multi-user | matrix belongs to `multi-user.target` | Run `systemctl disable matrix.service` separately (see 2.2) |
| Service restarts continuously | Program crash / dependency not ready | Check `journalctl -u`; adjust `RestartSec` and add wait logic |
| Qt program shows a black or corrupted screen | Conflict between eglfs and Weston | Choose one: keep Weston for Wayland programs; stop Weston first for eglfs programs (see 4.4) |
| Unit changes have no effect | `daemon-reload` not run | Run `systemctl daemon-reload` and restart the service |
| Board changes lost after reflashing/updating the image | Changes existed only on the board, not baked into the image | Bake into the image as in Chapter 5 |
| Login prompt appears on screen | `getty@tty1` is running | Optionally run `systemctl disable getty@tty1.service` (keep serial getty for debugging) |
| `systemctl --failed` shows parsec / tee-supplicant / systemd-networkd-wait-online failed | Factory image does not use the feature or no network is connected; normal | Does not affect autostart; ignore when unused |
| Program launched with `&` in `autorun.sh` does not run | Script ends with `exit 0` and systemd cleans up the control group | Keep the script running with `wait`, or set `RemainAfterExit=yes` (see 3.3) |

---

****
