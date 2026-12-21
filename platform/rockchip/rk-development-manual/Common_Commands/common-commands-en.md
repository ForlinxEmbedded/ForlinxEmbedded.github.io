# Common Commands

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2024 | V1.0 | Initial release |

## Disabling or Enabling CPU Cores

```text
# Check whether each CPU core is online (0 = offline, 1 = online).
cat /sys/devices/system/cpu/cpu*/online

# Write 0 to /sys/devices/system/cpu/cpu0/online to take CPU0 offline.
echo 0 > /sys/devices/system/cpu/cpu0/online

# Write 1 to /sys/devices/system/cpu/cpu0/online to bring CPU0 back online.
echo 1 > /sys/devices/system/cpu/cpu0/online
```

## Checking the CPU Temperature (Junction Temperature / Internal CPU Sensor)

```text
# Check the current CPU temperature.
cat /sys/class/thermal/thermal_zone0/temp

# Temperature affects the CPU frequency. The following command shows the trip-point thresholds.
# As the temperature rises, the CPU first reduces its frequency and eventually shuts down.
cat /sys/class/thermal/thermal_zone0/trip_point_*temp
```

## Checking the CPU Frequency (Clock Rate)

```text
# Check the maximum frequency supported by the CPU.
cat /sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_max_freq

# Check the frequencies currently available (the thermal policy changes this list
# according to the SoM temperature).
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_available_frequencies

# Check the frequency at which the CPU is currently running.
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq

# Check all available CPU frequency scaling governors.
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_available_governors

# Check the governor currently in use.
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor

# interactive: dynamic frequency scaling
# performance: high-performance mode; the CPU always runs at the highest frequency
#              in the supported list (subject to the thermal policy)
# powersave: power-saving mode; the CPU always runs at the lowest frequency
# userspace: user-defined mode
# ondemand: switches between the highest and lowest frequencies
# conservative: adjusts the frequency smoothly

# To change the CPU frequency:
echo userspace > /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
echo 1800000 > /sys/devices/system/cpu/cpu0/cpufreq/scaling_setspeed
```

## Increasing CPU Load

```text
# Check the number of cores, then pass that count to stress to saturate the CPU.
stress --cpu 8 &

# If stress is not available, running the following command several times also
# saturates the CPU.
cat /dev/urandom | md5sum &
```

## Reading the CPU Serial Number (CPU ID)

```text
cat /proc/cpuinfo | grep -i Serial

# You can also query it with other commands. If results conflict, the cpuinfo
# command above takes precedence.
dmesg | grep Serial
```

## Checking GPU Utilization

```text
# The platform path below depends on the GPU register address mapped on your
# platform; check the actual path before using these commands.

# Check the available governors.
cat /sys/devices/platform/27800000.gpu/devfreq/27800000.gpu/available_governors

# Check the available frequencies.
cat /sys/devices/platform/27800000.gpu/devfreq/27800000.gpu/available_frequencies

# Check the governor currently in use.
cat /sys/devices/platform/27800000.gpu/devfreq/27800000.gpu/governor

# Check the current GPU frequency.
cat /sys/devices/platform/27800000.gpu/devfreq/27800000.gpu/cur_freq

# Check the current GPU load. In the result, the value before @ is the current
# utilization and the value after @ is the current GPU frequency.
cat /sys/devices/platform/27800000.gpu/devfreq/27800000.gpu/load

# Set the GPU governor to performance.
echo performance > /sys/devices/platform/27800000.gpu/devfreq/27800000.gpu/governor

# Lock the GPU frequency.
echo userspace > /sys/devices/platform/27800000.gpu/devfreq/27800000.gpu/governor
echo 600000000 > /sys/devices/platform/27800000.gpu/devfreq/27800000.gpu/userspace/set_freq
```

## Checking NPU Utilization

```text
# 1. Check the NPU frequency.
# The node name is not necessarily fdab0000.npu; adapt it to your platform.
cat /sys/kernel/debug/clk/clk_summary | grep npu
cat /sys/class/devfreq/fdab0000.npu/cur_freq

# 2. Lock the NPU frequency.
# Again, adapt the node name to your platform.
echo userspace > /sys/class/devfreq/fdab0000.npu/governor
echo 1000000000 > /sys/class/devfreq/fdab0000.npu/userspace/set_freq
cat /sys/class/devfreq/fdab0000.npu/cur_freq
```

## Checking DDR Capacity and Usage

```text
free -h
```

## Listing Storage Devices

```text
fdisk -l
```

## Checking Storage Device Mount Points

```text
df -h
```

## Checking GPIO Usage

```text
cat /sys/kernel/debug/gpio
```

## Checking Pinmux Functions of All Pins

```text
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
```

## Checking Whether a Kernel Feature Is Enabled

```text
zcat /proc/config.gz | grep CONFIG_BONDING  # Check whether BONDING is configured in the kernel.
```

## Changing the Shell Window Size

```text
resize
```

## Remounting the File System Read/Write

```text
mount -o rw,remount rootfs
```

## Refreshing the Current Partition Size of the File System

```text
resize2fs /dev/mmcblk0p8
```

## Reading the Current DDR Frequency and Its Adjustable Range

```text
cat /sys/class/devfreq/dmc/cur_freq

# Show the current DDR frequency, available values, and capacity.
cat /sys/class/devfreq/dmc/available_frequencies
cat /proc/meminfo

# Lock the DDR frequency for testing. If the value read back matches the value
# you wrote, the frequency is locked. The value must be one of the available
# DDR frequencies reported above.
echo userspace > /sys/class/devfreq/dmc/governor
echo 856000000 > /sys/class/devfreq/dmc/userspace/set_freq
cat cur_freq
```

## Checking DDR Bandwidth Utilization

```text
cat /sys/devices/platform/dmc/devfreq/dmc/load
```

## Playing an Image with GStreamer

```text
gst-launch-1.0 -v playbin delay=10000000000 uri="file:///home/test.jpg"
```

## Clearing a VM Loop Partition That Occupies 100%

```text
apt autoremove --purge snapd
```

## Calculating a GPIO Number

Take GPIO4_C6 as an example:

- A-D correspond to 1-4: A = 1, B = 2, C = 3, D = 4.
- GPIOn_xy = n x 32 + (x - 1) x 8 + y
- GPIO4_C6 = 4 x 32 + (3 - 1) x 8 + 6 = 150

## Calculating eMMC Partition Expansion

The rootfs entry is the root partition. The value after @ is the start address, and the value before @ is the partition size. Note that the start address of the userdata partition is the start address of rootfs plus the size of rootfs.

Each block is 512 bytes. For example, for U-Boot:

```text
0x00002000 * 512 bytes = 8192 * 512 bytes = 4,194,304 bytes
4,194,304 / 1024 = 4096 KB
4096 / 1024 = 4 MB
So the U-Boot partition size is 4 MB.
```

## Automatically Mounting a Shared Folder in a Virtual Machine

Add the following line to `/etc/fstab`:

```text
.host:/ /mnt/hgfs fuse.vmhgfs-fuse allow_other 0 0
```

![Shared folder mount configuration in /etc/fstab](https://cdn.nlark.com/yuque/0/2024/png/45387297/1718868505671-e13140cc-1bae-49d3-9ac9-dcbeb94c1bb5.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_22%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10)

## Querying Supported GLIBC Versions

```text
strings /lib/x86_64-linux-gnu/libc.so.6 | grep GLIBC
```

## Manually Clearing the DDR Cache

```text
echo 3 > /proc/sys/vm/drop_caches
```

## Rescanning Devices on the PCIe Bus

```text
echo 1 > /sys/bus/pci/rescan
```

## Booting Ubuntu Without a Graphical Interface

```text
# Set multi-user.target as the default, so the system boots into the command
# line interface (CLI) instead of a graphical desktop.
systemctl set-default multi-user.target
```

## Listing All Services and Their Status in Ubuntu

```text
systemctl list-unit-files --type=service
```

## Checking Disk Usage by Folder in Ubuntu

```text
# Show the space used by all folders under the current path.
du -ah --max-depth=1
# This can be shortened to: du -ahd 1

# Show the space used by all folders and their first-level subfolders.
du -ah --max-depth=2
# This can be shortened to: du -ahd 2
```

## Changing the Device Tree in U-Boot

```text
fdt list                              # List all device trees.
fdt list /pwm@fe700010                # List the target device tree.
fdt set /pwm@fe700010 status "okay"   # Change a property.
```

## An Alternative to the ldd Command

```text
/lib/ld-linux-aarch64.so.1 --list  # Acts as the ldd command.

# Example:
root@OK3568:~# /lib/ld-linux-aarch64.so.1 --list /usr/bin/fltest_spidev_test
        linux-vdso.so.1 (0x0000007f95bee000)
        libc.so.6 => /lib/aarch64-linux-gnu/libc.so.6 (0x0000007f95a18000)
        /lib/ld-linux-aarch64.so.1 (0x0000007f95bbe000)
```

## Checking How Long a Process Has Been Running

```text
# If you know the PID:
ps -p <PID> -o etime

# The output format is usually [[DD-]hh:]mm:ss.
```
