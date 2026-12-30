# OKT153-S Adding a Boot-Time Service to the File System (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT153-C platforms running Linux 5.10.198. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This document describes common auto-start modifications in the file system of the OKT153-C development board; users can refer to it for operation.

## I. Changing the Default User and Password

T153 has two default users: `root` (password `root`) and the regular user `forlinx` (password `forlinx`). The `forlinx` user is created by the boot auto-start service `/etc/init.d/S98user`. This service is not visible on the development board and must be inspected in the source tree.

### Adding a Regular User

Enter the source directory `OK153-linux-sdk` and open `buildroot/buildroot-202205/board/forlinx/fs-overlay/etc/init.d/S98user`, whose content is as follows:

```text
#! /bin/sh

case "$1" in
start)

mkdir -p /home/forlinx
adduser forlinx -u 1000 -k /etc/skel -h /home/forlinx << EOF
forlinx
forlinx

EOF
chown forlinx -R /home/forlinx

rm /etc/init.d/S98user
sync
;;
stop)
;;
restart|reload)
$0 stop
$0 start
;;
*)
echo "Usage: $0 {start|stop|restart}"
exit 1
esac
```

As you can see, when this boot service runs:

1. It first runs `mkdir` to create the user directory `/home/forlinx`.

2. It creates the `forlinx` user with UID=1000, home directory `/home/forlinx`, and skeleton directory `/etc/skel`, feeding the password twice automatically through a here-doc.

3. It uses `chown` to change the owner of `/home/forlinx` and all files and subdirectories inside it to `forlinx`.

4. It deletes the service itself so that it runs only once on the first boot, preserving the changes above.

Using this method, you can create any regular user you want by replacing the user name and password in the code above.

### Changing the root User Password

Similarly, you can change the `root` user password by adding the following line just before `rm /etc/init.d/S98user`:

```text
passwd root << END
newpasswd
newpasswd

END
```

After modifying, perform a full build or build only the file system, then flash the image. Log in via SSH to verify that the new user or the new root password has taken effect.

## II. Changing the Hostname

### Method 1:

The hostname is configured in Buildroot. Let's trace it:

In `buildroot/buildroot-202205/package/skeleton-init-common/skeleton-init-common.mk`, you can see

```text
echo "$(SKELETON_INIT_COMMON_HOSTNAME)" > $(TARGET_DIR)/etc/hostname
```

which writes the content of `out/t153/okt153_emmc/buildroot/buildroot/target/etc/hostname`; `SKELETON_INIT_COMMON_HOSTNAME` comes from

```text
SKELETON_INIT_COMMON_HOSTNAME = $(call qstrip,$(BR2_TARGET_GENERIC_HOSTNAME))
```

`BR2_TARGET_GENERIC_HOSTNAME`, which comes from the file system configuration file, such as `buildroot/buildroot-202205/configs/OKT153-S-Linux_defconfig`:

```text
BR2_TARGET_GENERIC_HOSTNAME="OKT153"
```

Therefore, simply open `buildroot/buildroot-202205/configs/OKT153-S-Linux_defconfig` or `OKT153-S-Linux-nand_defconfig` and change the value after `BR2_TARGET_GENERIC_HOSTNAME` to the desired hostname.

### Method 2:

A simpler method is to add a new `hostname` file in `buildroot/buildroot-202205/board/forlinx/fs-overlay/etc/` containing the desired hostname. (Because the hostname is read early, before boot services, adding `echo "hostname" > /etc/hostname` inside `/etc/init.d/S98user` requires an extra reboot to take effect.)

### Verification

After modifying, build and flash the image; the default hostname shown on the debug serial console changes.

## III. Adding a Boot Auto-Start Script

### Boot Auto-Start Flow

Sometimes we need a boot auto-start script to run certain processes. Let's first review the auto-start flow.

In the file system, the first entry is `/etc/inittab`, which launches several child processes; generally we do not modify `inittab`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/file-system/okt153-s-boot-service-linux5-10-198/1782099794679_36d43576_5220_422d_8946_2d6a1b9b4385.png)

Here `::sysinit:/etc/init.d/rcS` is the commonly used boot script. We can also add other scripts to run. Let's open `rcS` at `buildroot/buildroot-202205/package/initscripts/init.d/rcS`:

```text
#!/bin/sh

# Start all init scripts in /etc/init.d
# executing them in numerical order.
#
for i in /etc/init.d/S??* ;do

# Ignore dangling symlinks (if any).
[ ! -f "$i" ] && continue

case "$i" in
*.sh)
# Source shell script for speed.
(
trap - INT QUIT TSTP
set start
. $i
)
;;
*)
# No sh extension, so fork subprocess.
$i start
;;
esac
done

if [ -e "/proc/sunxi_timestamp" ]; then
BOOT_TOTAL_TIME=$(cat /proc/sunxi_timestamp)
result=$(( $BOOT_TOTAL_TIME / 24000 ))
echo "boot total use $result ms"
fi
```

As you can see, `rcS` uses a `for` loop to run services starting with `S` in sequence; the user/password service modified earlier is one of them. Run `ls /etc/init.d/` on the board to view them. These services run in ascending numerical order after `S`. You can add a new service, or directly add new commands or scripts for auto-start.

### Adding an Auto-Start Script

First let's add an auto-start script, which can be placed before or after services depending on the required execution time. Modify `buildroot/buildroot-202205/package/initscripts/init.d/rcS` directly, for example by adding the line `/autorun.sh &` after the `for` loop:

Then add the `autorun.sh` script in `buildroot/buildroot-202205/board/forlinx/fs-overlay/`; here is an example that toggles an LED:

```text
#! /bin/sh
echo 0 > /sys/class/leds/user0/brightness
sleep 1
echo 1 > /sys/class/leds/user0/brightness
```

Grant execute permission to the script:

```text
chmod +x buildroot/buildroot-202205/board/forlinx/fs-overlay/autorun.sh
```

### Adding a Service

You can also write a new service without modifying `rcS` by directly adding a new service `S45autorun`.

```text
vi buildroot/buildroot-202205/board/forlinx/fs-overlay/etc/init.d/S45autorun
#edit the content as follows
#!/bin/sh
case "$1" in
        start|"")
                sleep 1000 &
                ;;
        stop)
                printf "Stopping sleep "
                killall sleep 1000 &
                [ $? -eq 0 ] && echo "OK" || "FAIL"
                ;;
        restart|reload)
                "$0" stop
                "$0" start
                ;;
        *)
                echo "Usage: $0 {start|stop|restart}"
                exit 1
                ;;
esac
```

Here is an example process that waits for 1000 seconds:

Modify permissions:

```text
chmod 775 buildroot/buildroot-202205/board/forlinx/fs-overlay/etc/init.d/S45autorun
```

### Verification

Build the image. If you modified `rcS`, delete and rebuild `initscripts`; if `rcS` was not modified, you can skip the delete command.

```text
rm -rf
./build.sh rootfs
./build.sh pack
```

Flash the image. After adding the auto-start script as shown above, the `user0` LED turns on for one second at boot and then turns off. After adding the service as shown, a background process with `sleep 1000` appears right after boot.

## IV. Auto-Starting Applications

Auto-start applications fall into two categories: applications that do not require a display, which can be implemented by adding a script or service as described above, and Qt programs that require a display, which require replacing the existing desktop service.

We mainly discuss replacing the desktop with an auto-start Qt program. UI programs, including the desktop and Qt applications, all rely on the `S40weston` service and must run after it, otherwise they cannot start. Our desktop service is `S42matrix-browser`; you can modify this service directly, or trim it and add a new service.

You can modify `S42matrix-browser` directly, with the drawback that the `matrix-browser` program remains built and simply does not run. Alternatively, you can completely trim `matrix-browser` and write a new service, with the drawback of a longer build time.

### Direct Modification Method:

How is the `S42matrix-browser` service implemented? From `buildroot/buildroot-202205/package/forlinx/matrix-browser/matrix-browser.mk`, we see that when `matrix-browser` is built, `./platform/thirdparty/forlinx/matrix-browser/S42matrix-browser` is copied into the file system. Inspecting the contents of `S42matrix-browser`, it declares some variables and loads environment variables before launching the desktop process. You can modify the contents of `S42matrix-browser` directly.

### Trimming Method:

Run `./build.sh buildroot_menuconfig` to open the graphical configuration interface, search for and disable `BR2_PACKAGE_MATRIX_BROWSER`, then run `./build.sh buildroot_saveconfig` to save the change. Next, follow the method in Chapter III to add a new service in `buildroot/buildroot-202205/board/forlinx/fs-overlay/etc/init.d/`.

Taking `fltest_qt_4g` as an example, whether you modify `S42matrix-browser` directly or add a new service `S42boot4g`, you can refer to the following content:

```text
#!/bin/sh
#load the Qt environment variables
source /etc/profile.d/qtenv.sh
export XDG_RUNTIME_DIR=${XDG_RUNTIME_DIR:-/var/run}
start() {
  #run the program
  /usr/bin/fltest_qt_4g &
}

stop() {
printf "Stopping 4G"
# stop the program
killall fltest_qt_4g &
[ $? -eq 0 ] && echo "OK" || "FAIL"
}

restart() {
stop
sleep 1
start
}
case "$1" in
start|stop|restart|reload)
"$1";;
*)
echo "Usage: $0 {start|stop|restart|reload}"
exit 1
esac
```

### Building the Image

If you trim the `matrix-browser` program, clean previously generated build files; this takes longer.

```text
cd buildroot/buildroot-202205
make clean
cd -
./build.sh rootfs
./build.sh pack
```

If you do not trim the `matrix-browser` program, you can save build time.

```text
rm out/t153/okt153_emmc/buildroot/buildroot/build/matrix-browser-1.0/ -rf
./build.sh rootfs
./build.sh pack
```

After flashing and booting, the screen shows the default 4G or other program instead of the desktop.
