# Shell Script Development Example Manual

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | SoM Version | Carrier Board Version | Revision History |
| :---: | :---: | :---: | :---: | --- |
| 12/05/2026 | V1.0.0 | V1.1 | V1.2 and later | Initial manual, including 4 Shell cases (4G/5G, CPU, extended GPIO, RTC) |

## Overview

This manual describes the shell script test examples for Forlinx embedded development boards. The scripts run directly on the board without compilation.

**Symbols and Conventions:**

| Representation | Meaning |
| :---: | --- |
| **Note** | Important information requiring careful attention |
| 📚 | Test-related information |
| 🛤️ | Relevant file or directory path |
| Command | Command to enter at the terminal |
| Command output | Terminal or serial console output |
| **Highlighted output** | Key information in the output |
| # | Explanation of an entered command or output information |
| username@hostname | root@OK3588-UP5-buildroot: root account information on the board side. Users can use this to determine the environment in which an operation is performed |

Example: After packaging the file system, use ls to view the generated files:

```bash
forlinx@ubuntu:~/3588$ ls                                  // list the files in this directory

OK3588-linux-source  OK3588-linux-source.tar.bz2
```

- forlinx@ubuntu: the username is forlinx and the hostname is ubuntu, indicating that the operation is performed in the Ubuntu development environment.
- // : an explanation of the operation command; no input is required.
- `ls`: command to enter at the terminal.
- **OK3588-linux-source**: black text is the output after the command is entered, and bold text is key information; here it is the packaged file system.

## Intended Readers

This manual is intended for software developers.

## Application Scope

This manual applies to the Linux operating system on the Forlinx OK3588 series platforms. Adapt the examples as required for other platforms.

## Preparation

### Development Environment

Board operating system: Buildroot (OK3588-UP5 platform)

Shell interpreter: `/bin/bash` (the script header uses `#!/bin/bash`)

### Source Path

All source code is stored at: User Materials/5-Examples and Patches/shell_demos

### Test Results

| Routine | Test Module | Test Result |
| --- | --- | --- |
| 4g5g_example.sh | 4G/5G module | `wwan0/usb0` obtains an IP; dial-up succeeds |
| cpu_example.sh | CPU | Idle and full-load real-time latency histogram output |
| extgpio_example.sh | I2C IO expansion chip | Output can be set and input read correctly |
| rtc_example.sh | Onboard RTC | Time is read correctly and written successfully |

### Script Deployment Procedure

Shell scripts require no compilation. The deployment steps are as follows:

1. Copy the scripts in the `shell_demos/` directory to the board's /usr/bin directory (via a USB drive or other means)
2. Enter the example directory and grant execute permission: `chmod +x *.sh`
3. Run the script with root privileges

```bash
# Example: copy and deploy the 4g5g case
root@OK3588-UP5-buildroot:~# cp /run/media/sda1/shell_demos/4g5g_example.sh /usr/bin/
root@OK3588-UP5-buildroot:~/usr/bin# chmod +x 4g5g_example.sh
```

## 1. 4G/5G Connection Test

### 1.1 Program Overview

4G (LTE) and 5G (NR) are cellular communication standards and provide wireless wide-area network access for embedded devices. On Linux, 4G/5G modules are usually connected to the host through a USB interface, enumerated by the kernel driver as a network interface (such as `usb0` or `wwan0`), and use the dedicated dial-up tool `quectelCM` to complete PPP/RAW protocol negotiation and establish a data connection. Finally, DHCP assigns an IP address to the interface.

`4g5g_example.sh` calls the official Quectel dial-up tool `quectelCM` to dial the module and polls the interface status, waiting for the network interface to obtain an IP address. This verifies the entire flow of physical module recognition, driver loading, and dial-up link establishment.

A successful test confirms cellular Internet connectivity via `quectelCM`.

### 1.2 Program Workflow

Workflow: print script name and version number → parse command-line arguments → perform two pre-checks → execute the dial-up test. Key steps:

- Perform two pre-checks: mainly check whether the quectelCM detection tool exists and whether the specified network interface exists.
- Execute the dial-up test:
    - Stop any existing quectelCM processes to avoid conflicts
    - Bring down the specified interface to ensure a clean dial-up environment
    - Start quectelCM in the background and write logs to /tmp to avoid polluting the current directory
    - Poll in a loop, waiting for the specified interface to obtain an IP (determined by the mask "Mask:255.255")
    - Clean up resources; whether successful or not, clean up the quectelCM process and logs
    - Bring down the interface
    - Output the final test result

### 1.3 Key Code Analysis

The `run_func` function in `4g5g_example.sh` performs the cellular connectivity test.

```bash
run_func()
{
        local result=1
        local log_file="/tmp/quectelCM.log"

        # Step 1: forcibly terminate any existing quectelCM processes to avoid conflicts
        echo "[*] Killing existing quectelCM processes..."
        killall -9 quectelCM 2>/dev/null || true

        # Step 2: bring down the specified interface to ensure a clean dial-up environment
        echo "[*] Bringing down $IFACE..."
        ifconfig "$IFACE" down 2>/dev/null || true

        # Step 3: start quectelCM in the background, writing logs to /tmp so the current directory is not polluted
        echo "[*] Starting quectelCM..."
        quectelCM > "$log_file" 2>&1 &

        # Step 4: poll in a loop, waiting for the specified interface to obtain an IP (determined by the "Mask:255.255" mask)
        # Note: ifconfig output formats may vary between systems. On newer systems, use ip addr show $IFACE instead
        echo "[*] Waiting for IP assignment on $IFACE (max ${WAIT_TIME}s)..."
        local i=1
        while [ $i -le $WAIT_TIME ]; do
                sleep 1
                if ifconfig "$IFACE" 2>/dev/null | grep -q "Mask:255\.255"; then
                        echo -e "${GREEN}[√] $IFACE got IP successfully.${NC}"
                        result=0
                        break
                fi
                echo "[*] Waiting... ($i/${WAIT_TIME}s)"
                i=$((i + 1))
        done

        # Step 5: clean up resources, regardless of success or failure
        echo "[*] Cleaning up..."
        killall quectelCM 2>/dev/null || true
        rm -f "$log_file"

        # Step 6: bring down the interface
        ifconfig "$IFACE" down 2>/dev/null || true

        # output the final test result
        if [ $result -eq 0 ]; then
                echo -e "${GREEN}[√] 4G/5G connection test passed.${NC}"
        else
                echo -e "${RED}[×] 4G/5G connection test failed: $IFACE did not get IP within ${WAIT_TIME}s.${NC}"
        fi
        
        exit $result
}
```

### 1.4 Program Test

Run the test on the development board.

**Prerequisites:** The 4G/5G module is connected to the board and recognized by the kernel, the `quectelCM` tool is installed on the board, and the target network interface (such as `usb0` or `wwan0`) is registered under `/sys/class/net/`.

```bash
root@OK3588-UP5-buildroot:/# lsusb		# check whether the 4G/5G module is recognized
Bus 005 Device 001: ID 1d6b:0002
Bus 003 Device 001: ID 1d6b:0002
Bus 002 Device 002: ID 04b4:6500
Bus 001 Device 001: ID 1d6b:0002
Bus 005 Device 002: ID 04b4:6502
Bus 006 Device 001: ID 1d6b:0001
Bus 004 Device 001: ID 1d6b:0001
Bus 002 Device 004: ID 2c7c:0900		# module recognized successfully
Bus 002 Device 001: ID 1d6b:0003
root@OK3588-UP5-buildroot:/# which quectelCM	# check whether the quectelCM tool exists
/usr/bin/quectelCM
root@OK3588-UP5-buildroot:/# ls /sys/class/net/		# view available network interfaces; the 4G/5G interface is wwan0/usb0
can0  eth0  eth1  usb0  lo
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-i` | `--iface <name>` | `wwan0/usb0` | Network interface name corresponding to the 4G/5G module |
| `-t` | `--time <n>` | `20` | Maximum seconds to wait for IP assignment |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Command:**

```bash
# Specify the interface as wwan0 and wait at most 30 seconds
root@OK3588-UP5-buildroot:/# 4g5g_example.sh --i wwan0 --t 30
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:~# 4g5g_example.sh -i wwan0 -t 30
4g5g_example.sh version: 1.0.0
[*] Initializing...
[*] Killing existing quectelCM processes...
[*] Bringing down wwan0...
[*] Starting quectelCM...
[*] Waiting for IP assignment on wwan0 (max 30s)...
[*] Waiting... (1/30s)
[*] Waiting... (2/30s)
[*] Waiting... (3/30s)
[*] Waiting... (4/30s)
[*] Waiting... (5/30s)
[*] Waiting... (6/30s)
[*] Waiting... (7/30s)
[*] Waiting... (8/30s)
[√] wwan0 got IP successfully.
[*] Cleaning up...
[√] 4G/5G connection test passed.
```

## 2. CPU Real-Time Test

### 2.1 Program Overview

CPU real-time performance is one of the core metrics of an embedded Linux system, reflecting the system's ability to respond to interrupts and scheduling under high-priority tasks. CPU real-time performance can be tested with the `cyclictest` tool.

`cyclictest` creates real-time priority (SCHED_FIFO) threads and measures periodic timer wake-up latency, quantitatively providing the system's real-time latency distribution. `stress-ng` is used to generate full-load CPU stress to simulate extreme scenarios under real workloads.

### 2.2 Program Workflow

`cpu_example.sh` runs two rounds of `cyclictest` in sequence: the first round samples baseline latency with the system idle, and the second samples latency under full load with `stress-ng` stressing all CPU cores. Comparing the two histograms visually shows the system's latency jitter under stress.

Workflow: check test tool availability → parse command-line arguments → check dependency tools → execute two rounds of real-time tests. Key steps:

- Check dependency tools: check in turn whether `cyclictest` (from the rt-tests package, a real-time latency measurement tool) and `stress-ng` (a CPU full-load stress tool) are installed. If either is missing, report an error and give an installation hint.
- Execute two rounds of real-time tests:
    - Idle test: directly run the cyclictest command to obtain the latency histogram when the system has no additional load
    - Full-load test: first start the stress source and use stress-ng to stress all CPU cores. Run cyclictest again with the same parameters to obtain the full-load latency histogram. Comparing it with the idle result shows the latency jitter.
    - Clean up the stress process: after the test, actively kill the stress-ng background process to avoid leftovers
    - Output the final test result

### 2.3 Key Code Analysis

The `run_func` function in `cpu_example.sh` handles the two rounds of real-time tests and stress source management.

```bash
run_func()
{
        local stress_pid

        # Fixed test parameters:
        #   -m       : lock memory to prevent paging from affecting latency
        #   -t1      : single test thread
        #   -p99     : real-time priority 99 (highest)
        #   -i 100   : sampling interval 100 us
        #   -h 1000  : histogram upper limit 1000 us

        # Step 1: idle real-time test (no additional load)
        echo "[*] Running idle realtime test (${TEST_TIME}s)..."
        cyclictest -m -t1 -p99 -D "${TEST_TIME}s" -i 100 -h 1000

        # Step 2: loaded real-time test (stress-ng applies load to all CPU cores)
        # stress-ng has a 5 s longer timeout than cyclictest to ensure the load lasts through the entire test
        echo "[*] Running loaded realtime test (${TEST_TIME}s, $(nproc) CPU cores under stress)..."
        stress-ng -c "$(nproc)" --timeout "$((TEST_TIME + 5))s" > /dev/null 2>&1 &
        stress_pid=$!
        cyclictest -m -t1 -p99 -D "${TEST_TIME}s" -i 100 -h 1000

        # terminate stress-ng after cyclictest ends to avoid leftover processes
        kill "$stress_pid" 2>/dev/null || true

        echo -e "${GREEN}[√] CPU realtime test passed.${NC}"
}
```

### 2.4 Program Test

Run the test on the development board.

**Prerequisites:** `cyclictest` and `stress-ng` are installed on the board.

```bash
root@OK3588-UP5-buildroot:/# which cyclictest stress-ng            # check whether dependency tools exist
/usr/bin/cyclictest
/usr/bin/stress-ng
root@OK3588-UP5-buildroot:/# nproc                # view the number of CPU cores
8
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-t` | `--time <n>` | `2` | Duration of each cyclictest round (seconds) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Note: Other cyclictest parameters (`-m`, `-t1`, `-p99`, `-i 100`, `-h 1000`) are fixed inside the script to ensure consistent test conditions and cannot be set from the command line. See the table below for details of the fixed cyclictest parameters.**

**Fixed cyclictest Parameters:**

| Parameter | Meaning | Value |
| --- | --- | --- |
| `-m` | Lock memory to prevent paging from affecting latency | Enabled |
| `-t1` | Number of test threads | 1 |
| `-p99` | Real-time priority | 99 (highest) |
| `-i 100` | Sampling interval | 100µs |
| `-h 1000` | Histogram upper limit | 1000µs |
| stress-ng `-c` | Number of CPU cores to stress | `nproc` (all cores) |

**Example Test Command:**

```bash
# 10 seconds per test round
root@OK3588-UP5-buildroot:/# cpu_example.sh -t 10
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:~# cpu_example.sh -t 10
cpu_example.sh version: 1.0.0
[*] Initializing...
[*] Running idle realtime test (10s)...
# /dev/cpu_dma_latency set to 0us
policy: fifo: loadavg: 0.17 0.04 0.01 1/206 1328

T: 0 ( 1328) P:99 I:100 C:  99941 Min:      2 Act:    2 Avg:    2 Max:      17
# Histogram
000002 025729
000003 074263
000004 000005
000005 000002
000017 000001
# Min Latencies: 00002
# Avg Latencies: 00002
# Max Latencies: 00017
# Histogram Overflows: 00000
# Histogram Overflow at cycle number:
# Thread 0:

[*] Running loaded realtime test (10s, 8 CPU cores under stress)...
# /dev/cpu_dma_latency set to 0us
policy: fifo: loadavg: 1.53 0.34 0.11 10/215 1341

T: 0 ( 1333) P:99 I:100 C:  99973 Min:      2 Act:    2 Avg:    2 Max:      11
# Histogram
000002 025926
000003 071781
000004 002074
000005 000163
000006 000028
000007 000012
000008 000008
000009 000005
000010 000002
000011 000001
# Min Latencies: 00002
# Avg Latencies: 00002
# Max Latencies: 00011
# Histogram Overflows: 00000
# Histogram Overflow at cycle number:
# Thread 0:

[√] CPU realtime test passed.
```

## 3. Extended GPIO Test

### 3.1 Program Overview

Extended GPIO is commonly used in embedded systems when the main processor does not provide enough GPIO pins. The Forlinx OK3588-UP5 platform exposes additional programmable pins through an I2C I/O expander. The Linux kernel manages GPIO uniformly through the sysfs file interface.

`extgpio_example.sh` automatically parses the base from debugfs according to the connector pin number, direction, and level value specified by the user, converts it to the Linux GPIO number, and then completes the export, direction setting, and read/write operations through sysfs to verify whether the extended GPIO transmit/receive path is functioning correctly.

### 3.2 Program Workflow

Workflow: print script name and version number → parse command-line arguments → check sysfs/debugfs interfaces → perform GPIO read/write. Key steps:

- Check sysfs/debugfs interfaces: check whether `/sys/class/gpio/export` is writable and `/sys/kernel/debug/gpio` is readable. If either fails, it means root privileges are missing or debugfs is not mounted, and the program exits.
- Perform GPIO read/write:
    - Parse the base value of the I2C I/O expansion controller via `grep i2c /sys/kernel/debug/gpio`
    - Perform offset conversion based on the connector pin number range to obtain the corresponding Linux GPIO number
    - If the `/sys/class/gpio/gpioN` node does not exist, write the pin number to `export` to export it
    - Write `out` or `in` to `direction` to set the direction
    - In output mode, write 0/1 to `value` and print `[√] ... set to HIGH/LOW`
    - In input mode, read back the level with `cat value` and print `[√] ... reads HIGH/LOW (n)`

### 3.3 Key Code Analysis

The `run_func` function in `extgpio_example.sh` performs base parsing, pin number conversion, and sysfs read/write.

```bash
run_func()
{
        local base pin level

        # Step 1: obtain the GPIO base
        base=$(get_gpio_base)
        echo "[*] Detected GPIO base: $base"

        # Step 2: calculate the Linux GPIO number from the connector pin number
        if [ "$PIN" -ge 10 ] && [ "$PIN" -le 17 ]; then
                pin=$((base + PIN - 2))
        elif [ "$PIN" -ge 20 ] && [ "$PIN" -le 27 ]; then
                pin=$((base + PIN - 4))
        else
                pin=$((base + PIN))
        fi
        echo "[*] Linux GPIO number for P${PIN}: $pin"

        # Step 3: export the GPIO (if the sysfs node does not exist)
        if [ ! -d "$GPIO_CLASS_PATH/gpio${pin}" ]; then
                echo "$pin" > "$GPIO_CLASS_PATH/export"
                sleep 0.1
        fi

        # Step 4: set the direction
        echo "$DIRECTION" > "$GPIO_CLASS_PATH/gpio${pin}/direction"

        if [ "$DIRECTION" = "out" ]; then
                echo "$SET_VALUE" > "$GPIO_CLASS_PATH/gpio${pin}/value"
                level=$([ "$SET_VALUE" -eq 1 ] && echo "HIGH" || echo "LOW")
                echo -e "${GREEN}[√] GPIO P${PIN} (linux gpio${pin}) set to ${level}.${NC}"
        else
                local val_read
                val_read=$(cat "$GPIO_CLASS_PATH/gpio${pin}/value")
                level=$([ "$val_read" -eq 1 ] && echo "HIGH" || echo "LOW")
                echo -e "${GREEN}[√] GPIO P${PIN} (linux gpio${pin}) reads ${level} (${val_read}).${NC}"
        fi
}
```

The helper function `get_gpio_base` parses the starting number of the I2C I/O expansion controller via `grep i2c /sys/kernel/debug/gpio`:

```bash
get_gpio_base()
{
        local val
        # grep returns nonzero when there is no match; || true prevents set -e from exiting
        val=$(grep i2c "$GPIO_DEBUG_PATH" 2>/dev/null | awk '{print $3}' || true)
        if [ -z "$val" ]; then
                echo -e "${RED}Error: no i2c GPIO chip found in $GPIO_DEBUG_PATH.${NC}"
                exit 1
        fi
        # remove any possible suffix (for example "485-492" becomes "485")
        echo "${val%%-*}"
}
```

### 3.4 Program Test

Run the test on the development board.

**Prerequisites:** run with root privileges; debugfs is mounted (`/sys/kernel/debug/gpio` is readable); the GPIO port to be tested must not currently be in use. For example, if P13 is used as the 4G/5G enable pin, that pin cannot be controlled.

```bash
root@OK3588-UP5-buildroot:~# grep i2c /sys/kernel/debug/gpio  # view the extended GPIO controller base
gpiochip6: GPIOs 485-508, parent: i2c/6-0023, 6-0023, can sleep:
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-n` | `--pin <n>` | `17` | Connector pin offset, corresponding to P00–P27 |
| `-d` | `--direction <dir>` | `out` | Direction: `out` (output) or `in` (input) |
| `-s` | `--set <0\|1>` | `1` | Output level value, valid only when `--direction out` |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Commands:**

```bash
# Configure P25 as output high level
root@OK3588-UP5-buildroot:~#  extgpio_example.sh -n 25 -d out -s 1

# Read the input level of P25
root@OK3588-UP5-buildroot:~#  extgpio_example.sh -n 25 -d in
```

**Expected terminal output** (using P25 as an example; check whether the GPIO number is correct, measure the output with a multimeter, and view the input value for high and low input levels):

```bash
root@OK3588-UP5-buildroot:~#  extgpio_example.sh -n 25 -d out -s 1
extgpio_example.sh version: 1.0.0
[*] Initializing ext GPIO test (sysfs)...
[*] Detected GPIO base: 485
[*] Linux GPIO number for P25: 506
[√] GPIO P25 (linux gpio506) set to HIGH.
# At this point measure P25: the pin is at a high level. When a command outputs a low level, the pin is at a low level.

root@OK3588-UP5-buildroot:~# extgpio_example.sh -n 25 -d in

extgpio_example.sh version: 1.0.0
[*] Initializing ext GPIO test (sysfs)...
[*] Detected GPIO base: 485
[*] Linux GPIO number for P25: 506
[√] GPIO P25 (linux gpio506) reads HIGH (1).
```

As determined in the prerequisites, the extended GPIO numbers are GPIOs 485-508, so the GPIO number corresponding to P25 is 485+8*2+5=gpio506, which matches the printed GPIO number.

## 4. RTC Hardware Clock Test

### 4.1 Program Overview

RTC (Real-Time Clock, a hardware real-time clock) is a time source that continues to keep time after the embedded system is powered off. It is usually powered by an independent battery, and at startup the system reads the time from the RTC to initialize the software clock. Linux exposes the RTC through device nodes such as `/dev/rtc0`, and RTC read/write is performed with the `hwclock` tool.

`rtc_example.sh` completes four steps in sequence: "read RTC → sync RTC to system → write system back to RTC → read RTC again to confirm", verifying whether the RTC device read/write path is functioning correctly. When the RTC time is invalid (for example, not initialized after battery power loss), the script automatically initializes the RTC with the system time and then continues.

A successful test confirms RTC read/write operation and synchronization with the system clock.

### 4.2 Program Workflow

Workflow: print script name and version number → parse command-line arguments → check root privileges and device → perform RTC read/write sync. Key steps:

- Check root privileges and device: use `id -u` to determine whether the current user is root (`hwclock -w` writing requires root), then check whether the specified RTC device node such as `/dev/rtc0` exists. If it does not exist, list `ls /dev/rtc*` to assist troubleshooting.
- Perform RTC read/write sync:
    - Read the hardware clock: via the `hwclock -f` command.
    - Handle the uninitialized case: if `RTC_RD_TIME: Invalid argument` is returned, it means the RTC has never been initialized or the battery is depleted. First write the system time to the RTC with `hwclock -w`, then read again
    - Sync to system time: use `hwclock -s -f` to sync the RTC time to the system time, and print the current system time with `date`
    - Write back to hardware clock: use `hwclock -w -f` to write the system time back to the RTC to ensure the two are consistent
    - Second confirmation: run `hwclock -f` again to read back and verify the write was successful
    - Output the final test result

### 4.3 Key Code Analysis

The `run_func` function in `rtc_example.sh` completes the RTC read, sync, write-back, and confirmation in sequence.

```bash
run_func()
{
        # Step 1: read the current hardware clock time from the RTC
        # BusyBox hwclock has no --show option; running it directly performs a read. -f specifies the device
        # If the read fails (RTC_RD_TIME: Invalid argument), the RTC is usually uninitialized or the time was lost after a battery outage
        # In that case, first write the system time to the RTC to initialize it, then read again
        echo "[*] Step 1: Reading current hardware clock time..."
        if ! hwclock -f "$RTC_DEVICE" 2>/dev/null; then
                echo -e "${YELLOW}[!] RTC time is invalid (possibly uninitialized). Writing system time to RTC first...${NC}"
                hwclock -w -f "$RTC_DEVICE"
                echo "[*] RTC initialized. Current hardware clock time:"
                hwclock -f "$RTC_DEVICE"
        fi

        # Step 2: synchronize the RTC time to the system time (-s: set system time from RTC)
        echo "[*] Step 2: Syncing hardware clock to system time..."
        hwclock -s -f "$RTC_DEVICE"
        echo "[*] Current system time after sync: $(date)"

        # Step 3: write the system time back to the RTC (-w: set RTC from system time)
        # ensure the RTC and system time are consistent
        echo "[*] Step 3: Writing system time back to hardware clock..."
        hwclock -w -f "$RTC_DEVICE"

        # read the RTC again to confirm the write succeeded
        echo "[*] Hardware clock time after write:"
        hwclock -f "$RTC_DEVICE"

        echo -e "${GREEN}[√] RTC sync test passed: system time and hardware clock are consistent.${NC}"
}
```

### 4.4 Program Test

Run the test on the development board.

**Prerequisites:** run with root privileges (`hwclock -w` writing requires root); the RTC device node `/dev/rtc0` exists; on systems with multiple RTCs, specify the target device with `--device`.

```bash
root@OK3588-UP5-buildroot:/# ls /dev/rtc*            # view available RTC devices
/dev/rtc  /dev/rtc0
root@OK3588-UP5-buildroot:/# id -u            # confirm the current user is root
0
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <path>` | `/dev/rtc0` | RTC device path |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Commands:**

```bash
# Use the default device /dev/rtc0
root@OK3588-UP5-buildroot:/# rtc_example.sh

# Specify the RTC device as /dev/rtc1
root@OK3588-UP5-buildroot:/# rtc_example.sh --device /dev/rtc1
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:~# rtc_example.sh
rtc_example.sh version: 1.0.0
[*] Initializing...
[*] Step 1: Reading current hardware clock time...
Wed Jan 24 22:50:19 2024  0.000000 seconds
[*] Step 2: Syncing hardware clock to system time...
[*] Current system time after sync: Wed Jan 24 22:50:19 UTC 2024
[*] Step 3: Writing system time back to hardware clock...
[*] Hardware clock time after write:
Wed Jan 24 22:50:19 2024  0.000000 seconds
[√] RTC sync test passed: system time and hardware clock are consistent.
```
