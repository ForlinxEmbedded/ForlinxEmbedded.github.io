# Python Development Example Manual

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | SoM Version | Carrier Board Version | Revision History |
| :---: | :---: | :---: | :---: | --- |
| 12/05/2026 | V1.0.0 | V1.1 | V1.2 and later | Initial manual, including 17 Python cases: 4G/5G, ADC, camera, CPU, date and time, extended GPIO, file I/O, I2C, physical memory, NTP, TCP socket, UDP socket, audio playback and recording, SQLite, timerfd, UART, and watchdog |

## Overview

This manual describes the Python hardware interface test examples for Forlinx development boards. Python scripts run directly on the board using the installed Python 3 interpreter and require no compilation.

**Symbols and Conventions:**

| Form | Meaning |
| --- | --- |
| **Note** | Important information requiring careful attention |
| 📚 | Test-related information |
| 🛤️ | Relevant file or directory path |
| Command | Command to enter at the terminal |
| Command output | Terminal or serial console output |
| **Highlighted output** | Key information in the output |
| # | Explanation of an entered command or of the output information |
| username@hostname | For example `root@OK3588-UP5-buildroot`: the root account information on the board. Users can use this information to identify the environment in which an operation is performed |

Example: after packaging the file system, use `ls` to view the generated file.

```bash
forlinx@ubuntu:~/3588$ ls                                  // list the files in this directory

OK3588-linux-source  OK3588-linux-source.tar.bz2
```

- `forlinx@ubuntu`: the user name is `forlinx` and the host name is `ubuntu`, indicating that the operation is performed in the Ubuntu development environment.
- `//`: an explanation of the operation command and does not need to be entered.
- `ls`: command to enter at the terminal.
- **OK3588-linux-source**: highlighted output identifying the packaged file system.

## Intended Readers

This manual is intended for software developers.

## Application Scope

This manual applies to the Linux operating system on the Forlinx OK3588 series platforms. Adapt the examples as required for other platforms.

## Preparation

### Development Environment

- Development environment operating systems: VMware 17.0.0 and Ubuntu 22.04.3 LTS
- U-Boot version: U-Boot 2017.09-g643df32e
- Kernel version: Linux 6.1.141
- Board operating system: Linux 6.1.141 with buildroot

### Source Path

Source path: `User Materials/5-Examples and Patches/python_demos`

### Test Results

| Demo | Test Module | Test Result |
| --- | --- | --- |
| `4g5g_example.py` | 4G/5G module | `wwan0/usb0` obtains an IP and dial-up succeeds |
| `adc_example.py` | IIO ADC channel | ADC values are read correctly |
| `camera_example.py` | USB / MIPI / RTSP camera | JPEG capture and saving succeed |
| `cpu_example.py` | CPU real-time performance | Latency histogram and statistics are output |
| `datetime_example.py` | System time and RTC | Time is read normally and can be set and synchronized to the RTC |
| `extgpio_example.py` | I2C IO expander chip | Input and output modes can be set |
| `file_example.py` | File I/O | Write and read speed statistics and data verification pass |
| `i2c_example.py` | I2C function | `"Hello I2C"` is written and the same data is read back |
| `mem_physical_example.py` | `/dev/mem` and `no-map` region | Byte mapping succeeds |
| `ntp_example.py` | chronyd and hwclock | NTP synchronization succeeds and the time is written to the RTC |
| `tcp_server.py` / `tcp_client.py` | TCP echo | Echo test passes |
| `udp_server.py` / `udp_client.py` | UDP echo | Echo test passes |
| `record.py` / `play.py` | Headset microphone | Record for 3 seconds then play back, with clear sound |
| `sqlite_example.py` | sqlite3 library | Full CREATE / INSERT / SELECT flow passes |
| `timerfd_example.py` | `CLOCK_MONOTONIC` timer | Stable accuracy over 500 ms x 5 firings |
| `uart_example.py` | Serial port function | Single-board loopback echo passes |
| `watchdog_example.py` | `/dev/watchdog` | Exits normally after three feeds |

### Script Deployment Procedure

Python scripts require no compilation. The deployment steps are as follows:

1. Copy the scripts in the `python_demos/` directory to the `/usr/bin` directory on the board (for example through a USB flash drive).
2. Grant execute permission to the scripts: `chmod +x *.py`
3. Run the scripts with root privileges. The `#!/usr/bin/env python3` line at the top of each script automatically invokes the Python 3 interpreter, so there is no need to type `python3` explicitly.

```bash
# example: copy and deploy the 4G/5G case
root@OK3588-UP5-buildroot:~# cp /run/media/sda1/python_demos/4g5g_example.py /usr/bin/
root@OK3588-UP5-buildroot:~# chmod +x /usr/bin/4g5g_example.py
```

---

## 1. 4G/5G Connection Test

### 1.1 Program Overview

4G (LTE) and 5G (NR) are cellular communication standards and provide wireless wide-area network access for embedded devices. On Linux, 4G/5G modules are usually connected to the host through a USB interface, enumerated by the kernel driver as a network interface (such as `usb0` or `wwan0`), and use the dedicated dial-up tool `quectelCM` to negotiate the PPP/RAW protocol and establish a data connection. DHCP finally assigns an IP address to the interface.

`4g5g_example.py` uses the `subprocess` module of the Python standard library to call the official Quectel dial-up tool `quectelCM` to dial the module. It then polls the interface status and waits for the network interface to obtain an IP address, verifying the sequence of physical module detection, driver loading, and dial-up link establishment.

A successful test confirms cellular Internet connectivity via `quectelCM`.

### 1.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → perform two prerequisite checks → run the dial-up test. Key steps:

- Perform two prerequisite checks: use the `which` command to check whether the `quectelCM` dial-up tool exists, and check whether `/sys/class/net/<iface>` exists to confirm that the specified network interface has been registered. If it is missing, list the currently available interfaces under `/sys/class/net/` to assist troubleshooting.
- Run the dial-up test:
    - Terminate any existing `quectelCM` processes to avoid conflicts
    - Bring down the specified interface to ensure a clean dial-up environment
    - Start `quectelCM` in the background, writing logs to `/tmp` so the current directory remains unchanged
    - Poll in a loop, parsing the `ifconfig` output for "Mask:255.255" to determine whether the interface has obtained an IP
    - Clean up resources. Regardless of success or failure, clean up the `quectelCM` process and log
    - Bring down the interface
    - Output the final test result

### 1.3 Key Code Analysis

The `run_func` function in `4g5g_example.py` performs the 4G/5G dial-up test.

```python
# Run the 4G/5G dial-up test
def run_func():
        log_file = "/tmp/quectelCM.log"

        # forcibly terminate any existing quectelCM processes to avoid conflicts
        print("[*] Killing existing quectelCM processes...")
        run_cmd("killall -9 quectelCM 2>/dev/null || true")

        # bring down the specified interface to ensure a clean dial-up environment
        print(f"[*] Bringing down {iface}...")
        run_cmd(f"ifconfig {iface} down 2>/dev/null || true")

        # start quectelCM in the background, writing logs to /tmp
        print("[*] Starting quectelCM...")
        with open(log_file, "w") as f:
                subprocess.Popen(["quectelCM"], stdout=f, stderr=f)

        # poll in a loop, waiting for the interface to obtain an IP
        print(f"[*] Waiting for IP assignment on {iface} (max {wait_time}s)...")
        connected = False
        for i in range(wait_time):
                time.sleep(1)
                if check_iface_has_ip(iface):
                        print(f"{COLOR_GREEN}[√] {iface} got IP successfully.{COLOR_RESET}")
                        connected = True
                        break
                print(f"[*] Waiting... ({i + 1}/{wait_time}s)")

        # clean up resources
        print("[*] Cleaning up...")
        run_cmd("killall quectelCM 2>/dev/null || true")
        try:
                os.remove(log_file)
        except OSError:
                pass
        run_cmd(f"ifconfig {iface} down 2>/dev/null || true")

        if connected:
                print(f"{COLOR_GREEN}[√] 4G/5G connection test passed.{COLOR_RESET}")
        else:
                print(f"{COLOR_RED}[×] 4G/5G connection test failed: {iface} did not get IP within {wait_time}s.{COLOR_RESET}",
                      file=sys.stderr)
                sys.exit(1)
```

`check_iface_has_ip` uses `subprocess.run(..., capture_output=True, text=True)` to capture the `ifconfig` output and uses substring matching to determine whether a valid subnet mask is present:

```python
# Check whether the network interface has obtained a valid IP (determined by the Mask)
def check_iface_has_ip(interface):
        try:
                result = subprocess.run(
                        f"ifconfig {interface}",
                        shell=True, capture_output=True, text=True
                )
                return result.returncode == 0 and "Mask:255.255" in result.stdout
        except Exception:
                return False
```

### 1.4 Program Test

Run the test on the development board.

**Prerequisites:** The 4G/5G module is connected to the board and recognized by the kernel, the `quectelCM` tool is installed on the board, and the target network interface (such as `usb0` or `wwan0`) is registered under `/sys/class/net/`. The board’s root file system already includes Python 3.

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
root@OK3588-UP5-buildroot:/# python3 --version		# check the Python 3 version
Python 3.11.6
root@OK3588-UP5-buildroot:/# ls /sys/class/net/		# list available network interfaces; the 4G/5G interface is wwan0/usb0
can0  eth0  eth1  wwan0  lo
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
# use the default interface usb0 and wait up to 20 seconds
root@OK3588-UP5-buildroot:/# 4g5g_example.py
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:~# 4g5g_example.py
4g5g_example.py version: 1.0.0
[*] Initializing...
[*] Killing existing quectelCM processes...
[*] Bringing down usb0...
[*] Starting quectelCM...
[*] Waiting for IP assignment on usb0 (max 20s)...
[*] Waiting... (1/20s)
[*] Waiting... (2/20s)
[*] Waiting... (3/20s)
[*] Waiting... (4/20s)
[√] usb0 got IP successfully.
[*] Cleaning up...
[√] 4G/5G connection test passed.
```

---

## 2. ADC Test

### 2.1 Program Overview

An ADC (Analog-to-Digital Converter) converts continuous analog signals into digital values and is commonly used for sensor data acquisition, battery monitoring, potentiometer reading, and similar applications. The Linux kernel manages ADCs uniformly through the IIO (Industrial I/O) subsystem and exposes sampled data to user space as sysfs virtual files. `in_voltageN_raw` provides the raw integer sample of channel N, and `in_voltage_scale` provides the scale factor (mV/raw) written by the driver. The voltage conversion formula `voltage (V) = raw x scale / 1000.0` works on all platforms without modification.

`adc_example.py` reads the IIO sysfs nodes, repeatedly reads and prints the voltage for the number of samples specified by the user, and verifies that the ADC channel and driver are functioning correctly.

Adjust the potentiometer on the development board and verify that the reported voltage changes.

### 2.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → check the IIO device path and print platform notes → sample in a loop and calculate the voltage. Key steps:

- Check the IIO device path and print platform notes: determine whether the IIO device directory specified by `--device` exists, and exit with an error if it is missing. An additional note explains that `in_voltage_scale` is written by the kernel IIO driver and that the formula needs no changes across platforms.
- Sample in a loop and calculate the voltage:
    - Build the two sysfs file paths `in_voltageN_raw` and `in_voltage_scale`
    - Loop `count` times, reading the raw integer and the scale floating-point value each time
    - Calculate the voltage with the formula `voltage = raw x scale / 1000.0`
    - Print the Raw, Scale, and Voltage values for sample i
    - Wait one second after every sample except the last one
    - After all samples are complete, output `[√] ADC reading complete.`

### 2.3 Key Code Analysis

The `run_func` function in `adc_example.py` reads sysfs in a loop and calculates the voltage.

```python
# Read the ADC and calculate the voltage (loop count times)
def run_func():
        raw_file   = os.path.join(device_path, f"in_voltage{channel}_raw")
        scale_file = os.path.join(device_path, "in_voltage_scale")

        print(f"[*] Reading ADC channel {channel}, {count} time(s)...")

        for i in range(count):
                try:
                        raw   = int(read_iio_value(raw_file))
                        scale = read_iio_value(scale_file)
                except FileNotFoundError as e:
                        print(f"{COLOR_RED}Error: {e}{COLOR_RESET}", file=sys.stderr)
                        sys.exit(1)
                except (ValueError, OSError) as e:
                        print(f"{COLOR_RED}Error: failed to read ADC: {e}{COLOR_RESET}", file=sys.stderr)
                        sys.exit(1)

                voltage = raw * scale / 1000.0
                print(f"  [{i + 1}] Raw: {raw}, Scale: {scale:.6f} mV, Voltage: {voltage:.4f} V")

                # 1 s between reads, no wait after the last one
                if i < count - 1:
                        time.sleep(1)

        print(f"{COLOR_GREEN}[√] ADC reading complete.{COLOR_RESET}")
```

### 2.4 Program Test

Run the test on the development board.

**Prerequisites:** The ADC hardware on the development board is operational, the IIO device node `/sys/bus/iio/devices/iio:device0/` exists, and `in_voltageN_raw` and `in_voltage_scale` for the corresponding channel are readable.

```bash
root@OK3588-UP5-buildroot:/# ls /sys/bus/iio/devices/		# list IIO devices
iio:device0  iio:device1
root@OK3588-UP5-buildroot:/# ls /sys/bus/iio/devices/iio:device0/in_voltage*		# list available channels
/sys/bus/iio/devices/iio:device0/in_voltage0_raw  /sys/bus/iio/devices/iio:device0/in_voltage5_raw
/sys/bus/iio/devices/iio:device0/in_voltage1_raw  /sys/bus/iio/devices/iio:device0/in_voltage6_raw
/sys/bus/iio/devices/iio:device0/in_voltage2_raw  /sys/bus/iio/devices/iio:device0/in_voltage7_raw
/sys/bus/iio/devices/iio:device0/in_voltage3_raw  /sys/bus/iio/devices/iio:device0/in_voltage_scale
/sys/bus/iio/devices/iio:device0/in_voltage4_raw
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <PATH>` | `/sys/bus/iio/devices/iio:device0` | IIO device path |
| `-c` | `--channel <N>` | `4` | Voltage channel number |
| `-n` | `--count <N>` | `1` | Number of reads (1 second between reads) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Command:**

```bash
# read channel 2, sampling 5 times continuously
root@OK3588-UP5-buildroot:/# adc_example.py -c 2 -n 5
```

**Expected Terminal Output:**

For ADC details, refer to the user manual. This test uses `saradc2`. Connect **GPADC_A** to pin 1 of P2 and run the test:

```bash
root@OK3588-UP5-buildroot:~#  adc_example.py -c 2 -n 5
adc_example.py version: 1.0.0
[*] Initializing ADC reader (device: /sys/bus/iio/devices/iio:device0, channel: 2)...
[!] Note: 'in_voltage_scale' (mV/raw) is provided by the kernel IIO driver and is platform-specific.
    The formula 'voltage = raw * scale / 1000.0' works on all platforms without modification.
[*] Reading ADC channel 2, 5 time(s)...
  [1] Raw: 1559, Scale: 0.439453 mV, Voltage: 0.6851 V
  [2] Raw: 1558, Scale: 0.439453 mV, Voltage: 0.6847 V
  [3] Raw: 1561, Scale: 0.439453 mV, Voltage: 0.6860 V
  [4] Raw: 1559, Scale: 0.439453 mV, Voltage: 0.6851 V
  [5] Raw: 1559, Scale: 0.439453 mV, Voltage: 0.6851 V
[√] ADC reading complete.
```

---

## 3. Camera Capture Test

### 3.1 Program Overview

Camera capture is the foundation of embedded vision applications. Linux uses the V4L2 subsystem to uniformly abstract USB and MIPI cameras and exposes them to user space as `/dev/videoN` device nodes. RTSP network cameras are accessed directly through a URL.

OpenCV's `VideoCapture` can capture directly from both regular single-planar V4L2 devices and RTSP streams. For multi-planar MIPI cameras on Rockchip platforms, however, GStreamer must be used to bypass the OpenCV backend.

`camera_example.py` automatically detects device capabilities. For single-planar devices it takes the OpenCV path, warms up a number of frames and then captures one JPEG. For multi-planar devices it uses `gst-launch-1.0` to generate the JPEG. The final output is saved as `snapshot_<device name>.jpg`.

A successful test verifies camera capture and JPEG encoding.

### 3.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → detect device capabilities and open the camera → warm up, capture a frame, and save the JPEG. Key steps:

- Detect device capabilities and open the camera: first determine whether the device is purely multi-planar. The multi-planar path sets a flag to use GStreamer. The single-planar path opens the device with OpenCV and sets the requested resolution, exiting if opening fails.
- Warm up, capture a frame, and save the JPEG:
    - Multi-planar branch: build a `gst-launch-1.0 v4l2src ! videoconvert ! jpegenc ! multifilesink` pipeline (NV12 to JPEG) and call gst-launch to perform the capture
    - Single-planar branch: discard the `warmup` frames to let auto exposure and white balance settle, then capture one frame
    - Save the frame as a JPEG file with OpenCV
    - Print the save path and the actual resolution

### 3.3 Key Code Analysis

The `run_func` function in `camera_example.py` captures images through the multi-planar or single-planar branch.

```python
# Capture: warm up, capture one frame, and save
def run_func():
        import cv2

        # multi-planar device: capture directly with gst-launch and save JPEG, bypassing OpenCV
        if gst_direct:
                print("[*] Capturing frame via GStreamer...")
                cmd = [
                        'gst-launch-1.0', '-q',
                        f'v4l2src', f'device={device}', 'num-buffers=90', '!',
                        f'video/x-raw,format=NV12,width={width},height={height},framerate=30/1', '!',
                        'videoconvert', '!', 'jpegenc', '!',
                        'multifilesink', f'location={output}', 'max-files=1'
                ]
                result = subprocess.run(cmd)
                if result.returncode != 0:
                        print(f"{COLOR_RED}Error: GStreamer capture failed.{COLOR_RESET}", file=sys.stderr)
                        sys.exit(1)
                print(f"{COLOR_GREEN}[√] Saved: {output}{COLOR_RESET}")
                return

        # discard the first 'warmup' frames to let USB camera auto exposure and white balance settle
        if warmup > 0:
                print(f"[*] Warming up ({warmup} frame(s))...")
                for _ in range(warmup):
                        _cap.read()

        print("[*] Capturing frame...")
        ret, frame = _cap.read()
        _cap.release()

        if not ret or frame is None or frame.size == 0:
                print(f"{COLOR_RED}Error: captured frame is empty.{COLOR_RESET}", file=sys.stderr)
                sys.exit(1)

        if not cv2.imwrite(output, frame):
                print(f"{COLOR_RED}Error: failed to save image to '{output}'.{COLOR_RESET}", file=sys.stderr)
                sys.exit(1)

        h, w = frame.shape[:2]
        print(f"{COLOR_GREEN}[√] Saved: {output} ({w}x{h}){COLOR_RESET}")
```

### 3.4 Program Test

Run the test on the development board.

**Prerequisites:** The camera is correctly connected to the development board (USB, MIPI, or a reachable RTSP network path), the driver is loaded, and the `/dev/videoN` node exists. Single-planar capture requires `opencv-python`, and multi-planar capture requires GStreamer and the `v4l2src` plugin.

```bash
root@OK3588-UP5-buildroot:/# v4l2-ctl --list-devices		# list available camera nodes
rk_hdmirx (fdee0000.hdmirx-controller):
        /dev/video53

rkisp-statistics (platform: rkisp):
        /dev/video51
        /dev/video52

rkcif (platform:rkcif-mipi-lvds):
        /dev/video0
        /dev/video1
        /dev/video2
        /dev/video3
        /dev/video4
        /dev/video5
        /dev/video6
        /dev/video7
        /dev/video8
        /dev/video9
        /dev/video10
        /dev/media0

rkcif-mipi-lvds2 (platform:rkcif-mipi-lvds2):
        /dev/media1

rkcif-mipi-lvds3 (platform:rkcif-mipi-lvds3):
        /dev/media2

rkcif-mipi-lvds4 (platform:rkcif-mipi-lvds4):
        /dev/media3

rkisp_mainpath (platform:rkisp0-vir0):
        /dev/video44
        /dev/video45
        /dev/video46
        /dev/video47
        /dev/video48
        /dev/video49
        /dev/video50
        /dev/media4
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <path>` | — (required) | Camera device path or RTSP URL |
| `-o` | `--output <file>` | `snapshot_<dev>.jpg` | Output image filename |
| — | `--width <n>` | `1280` | Capture width in pixels |
| — | `--height <n>` | `720` | Capture height in pixels |
| `-w` | `--warmup <n>` | `3` | Number of warm-up frames to discard (ignored in the multi-planar branch) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Commands:**

```bash
# USB / MIPI camera
root@OK3588-UP5-buildroot:/# camera_example.py -d /dev/video44

# RTSP network camera
root@OK3588-UP5-buildroot:/# camera_example.py -d "rtsp://admin:pass@192.168.1.5:554/stream" --output cap.jpg
```

**Expected Terminal Output:**

```bash
camera_example.py -d /dev/video44
camera_example.py version: 1.1.0
[*] Opening camera: /dev/video44
[!] Note: multiplanar device, using GStreamer direct capture; warmup option ignored.
[*] Capturing frame via GStreamer...
Using mplane plugin for capture
[√] Saved: snapshot_video44.jpg
```

---

## 4. CPU Real-Time Test

### 4.1 Program Overview

CPU real-time performance is one of the core metrics of an embedded Linux system. It reflects how the system responds to interrupts and scheduling under high-priority tasks. CPU real-time performance can be tested with the `cyclictest` tool.

`cyclictest` creates a real-time priority thread (SCHED_FIFO) and measures periodic timer wake-up latency, providing a quantitative distribution of the system's real-time latency.

A successful test validates the latency measurement workflow. Use a PREEMPT_RT kernel to evaluate real-time performance further.

### 4.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → check the cyclictest dependency → run cyclictest and print the results. Key steps:

- Check the cyclictest dependency: use the `which` command to check whether `cyclictest` exists. If it is missing, prompt the user to install the `rt-tests` package and exit. A note reminds the user that cyclictest requires root privileges for RT scheduling.
- Run cyclictest and print the results:
    - Build the `cyclictest` command
    - Print the full cyclictest latency statistics table
    - Exit with an error on a nonzero exit code, and exit gracefully when the user presses Ctrl+C

### 4.3 Key Code Analysis

The `run_func` function in `cpu_example.py` schedules cyclictest to complete the real-time latency sampling.

```python
# Run the real-time test
def run_func():
        cmd = f"cyclictest -p {priority} -i {interval} -l {loops}"
        print(f"[*] Running cyclictest: priority={priority}, interval={interval}us, loops={loops}...")

        try:
                result = subprocess.run(
                        cmd, shell=True,
                        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                        text=True, timeout=600
                )
                # print the cyclictest output (including the latency statistics table)
                if result.stdout:
                        print(result.stdout)
                if result.returncode == 0:
                        print(f"{COLOR_GREEN}[√] CPU real-time test complete.{COLOR_RESET}")
                else:
                        print(f"{COLOR_RED}[×] cyclictest exited with error (code {result.returncode}).{COLOR_RESET}",
                              file=sys.stderr)
                        sys.exit(1)
        except subprocess.TimeoutExpired:
                print(f"{COLOR_RED}Error: cyclictest timed out.{COLOR_RESET}", file=sys.stderr)
                sys.exit(1)
        except KeyboardInterrupt:
                print(f"\n{COLOR_YELLOW}[!] Interrupted by user.{COLOR_RESET}")
```

### 4.4 Program Test

Run the test on the development board.

**Prerequisites:** `cyclictest` is installed on the board (`apt install rt-tests` or buildroot includes rt-tests), and the test runs with root privileges. It is recommended that the system use a PREEMPT_RT real-time kernel so that meaningful latency data can be obtained.

```bash
root@OK3588-UP5-buildroot:/# which cyclictest		# check the dependency
/usr/bin/cyclictest
root@OK3588-UP5-buildroot:/# nproc		# check the number of CPU cores
8
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-p` | `--priority <n>` | `99` | Real-time thread priority (1 to 99) |
| `-i` | `--interval <us>` | `1000` | Timer sampling interval in microseconds |
| `-l` | `--loops <n>` | `1000` | Number of samples |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Command:**

```bash
# sample 2000 times at a 500 microsecond timer interval
root@OK3588-UP5-buildroot:/# cpu_example.py --priority 80 --interval 500 --loops 2000
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:~# cpu_example.py --priority 80 --interval 500 --loops 2000
cpu_example.py version: 1.0.0
[*] Initializing CPU real-time test...
[!] Note: cyclictest requires root privileges for RT scheduling.
[*] Running cyclictest: priority=80, interval=500us, loops=2000...
# /dev/cpu_dma_latency set to 0us
policy: fifo: loadavg: 0.00 0.00 0.00 1/202 1310

T: 0 ( 1309) P:80 I:500 C:   2000 Min:      2 Act:    3 Avg:    2 Max:      18

[√] CPU real-time test complete.
```

---

## 5. System Date and Time Test

### 5.1 Program Overview

Linux maintains two sets of time at the same time: the **system software time** maintained by the kernel, and the **RTC hardware clock** powered by an independent battery. At each boot, `hwclock` writes the RTC time into the system software time. To make the system time persistent in the RTC, use `hwclock -w`.

`datetime_example.py` provides three usages: by default it only reads and prints the current system time, `--set "YYYY-MM-DD HH:MM:SS"` sets the system time, and adding `--hwclock` synchronizes the system time to the RTC.

A successful test verifies system clock access and RTC synchronization.

### 5.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → print the root privilege requirement → read and optionally set the time or synchronize the RTC. Key steps:

- Print the root privilege requirement: print a warning that setting the system time and writing the RTC require root privileges.
- Read and optionally set the time or synchronize the RTC:
    - Read the current system time, format it as `YYYY-MM-DD HH:MM:SS`, and print it
    - If `--set` is specified: parse the string into a UNIX timestamp and set the system time through `clock_settime(CLOCK_REALTIME)`. On insufficient permissions, print an error and exit
    - If `--hwclock` is specified: call `hwclock -w` to write the system time to the RTC. If the tool is missing or the write fails, print an error and exit
    - If neither is specified, only perform the read and print `[√] Datetime read complete.`

### 5.3 Key Code Analysis

The `run_func` function in `datetime_example.py` performs reading, setting, and RTC writing according to the selected option.

```python
# Perform time read, set, and synchronization operations
def run_func():
        # read and print the current system time
        now      = datetime.datetime.now()
        time_str = now.strftime("%Y-%m-%d %H:%M:%S")
        print(f"[*] Current system time: {time_str}")

        if set_time_str:
                ts = str_to_timestamp(set_time_str)
                if ts is None:
                        print(f"{COLOR_RED}Error: invalid time format '{set_time_str}'. "
                              f"Use \"YYYY-MM-DD HH:MM:SS\".{COLOR_RESET}", file=sys.stderr)
                        sys.exit(1)
                try:
                        time.clock_settime(time.CLOCK_REALTIME, ts)
                        print(f"{COLOR_GREEN}[√] System time set to: {set_time_str}{COLOR_RESET}")
                except PermissionError:
                        print(f"{COLOR_RED}Error: settimeofday failed (requires root).{COLOR_RESET}",
                              file=sys.stderr)
                        sys.exit(1)

        if do_hwclock:
                try:
                        subprocess.run(["hwclock", "-w"], check=True, capture_output=True, text=True)
                        print(f"{COLOR_GREEN}[√] System time synced to RTC via hwclock -w.{COLOR_RESET}")
                except FileNotFoundError:
                        print(f"{COLOR_RED}Error: hwclock -w failed (requires root and RTC device).{COLOR_RESET}",
                              file=sys.stderr)
                        sys.exit(1)
                except subprocess.CalledProcessError as e:
                        print(f"{COLOR_RED}Error: hwclock -w failed: {e.stderr.strip()}{COLOR_RESET}",
                              file=sys.stderr)
                        sys.exit(1)

        if not set_time_str and not do_hwclock:
                print(f"{COLOR_GREEN}[√] Datetime read complete.{COLOR_RESET}")
```

### 5.4 Program Test

Run the test on the development board.

**Prerequisites:** Setting the system time or writing the RTC requires root privileges. When writing the RTC, both the `hwclock` utility and the `/dev/rtc0` node must exist on the board.

```bash
root@OK3588-UP5-buildroot:/# date		# current system time
Mon May 12 14:30:00 UTC 2026
root@OK3588-UP5-buildroot:/# ls /dev/rtc*		# RTC nodes
/dev/rtc  /dev/rtc0
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-s` | `--set "YYYY-MM-DD HH:MM:SS"` | — | Set the system time to the specified value (requires root) |
| — | `--hwclock` | — | Write the system time to the RTC (`hwclock -w`, requires root) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Commands:**

```bash
# read the current system time
root@OK3588-UP5-buildroot:/# datetime_example.py

# set the system time
root@OK3588-UP5-buildroot:/# datetime_example.py -s "2026-04-25 10:30:00"

# set the system time and synchronize it to the RTC
root@OK3588-UP5-buildroot:/# datetime_example.py -s "2026-04-25 10:30:00" --hwclock
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:~# datetime_example.py
datetime_example.py version: 1.0.0
[*] Initializing datetime test...
[!] Note: setting system time and syncing RTC require root privileges.
[*] Current system time: 2024-01-24 22:46:01
[√] Datetime read complete.

root@OK3588-UP5-buildroot:~# datetime_example.py --set "2026-04-25 10:30:00"
datetime_example.py version: 1.0.0
[*] Initializing datetime test...
[!] Note: setting system time and syncing RTC require root privileges.
[*] Current system time: 2024-01-24 22:46:11
[√] System time set to: 2026-04-25 10:30:00

root@OK3588-UP5-buildroot:~# datetime_example.py --set "2026-04-25 10:30:00" --hwclock
datetime_example.py version: 1.0.0
[*] Initializing datetime test...
[!] Note: setting system time and syncing RTC require root privileges.
[*] Current system time: 2026-04-25 10:30:06
[√] System time set to: 2026-04-25 10:30:00
[√] System time synced to RTC via hwclock -w.

# after a power-cycle reboot
root@OK3588-UP5-buildroot:~# date
Sat Apr 25 10:30:38 UTC 2026
```

---

## 6. Extended GPIO Test

### 6.1 Program Overview

Extended GPIO is commonly used in embedded systems when the main controller does not provide enough GPIO pins. The Forlinx OK3588-UP5 platform exposes additional programmable pins through an I2C I/O expander. The Linux kernel manages GPIOs uniformly through a sysfs file interface.

`extgpio_example.py` uses the connector pin number, direction, and level value specified by the user to automatically parse the base number from debugfs, calculate the Linux GPIO number, and then perform export, direction setting, and read/write operations through sysfs, verifying that the extended GPIO transceiver chain works properly.

### 6.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → check that the sysfs interface is accessible → parse the base and perform GPIO read/write. Key steps:

- Check that the sysfs interface is accessible: determine whether `/sys/class/gpio/export` exists. If not, report root privileges and exit.
- Parse the base and perform GPIO read/write:
    - Match lines containing `i2c` in `/sys/kernel/debug/gpio` and parse the starting value in `GPIOs NNN-MMM` as the base
    - Calculate the Linux GPIO number by applying an offset based on the connector pin number range
    - If `/sys/class/gpio/gpioN` does not exist, write the pin number to `export` to export it
    - Write `out` or `in` to `direction` to set the direction
    - Output mode: write 0 or 1 to `value` and print `[√] ... set to HIGH/LOW`
    - Input mode: read `value` and print `[√] ... reads HIGH/LOW (n)`

### 6.3 Key Code Analysis

The `run_func` function in `extgpio_example.py` parses the base, calculates the pin number, and performs sysfs read/write.

```python
# Run the GPIO test
def run_func():
        base = get_gpio_base()
        if base < 0:
                sys.exit(1)
        print(f"[*] Detected GPIO base: {base}")

        # calculate the Linux GPIO number from the connector pin offset (for RK3576 extended IO)
        if 10 <= pin_offset <= 17:
                pin = base + pin_offset - 2
        elif 20 <= pin_offset <= 27:
                pin = base + pin_offset - 4
        else:
                pin = base + pin_offset
        print(f"[*] Linux GPIO number for P{pin_offset}: {pin}")

        if not export_gpio(pin, direction):
                sys.exit(1)

        if direction == "out":
                if set_gpio_value(pin, out_value) < 0:
                        sys.exit(1)
                level = "HIGH" if out_value else "LOW"
                print(f"{COLOR_GREEN}[√] GPIO P{pin_offset} (linux gpio{pin}) set to {level}.{COLOR_RESET}")
        else:
                val = read_gpio_value(pin)
                if val < 0:
                        sys.exit(1)
                level = "HIGH" if val else "LOW"
                print(f"{COLOR_GREEN}[√] GPIO P{pin_offset} (linux gpio{pin}) reads {level} ({val}).{COLOR_RESET}")
```

The helper function `get_gpio_base` parses the starting number of the I2C I/O expander controller in debugfs:

```python
# Extract the base value of the extended IO chip from /sys/kernel/debug/gpio
def get_gpio_base():
        try:
                with open(GPIO_DEBUG_PATH, "r") as f:
                        for line in f:
                                if "i2c" in line and "GPIOs" in line:
                                        # parse the "GPIOs NNN-MMM" format
                                        idx = line.find("GPIOs")
                                        rest = line[idx + 5:].strip()
                                        base_str = rest.split("-")[0].strip()
                                        if base_str.isdigit():
                                                return int(base_str)
        except OSError:
                pass
        print(f"{COLOR_RED}Error: cannot open {GPIO_DEBUG_PATH} (requires root) or no i2c GPIO chip found.{COLOR_RESET}",
              file=sys.stderr)
        return -1
```

### 6.4 Program Test

Run the test on the development board.

**Prerequisites:** Run as root. debugfs must be mounted (`/sys/kernel/debug/gpio` is readable). The GPIO pin under test must not be in use; for example, if P13 is used as the 4G/5G enable pin, that pin cannot be controlled.

```bash
root@OK3588-UP5-buildroot:/# grep i2c /sys/kernel/debug/gpio	# check the extended GPIO controller base
gpiochip6: GPIOs 485-508, parent: i2c/6-0023, 6-0023, can sleep:
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-n` | `--pin <n>` | `17` | Connector pin offset, corresponding to P00 to P27 |
| `-d` | `--direction <dir>` | `out` | Direction: `out` (output) or `in` (input) |
| `-s` | `--set <0\|1>` | `1` | Output level, only valid with `--direction out` |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Commands:**

```bash
# configure P25 as a high-level output
root@OK3588-UP5-buildroot:/# extgpio_example.py -n 25 -d out -s 1

# read the input level of P25
root@OK3588-UP5-buildroot:/# extgpio_example.py -n 25 -d in
```

**Expected terminal output** (using P25 as an example: check whether the GPIO number is correct, measure the output with a multimeter, and check the input value with high and low input levels):

```bash
root@OK3588-UP5-buildroot:~# extgpio_example.py -n 25 -d out -s 1
extgpio_example.py version: 1.0.0
[*] Initializing GPIO test (sysfs)...
[*] Detected GPIO base: 485
[*] Linux GPIO number for P25: 506
[√] GPIO P25 (linux gpio506) set to HIGH.


root@OK3588-UP5-buildroot:~# extgpio_example.py -n 25 -d in
extgpio_example.py version: 1.0.0
[*] Initializing GPIO test (sysfs)...
[*] Detected GPIO base: 485
[*] Linux GPIO number for P25: 506
[√] GPIO P25 (linux gpio506) reads HIGH (1).
```

---

## 7. File I/O Test

### 7.1 Program Overview

File read/write performance is a common indicator for evaluating eMMC, SD card, and network mounted file systems on embedded platforms. Linux places a page cache between user-space writes and the disk by default, so data may still be in memory after a normal `write`. For speed measurements, `fsync` must be used to flush data to disk and `/proc/sys/vm/drop_caches` must be used to clear the page cache, so that results close to the real physical device speed can be obtained.

`file_example.py` creates a temporary file with fixed content (each byte is 0xAA) in the specified directory. It records the write duration (including fsync), then clears the cache and reads the file back for comparison with the original data. It outputs the speed in MiB/s and verifies data integrity.

A successful test verifies storage read/write operations and provides throughput measurements for cross-platform comparison.

### 7.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → change to the target directory and print notes → measure write and read speed and verify data. Key steps:

- Change to the target directory and print notes: change the working directory to the location specified by `--dir`, and note that `drop_caches` requires root privileges, otherwise the read speed may appear higher than the real value.
- Measure write and read speed and verify data:
    - Build a buffer of `size` bytes in memory, all filled with 0xAA
    - Write stage: call `drop_caches` first, then open the file, write, and flush with `fsync`. Time the operation to obtain the write duration and MiB/s
    - Read stage: call `drop_caches` again, then open the file and read the full content. Time the operation to obtain the read duration and MiB/s
    - Delete the test file
    - Verify byte by byte that the read content matches the written content. On a mismatch, print the position of the first mismatching byte and exit
    - Output `[√] File I/O test passed. Data verified.`

### 7.3 Key Code Analysis

The `run_func` function in `file_example.py` measures write and read speed and verifies the data.

```python
# Measure file read/write speed and verify data
def run_func():
        # fill with 0xAA (consistent with the C version)
        data_in   = bytes([0xAA]) * data_size
        test_file = "data.bin"

        # write stage
        print(f"[*] Writing {data_size} bytes to {test_dir}/{test_file}...")
        drop_page_cache()

        t0 = time.perf_counter()
        try:
                with open(test_file, "wb") as f:
                        f.write(data_in)
                        f.flush()
                        os.fsync(f.fileno())
        except OSError as e:
                print(f"{COLOR_RED}Error: write failed: {e}{COLOR_RESET}", file=sys.stderr)
                sys.exit(1)
        write_ms = (time.perf_counter() - t0) * 1000
        write_mbs = (data_size / 1048576.0) / (write_ms / 1000.0)
        print(f"[*] Write: {write_ms:.3f} ms  ({write_mbs:.2f} MiB/s)")

        # read stage
        print(f"[*] Reading {test_dir}/{test_file}...")
        drop_page_cache()

        t0 = time.perf_counter()
        try:
                with open(test_file, "rb") as f:
                        data_out = f.read(data_size)
        except OSError as e:
                print(f"{COLOR_RED}Error: read failed: {e}{COLOR_RESET}", file=sys.stderr)
                sys.exit(1)
        read_ms = (time.perf_counter() - t0) * 1000
        read_mbs = (data_size / 1048576.0) / (read_ms / 1000.0)
        print(f"[*] Read:  {read_ms:.3f} ms  ({read_mbs:.2f} MiB/s)")

        # clean up the test file
        try:
                os.unlink(test_file)
        except OSError:
                pass

        # verify data
        if len(data_out) != data_size or data_in != data_out:
                print(f"{COLOR_RED}[×] Data mismatch.{COLOR_RESET}", file=sys.stderr)
                sys.exit(1)

        print(f"{COLOR_GREEN}[√] File I/O test passed. Data verified.{COLOR_RESET}")
```

### 7.4 Program Test

Run the test on the development board.

**Prerequisites:** Run as root to obtain real speeds (`drop_caches` requires root, otherwise the read speed is accelerated by the page cache and appears higher). The test directory must have enough free space.

```bash
root@OK3588-UP5-buildroot:/# df -h /		# check free space
Filesystem      Size  Used Avail Use% Mounted on
/dev/root        55G  2.1G   51G   4% /
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--dir <path>` | `.` | Test in the specified directory |
| `-s` | `--size <n>` | `1048576` | Data size in bytes (1 MiB by default) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Command:**

```bash
# run a 4 MiB test in /tmp
root@OK3588-UP5-buildroot:/# file_example.py --dir /tmp --size 4194304
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:/# file_example.py --dir /tmp --size 4194304
file_example.py version: 1.0.0
[*] Initializing file I/O test...
[!] Note: drop_caches requires root. Without root the page cache is not cleared,
    so read speed may appear faster than actual device speed.
[*] Writing 4194304 bytes to /tmp/data.bin...
[*] Page cache dropped.
[*] Write: 1.867 ms  (2142.19 MiB/s)
[*] Reading /tmp/data.bin...
[*] Page cache dropped.
[*] Read:  2.358 ms  (1696.68 MiB/s)
[√] File I/O test passed. Data verified.
```

---

## 8. I2C EEPROM Test

### 8.1 Program Overview

I2C is the most commonly used serial bus in embedded systems. Linux wraps each I2C bus as a `/dev/i2c-N` character device through `i2c-dev`.

`i2c_example.py` performs one write plus read-back verification on the EEPROM at address `0x51` and offset `4096` on `/dev/i2c-1` by default.

A successful test verifies EEPROM access over the I2C bus.

### 8.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → check that the I2C bus is accessible → write and read back for verification. Key steps:

- Check that the I2C bus is accessible: determine whether the `/dev/i2c-N` device node exists and exit with an error if not. Also print the bus, address, and offset parameters.
- Write and read back for verification:
    - Write stage: call `write_eeprom`, select the slave address through the `I2C_SLAVE` ioctl, send "2-byte internal address + data" in chunks based on the page size, and sleep 6 ms after each chunk so the EEPROM can complete its internal write cycle
    - Read stage: call `read_eeprom`, build two `i2c_msg` structures (one writes the 2-byte internal address, one reads `length` bytes), and complete the operation in a single transaction with the `I2C_RDWR` ioctl. This sends a RESTART instead of a STOP, avoiding an internal address reset in the EEPROM
    - Truncate at the first `\0` to restore the string and compare byte by byte with the written content
    - On a match, print `[√] I2C EEPROM read/write test passed.`

### 8.3 Key Code Analysis

The key parts of `i2c_example.py` are the `write_eeprom` and `read_eeprom` functions.

```python
# Write to the EEPROM page by page (AT24Cxx protocol: send the 2-byte address first, then the data)
def write_eeprom(bus_path, addr, offset, data):
        fd = os.open(bus_path, os.O_RDWR)
        try:
                fcntl.ioctl(fd, I2C_SLAVE, addr)
                written = 0
                while written < len(data):
                        page_off = (offset + written) % DEFAULT_PAGE_SIZE
                        chunk    = min(DEFAULT_PAGE_SIZE - page_off, len(data) - written)
                        cur_addr = offset + written
                        buf = bytes([(cur_addr >> 8) & 0xFF, cur_addr & 0xFF]) + data[written:written + chunk]
                        os.write(fd, buf)
                        written += chunk
                        time.sleep(0.006)  # wait for the EEPROM internal write cycle (typically 5 ms)
        finally:
                os.close(fd)


# Complete address setting and reading in one transaction with I2C_RDWR (avoids the address reset caused by a STOP)
def read_eeprom(bus_path, addr, offset, length):
        # build the write message: send the 2-byte EEPROM internal address
        addr_buf = ctypes.create_string_buffer(bytes([(offset >> 8) & 0xFF, offset & 0xFF]))
        # build the read message: receive 'length' bytes of data
        data_buf = ctypes.create_string_buffer(length)

        msgs = (_i2c_msg * 2)()
        msgs[0].addr  = addr
        msgs[0].flags = 0
        msgs[0].len   = 2
        msgs[0].buf   = ctypes.addressof(addr_buf)

        msgs[1].addr  = addr
        msgs[1].flags = I2C_M_RD
        msgs[1].len   = length
        msgs[1].buf   = ctypes.addressof(data_buf)

        rdwr = _i2c_rdwr()
        rdwr.msgs  = ctypes.addressof(msgs)
        rdwr.nmsgs = 2

        fd = os.open(bus_path, os.O_RDWR)
        try:
                fcntl.ioctl(fd, I2C_RDWR, rdwr)
        finally:
                os.close(fd)

        return bytes(data_buf)
```

### 8.4 Program Test

Run the test on the development board.

**Prerequisites:** The EEPROM is correctly soldered or connected to the I2C bus, the `/dev/i2c-N` device node exists, and the test runs as root.

```bash
root@OK3588-UP5-buildroot:/# i2cdetect -y 1		# scan devices on I2C-1
     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f
00:          -- -- -- -- -- -- -- -- -- -- -- -- --
50: -- 51 -- -- -- -- -- -- -- -- -- -- -- -- -- --
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-b` | `--bus <path>` | `/dev/i2c-1` | I2C bus device path |
| `-a` | `--addr <hex>` | `0x51` | 7-bit I2C address of the device |
| `-o` | `--offset <n>` | `4096` | Internal byte offset of the device |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Command:**

```bash
# specify i2c-1, 0x51, offset 4096 (the default values for this test; other devices can be tested as needed)
root@OK3588-UP5-buildroot:/# i2c_example.py -b /dev/i2c-1 -a 0x59 -o 4096
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:/# i2c_example.py -b /dev/i2c-1 -a 0x59 -o 4096
i2c_example.py version: 1.0.0
[*] Initializing I2C EEPROM test (bus: /dev/i2c-1, addr: 0x59, offset: 4096)...
[*] Writing 'Hello I2C' to EEPROM at offset 4096 (bus=/dev/i2c-1, addr=0x51)...
[*] Reading back 10 bytes from offset 4096...
[*] Read back: 'Hello I2C'
[√] I2C EEPROM read/write test passed.
```

---

## 9. Physical Memory Mapping Test

### 9.1 Program Overview

`/dev/mem` is a physical memory window device exposed by the Linux kernel. It allows user-space processes to directly read and write arbitrary physical addresses through mmap (root only). It is commonly used for bare-metal register debugging, inspecting or loading reserved memory regions, and sharing buffers with coprocessors. The OK3588-UP5 platform marks several `no-map` reserved regions in the device tree (for example several MiB starting at `0x47D00000`). These regions are not occupied by the kernel and can be used for safe test mappings.

`mem_physical_example.py` accepts a physical address and mapping length specified by the user and calls mmap to map that physical memory into the process virtual address space. When `--read` is added, the byte contents are printed in hexadecimal, 16 bytes per line. By default only the mapping is performed and no write is issued.

A successful test indicates that `/dev/mem`, `CONFIG_DEVMEM`, and the reserved region configuration are all correct.

### 9.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → check root privileges and `/dev/mem` → map the physical memory and optionally read it. Key steps:

- Check root privileges and `/dev/mem`: warn about the risk of writing to arbitrary physical addresses, use `geteuid` to determine whether the current user is root, and check whether `/dev/mem` exists.
- Map the physical memory and optionally read it:
    - Open `/dev/mem` with `O_RDWR | O_SYNC`
    - Use mmap to map `map_size` bytes from the target physical address into the process address space
    - If `--read` is specified, print the mapped contents in hexadecimal, 16 bytes per line
    - On an exception, print an explanation of the errno. For "Operation not permitted", note that the address may be in System RAM and blocked by `CONFIG_STRICT_DEVMEM`, and that a DTS `no-map` reserved region should be used instead
    - Before exiting, close the file descriptor and print `Mapping released.`

### 9.3 Key Code Analysis

The `run_func` function in `mem_physical_example.py` performs the mmap mapping and optional printing.

```python
# Run the physical memory mapping test (optionally read the contents after mapping)
def run_func():
        try:
                fd = os.open("/dev/mem", os.O_RDWR | os.O_SYNC)
        except OSError as e:
                print(f"{COLOR_RED}Error: cannot open /dev/mem: {e}{COLOR_RESET}", file=sys.stderr)
                sys.exit(1)

        try:
                with mmap.mmap(
                        fileno=fd,
                        length=map_size,
                        flags=mmap.MAP_SHARED,
                        prot=mmap.PROT_READ | mmap.PROT_WRITE,
                        offset=phys_addr
                ) as mm:
                        print(f"[*] Mapped physical address 0x{phys_addr:08X}, size={map_size} bytes.")

                        if do_read:
                                # read and print the memory contents in hexadecimal
                                print("[*] Memory content (hex bytes):")
                                values = [mm[i] for i in range(map_size)]
                                line   = "    "
                                for i, v in enumerate(values):
                                        line += f"{v:02X} "
                                        if (i + 1) % 16 == 0:
                                                print(line)
                                                line = "    "
                                if line.strip():
                                        print(line)
                                print(f"{COLOR_GREEN}[√] Physical memory read complete.{COLOR_RESET}")
                        else:
                                print(f"{COLOR_GREEN}[√] Physical memory mapped successfully (read-only mode, no write performed).{COLOR_RESET}")

        except OSError as e:
                print(f"{COLOR_RED}Error: mmap failed for 0x{phys_addr:08X}: {e}{COLOR_RESET}", file=sys.stderr)
                if "Operation not permitted" in str(e):
                        print("  Hint: address is in System RAM range, blocked by CONFIG_STRICT_DEVMEM.")
                        print("  Use a DTS 'no-map' reserved region instead.")
                sys.exit(1)
        finally:
                os.close(fd)

        print("[*] Mapping released.")
```

### 9.4 Program Test

Run the test on the development board.

**Prerequisites:** Run as root. The target physical address must be in a device tree `no-map` reserved region or in a peripheral register area.

```bash
root@OK3588-UP5-buildroot:/# ls /dev/mem		# confirm that /dev/mem exists
/dev/mem
root@OK3588-UP5-buildroot:/# cat /proc/iomem | head		# view the physical memory layout
0010f000-0010f0ff : 10f000.sram sram@10f000
00200000-083fffff : System RAM
  00410000-01dcffff : Kernel code
  01dd0000-0256ffff : reserved
  02570000-029dffff : Kernel data
  08300000-0834bfff : reserved
09400000-efffffff : System RAM
  10000000-1fffffff : reserved
  3c000000-3fffffff : reserved
  e9e00000-edeebfff : reserved
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-p` | `--phys <hex>` | `0x47D00000` | Physical address in hexadecimal |
| `-s` | `--size <n>` | `32` | Mapping length in bytes |
| — | `--read` | — | Read and print the contents after mapping |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Command:**

```bash
# map 64 bytes at 0x0010F000 and print the contents
root@OK3588-UP5-buildroot:/# mem_physical_example.py -p 0x0010F000 -s 64 --read
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:~# mem_physical_example.py -p 0x0010F000 -s 64 --read
mem_physical_example.py version: 1.0.0
[*] Initializing physical memory mapping test...
[!] Warning: writing to arbitrary physical addresses can crash the system.
    Ensure the target address is reserved/free before enabling writes.
    Requires root privileges.
[*] Mapped physical address 0x0010F000, size=64 bytes.
[*] Memory content (hex bytes):
    00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 00
    00 00 00 00 08 00 00 00 07 50 40 04 00 00 00 00
    00 00 00 00 00 00 00 00 00 00 00 00 5F 73 72 5F
    70 5F 74 72 6E 67 00 00 00 00 00 00 80 D1 F0 08
[√] Physical memory read complete.
[*] Mapping released.
```

---

## 10. NTP Test

### 10.1 Program Overview

NTP (Network Time Protocol) obtains high-precision time from public time servers over the network and can be used to calibrate the system time of embedded devices. Common client tools include `chronyd` and `ntpdate`. After obtaining an accurate system time, `hwclock -w` is usually used to write the time to the RTC so that the device keeps accurate time after a power-cycle reboot.

`ntp_example.py` performs a one-shot NTP synchronization through `chronyd -q` by default and then writes the system time to the RTC. If the network is unreachable or `--skip-ntp` is specified, the NTP step is skipped and the RTC is refreshed directly with the current system time.

A successful test verifies NTP synchronization and RTC updates.

### 10.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → check root privileges and hwclock → synchronize NTP and write the RTC. Key steps:

- Check root privileges and hwclock: use `geteuid` to confirm that the user must be root, and use `which` to check whether `hwclock` exists. If it is missing, prompt the user to install util-linux.
- Synchronize NTP and write the RTC:
    - In `--skip-ntp` mode, use the current system time directly as the time source
    - In the default mode, connect to `8.8.8.8:53` to test network reachability. If unreachable, fall back to the system time. If reachable, call `chronyd -q` to perform a one-shot synchronization and obtain the current system time
    - Format the time source as `YYYY-MM-DD HH:MM:SS` and print it
    - Set the system time through `clock_settime(CLOCK_REALTIME)`
    - Call `hwclock -w` to write the system time to the RTC. On failure, print an error and exit
    - Print the current system time and output `[√] NTP sync and RTC write all done.`

### 10.3 Key Code Analysis

The `run_func` function in `ntp_example.py` orchestrates time source selection, system time setting, and RTC writing.

```python
# Run NTP synchronization and RTC write
def run_func():
        # determine the time source
        if skip_ntp:
                print(f"{COLOR_YELLOW}[!] NTP sync skipped. Using current system time.{COLOR_RESET}")
                ts = time.time()
                msg = "using current system time (not NTP-calibrated)"
                success = True
        else:
                net_ok = check_network()
                if not net_ok:
                        print(f"{COLOR_YELLOW}[!] Network unreachable, falling back to current system time.{COLOR_RESET}")
                        ts = time.time()
                        msg = "network unreachable, using system time"
                        success = True
                else:
                        print("[*] Trying NTP sync via chronyd...")
                        success, ts, msg = get_ntp_time()

        if not success or ts is None:
                print(f"{COLOR_RED}[×] NTP sync failed: {msg}{COLOR_RESET}", file=sys.stderr)
                sys.exit(1)

        dt_str = datetime.datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")
        print(f"[*] Time source: {dt_str} ({msg})")

        # set the system time
        print("[*] Setting system time...")
        if not set_system_time(ts):
                sys.exit(1)
        print(f"{COLOR_GREEN}[√] System time set.{COLOR_RESET}")

        # write to the RTC
        print("[*] Writing system time to RTC (hwclock -w)...")
        code, _, err = run_command(["hwclock", "-w"])
        if code == 0:
                print(f"{COLOR_GREEN}[√] RTC write completed.{COLOR_RESET}")
        else:
                print(f"{COLOR_RED}Error: hwclock -w failed: {err}{COLOR_RESET}", file=sys.stderr)
                sys.exit(1)

        print(f"[*] Current time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{COLOR_GREEN}[√] NTP sync and RTC write all done.{COLOR_RESET}")
```

### 10.4 Program Test

Run the test on the development board.

**Prerequisites:** Run as root. The board’s root file system has `chronyd` installed (or another reachable NTP source) and `hwclock` available. The network can reach a public NTP service (`8.8.8.8:53` reachable is treated as connected).

```bash
root@OK3588-UP5-buildroot:/# which chronyd hwclock
/usr/sbin/chronyd
/sbin/hwclock
root@OK3588-UP5-buildroot:/# ping -c1 8.8.8.8		# confirm network connectivity
PING 8.8.8.8 (8.8.8.8) 56(84) bytes of data.
64 bytes from 8.8.8.8: icmp_seq=1 ttl=107 time=319 ms

--- 8.8.8.8 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 318.559/318.559/318.559/0.000 ms
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| — | `--skip-ntp` | — | Skip NTP and refresh the RTC with the current system time |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Commands:**

```bash
# NTP synchronization and RTC write
root@OK3588-UP5-buildroot:/# ntp_example.py

# skip NTP and only refresh the RTC
root@OK3588-UP5-buildroot:/# ntp_example.py --skip-ntp
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:~# ntp_example.py
ntp_example.py version: 1.0.0
[*] Initializing NTP sync and RTC write...
[*] Trying NTP sync via chronyd...
[*] Time source: 2026-05-12 10:27:24 (synced via chronyc makestep (existing service))
[*] Setting system time...
[√] System time set.
[*] Writing system time to RTC (hwclock -w)...
[√] RTC write completed.
[*] Current time: 2026-05-12 10:27:24
[√] NTP sync and RTC write all done.
```

---

## 11. TCP Socket Test

### 11.1 Program Overview

TCP is a connection-oriented, ordered, and reliable byte-stream transport protocol widely used for reliable data exchange between devices. This case contains a pair of echo server and client scripts. The server waits for one client connection and sends back the received bytes unchanged, while the client sends a message and verifies that the echo matches.

`tcp_server.py` listens on `0.0.0.0:8850` by default, accepts one connection, echoes once, and then exits. `tcp_client.py` connects to `127.0.0.1:8850` by default, sends `"Hello from TCP client!"`, and compares the echo.

A successful test verifies TCP socket communication.

### 11.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → print the listening or target information → send and receive data and verify. Key steps:

- Print listening or target information: the server prints `Initializing TCP echo server...`, and the client prints `Target: <ip>:<port>`.
- Send and receive data and verify:
    - Server: create an `AF_INET / SOCK_STREAM` socket and enable `SO_REUSEADDR`, call `bind` + `listen(3)`, and block on `accept` for one connection. Read 1024 bytes from the client, send them back unchanged with `sendall`, and print the received and echoed content. Exit after the connection closes
    - Client: create an `AF_INET / SOCK_STREAM` socket and connect to the server. Send the message with `sendall`, block on one `recv` to obtain the echo, and compare it byte by byte with the original message. On a match, print `[√] TCP echo test passed.`

### 11.3 Key Code Analysis

`run_func` in `tcp_server.py`:

```python
# Start the TCP echo service (accept one connection, echo, and exit)
def run_func():
        server_fd = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_fd.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        try:
                server_fd.bind(("0.0.0.0", listen_port))
        except OSError as e:
                print(f"{COLOR_RED}Error: bind to port {listen_port} failed: {e}{COLOR_RESET}", file=sys.stderr)
                server_fd.close()
                sys.exit(1)

        server_fd.listen(3)
        print(f"[*] Listening on port {listen_port} (waiting for one client)...")

        client_fd, addr = server_fd.accept()
        print(f"[*] Client connected: {addr[0]}:{addr[1]}")

        try:
                data = client_fd.recv(BUFFER_SIZE)
                if data:
                        msg = data.decode("utf-8", errors="replace")
                        print(f"[*] Received: {msg}")
                        client_fd.sendall(data)
                        print(f"[*] Echoed back: {msg}")
                        print(f"{COLOR_GREEN}[√] TCP echo server test passed.{COLOR_RESET}")
        finally:
                client_fd.close()

        server_fd.close()
        print("[*] Server closed.")
```

`run_func` in `tcp_client.py`:

```python
# Connect to the server, send a message, and receive the echo
def run_func():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((server_ip, server_port))
        print(f"[*] Connected to {server_ip}:{server_port}")

        try:
                sock.sendall(message.encode("utf-8"))
                print(f"[*] Sent: {message}")

                data = sock.recv(BUFFER_SIZE)
                echo = data.decode("utf-8", errors="replace")
                print(f"[*] Echo: {echo}")
                if echo == message:
                        print(f"{COLOR_GREEN}[√] TCP echo test passed.{COLOR_RESET}")
                else:
                        print(f"{COLOR_YELLOW}[!] Echo mismatch. Sent: '{message}', Got: '{echo}'{COLOR_RESET}")
        finally:
                sock.close()

        print("[*] Connection closed.")
```

### 11.4 Program Test

Run the test on the development board.

**Prerequisites:** The server must be listening before the client connects. A local loopback test requires no external network. For a cross-device test, ensure that the IP addresses of both devices are reachable and that the firewall is not blocking the listening port.

**Script command-line options (server `tcp_server.py`):**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-p` | `--port <n>` | `8850` | Listening port |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Script command-line options (client `tcp_client.py`):**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-s` | `--server <ip>` | `127.0.0.1` | Server IP |
| `-p` | `--port <n>` | `8850` | Server port |
| `-m` | `--message <msg>` | `Hello from TCP client!` | Message to send |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Commands (local loopback):**

```bash
# terminal 1: start the server
root@OK3588-UP5-buildroot:/# tcp_server.py &

# terminal 2: start the client
root@OK3588-UP5-buildroot:/# tcp_client.py
```

**Expected Terminal Output:**

```bash
 tcp_server.py &
[2] 1267
[1]   Done                    tcp_server.py
root@OK3588-UP5-buildroot:~# tcp_server.py version: 1.0.0
[*] Initializing TCP echo server...
[*] Listening on port 8850 (waiting for one client)...

root@OK3588-UP5-buildroot:~# tcp_client.py
tcp_client.py version: 1.0.0
[*] Initializing TCP echo client...
[*] Target: 127.0.0.1:8850
[*] Connected to 127.0.0.1:8850
[*] Sent: Hello from TCP client!
[*] Client connected: 127.0.0.1:40834
[*] Received: Hello from TCP client!
[*] Echoed back: Hello from TCP client!
[*] Echo: Hello from TCP client!
[√] TCP echo server test passed.
[√] TCP echo test passed.
[*] Server closed.
[*] Connection closed.
```

---

## 12. UDP Socket Test

### 12.1 Program Overview

UDP is a connectionless datagram protocol that does not guarantee reliable delivery. It is often used in applications with high real-time requirements that can tolerate a small amount of packet loss, such as video streaming, device discovery, and DNS.

`udp_server.py` listens on `0.0.0.0:8851` by default, echoes one datagram, and then exits. `udp_client.py` sends `"Hello from UDP client!"` to `127.0.0.1:8851` by default and sets a 10-second `recvfrom` timeout to avoid blocking indefinitely when the server is absent.

A successful test verifies UDP socket communication.

### 12.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → print the listening or target information → send and receive datagrams and verify. Key steps:

- Print listening or target information: the server prints an initialization log, and the client prints `Target: <ip>:<port>`.
- Send and receive datagrams and verify:
    - Server: create an `AF_INET / SOCK_DGRAM` socket and bind the listening port. Block on `recvfrom` waiting for a datagram, then echo it unchanged with `sendto`. Print `[√] UDP echo server test passed.` and close
    - Client: create a UDP socket and set a 10-second receive timeout. Send the message with `sendto`, obtain the echo with one `recvfrom`, and compare it with the original message. On a match, print `[√] UDP echo test passed.`. On a timeout, prompt that the server may not be running

### 12.3 Key Code Analysis

`run_func` in `udp_server.py`:

```python
# Start the UDP echo service (receive one datagram, echo, and exit)
def run_func():
        sockfd = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sockfd.bind(("0.0.0.0", listen_port))
        print(f"[*] Listening on UDP port {listen_port} (waiting for one datagram)...")

        data, client_addr = sockfd.recvfrom(BUFFER_SIZE)
        msg = data.decode("utf-8", errors="replace")
        print(f"[*] Received from [{client_addr[0]}:{client_addr[1]}]: {msg}")

        sockfd.sendto(data, client_addr)
        print(f"[*] Echoed back: {msg}")
        print(f"{COLOR_GREEN}[√] UDP echo server test passed.{COLOR_RESET}")

        sockfd.close()
        print("[*] Server closed.")
```

`run_func` in `udp_client.py`:

```python
# Send a UDP datagram and receive the echo
def run_func():
        sockfd = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        # set a receive timeout to avoid blocking indefinitely when the server is offline
        sockfd.settimeout(10.0)

        try:
                data = message.encode("utf-8")
                sockfd.sendto(data, (server_ip, server_port))
                print(f"[*] Sent: {message}")

                recv_data, _ = sockfd.recvfrom(BUFFER_SIZE)
                echo = recv_data.decode("utf-8", errors="replace")
                print(f"[*] Echo: {echo}")

                if echo == message:
                        print(f"{COLOR_GREEN}[√] UDP echo test passed.{COLOR_RESET}")
                else:
                        print(f"{COLOR_YELLOW}[!] Echo mismatch.{COLOR_RESET}")

        except socket.timeout:
                print(f"{COLOR_RED}Error: recvfrom timed out. Is the server running?{COLOR_RESET}",
                      file=sys.stderr)
                sockfd.close()
                sys.exit(1)
        finally:
                sockfd.close()

        print("[*] Done.")
```

### 12.4 Program Test

Run the test on the development board.

**Prerequisites:** The server must have bound and be listening before the client sends. A local loopback test requires no external network. For a cross-device test, the IP addresses of both devices must be reachable and the firewall must allow the listening port.

**Script command-line options (server `udp_server.py`):**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-p` | `--port <n>` | `8851` | Listening port |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Script command-line options (client `udp_client.py`):**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-s` | `--server <ip>` | `127.0.0.1` | Server IP |
| `-p` | `--port <n>` | `8851` | Server port |
| `-m` | `--message <msg>` | `Hello from UDP client!` | Message to send |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Commands (local loopback):**

```bash
# terminal 1: start the server
root@OK3588-UP5-buildroot:/# udp_server.py &

# terminal 2: start the client
root@OK3588-UP5-buildroot:/# udp_client.py
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:~# udp_server.py &
[1] 1270
root@OK3588-UP5-buildroot:~# udp_server.py version: 1.0.0
[*] Initializing UDP echo server...
[*] Listening on UDP port 8851 (waiting for one datagram)...

root@OK3588-UP5-buildroot:~# udp_client.py
udp_client.py version: 1.0.0
[*] Initializing UDP echo client...
[*] Target: 127.0.0.1:8851
[*] Sent: Hello from UDP client!
[*] Received from [127.0.0.1:52221]: Hello from UDP client!
[*] Echoed back: Hello from UDP client!
[√] UDP echo server test passed.
[*] Server closed.
[*] Echo: Hello from UDP client!
[√] UDP echo test passed.
[*] Done.
```

---

## 13. Audio Playback and Recording Test

### 13.1 Program Overview

The audio function of the development board relies on the audio codec and the SoC I2S controller. Linux manages them uniformly through the ALSA framework. Recording uses `arecord` to save microphone data as a PCM file, and playback uses `aplay` to play PCM data back through headphones or speakers.

`record.py` uses `arecord` to record N seconds of 16 kHz, 16-bit, 2-channel PCM and saves it as `record.pcm`. `play.py` uses `aplay` to play back the PCM file and uses `amixer` to enable the headphone output and set the volume. Together the two scripts complete the full record-to-playback loop test.

A successful test verifies audio capture, playback, codec routing, and volume control.

### 13.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → prompt the user to insert headphones or a microphone → start arecord or aplay and set the mixer. Key steps:

- Prompt to insert headphones or a microphone: the recording script prompts the user to insert a headset with a microphone before recording and prints the playback command. The playback script checks whether the input PCM file exists.
- Start arecord or aplay and set the mixer:
    - Recording script: build the `arecord -D <dev> -f S16_LE -r <rate> -c <ch> -d <sec> <output>` command and start it in the background
    - Playback script: build the `aplay -D <dev> -f S16_LE -r <rate> -c <ch> <input>` command and start it in the background
    - Wait one second for DAPM to complete routing initialization
    - Configure the codec through `amixer`. For recording, enable the input mixer `Left/Right Input Mixer MicP` on and set the `ADC` volume. For playback, set the `Headphone` volume and enable `hp switch` and the Output Mixer DAC
    - Wait for the background arecord or aplay process to finish. An exit code of 0 is treated as success

### 13.3 Key Code Analysis

`run_func` in `record.py`:

```python
# Perform the recording operation
def run_func():
        print(f"[*] Recording {record_sec} seconds to {output_file} (rate={sample_rate}, ch={channels})...")

        cmd = [
                "arecord",
                "-D", device,
                "-f", "S16_LE",
                "-r", str(sample_rate),
                "-c", str(channels),
                "-d", str(record_sec),
                output_file
        ]

        # start arecord in the background so that ALSA DAPM can complete device initialization
        # before the mixer routing is set. The Rockchip BSP resets mixer controls when the PCM
        # device is opened, so the settings must be applied after arecord starts
        proc = subprocess.Popen(cmd)

        # wait for arecord to open the device and complete DAPM initialization,
        # then set the microphone routing and volume
        import time
        time.sleep(1.0)
        _set_capture_volume()

        ret = proc.wait()
        if ret != 0:
                print(f"{COLOR_RED}Error: arecord failed with exit code {ret}.{COLOR_RESET}", file=sys.stderr)
                sys.exit(1)

        print(f"{COLOR_GREEN}[√] Recording complete. Saved to {output_file}.{COLOR_RESET}")
```

`run_func` in `play.py`:

```python
# Play back a PCM file
def run_func():
        print(f"[*] Playing {input_file} (device={device}, rate={sample_rate}, ch={channels})...")

        cmd = [
                "aplay",
                "-D", device,
                "-f", "S16_LE",
                "-r", str(sample_rate),
                "-c", str(channels),
                input_file
        ]

        # start aplay in the background and set the headphone routing after DAPM initialization
        proc = subprocess.Popen(cmd)

        import time
        time.sleep(1.0)
        _set_playback_volume()

        ret = proc.wait()
        if ret != 0:
                print(f"{COLOR_RED}Error: aplay failed with exit code {ret}.{COLOR_RESET}", file=sys.stderr)
                sys.exit(1)

        print(f"{COLOR_GREEN}[√] Playback complete.{COLOR_RESET}")
```

### 13.4 Program Test

Run the test on the development board.

**Prerequisites:** `alsa-utils` is installed on the board, and headphones or a microphone are correctly inserted.

```bash
root@OK3588-UP5-buildroot:/# aplay -l		# list available PCM devices
**** List of PLAYBACK Hardware Devices ****
card 1: rockchipnau8822 [rockchip-nau8822], device 0: dailink-multicodecs nau8822-hifi-0 [dailink-multicodecs nau8822-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
card 2: rockchiphdmi0 [rockchip-hdmi0], device 0: rockchip-hdmi0 i2s-hifi-0 [rockchip-hdmi0 i2s-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
card 3: rockchipdp1 [rockchip,dp1], device 0: rockchip,dp1 spdif-hifi-0 [rockchip,dp1 spdif-hifi-0]
  Subdevices: 1/1
  Subdevice #0: subdevice #0
```

**Script command-line options (recording `record.py`):**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <dev>` | `hw:1,0` | ALSA capture device |
| `-r` | `--rate <n>` | `16000` | Sample rate in Hz |
| `-c` | `--channels <n>` | `2` | Number of channels |
| `-t` | `--time <n>` | `3` | Recording duration in seconds |
| `-o` | `--output <file>` | `record.pcm` | Output PCM file |
| `-V` | `--volume <n>` | `255` | ADC capture volume (0 to 255) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Script command-line options (playback `play.py`):**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <dev>` | `hw:1,0` | ALSA playback device |
| `-r` | `--rate <n>` | `16000` | Sample rate in Hz |
| `-c` | `--channels <n>` | `2` | Number of channels |
| `-i` | `--input <file>` | `record.pcm` | Input PCM file |
| `-V` | `--volume <n>` | `50` | Headphone volume (0 to 63, 50 is ear-safe) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Commands:**

```bash
# record for 3 seconds first
root@OK3588-UP5-buildroot:/# record.py

# then play it back
root@OK3588-UP5-buildroot:/# play.py
```

**Expected Terminal Output (recording):**

```bash
root@OK3588-UP5-buildroot:~# record.py
record.py version: 1.0.0
[*] Initializing audio recording...
[!] Note: insert a headset with microphone before recording.
    Play back with: aplay -D hw:1,0 -f S16_LE -r 16000 -c 2 record.pcm
[*] Recording 3 seconds to record.pcm (rate=16000, ch=2)...
Recording WAVE 'record.pcm' : Signed 16 bit Little Endian, Rate 16000 Hz, Stereo
[√] Recording complete. Saved to record.pcm.
[*] Playback: aplay -D hw:1,0 -f S16_LE -r 16000 -c 2 record.pcm

root@OK3588-UP5-buildroot:~# play.py
play.py version: 1.0.0
[*] Initializing audio playback...
[!] Note: insert headphones. Volume range: 0-63 (50 is ear-safe).
[*] Playing record.pcm (device=hw:1,0, rate=16000, ch=2)...
Playing WAVE 'record.pcm' : Signed 16 bit Little Endian, Rate 16000 Hz, Stereo
[√] Playback complete.

# your own recording can be heard during playback
```

---

## 14. SQLite Database Test

### 14.1 Program Overview

SQLite is the most widely used lightweight relational database in embedded systems. It requires zero configuration, has no server process, and stores data in a single file. It is widely used for local configuration, logs, and caching on devices. The Python standard library includes the `sqlite3` module, so no additional dependency is needed.

`sqlite_example.py` opens a SQLite database at the specified path, creates the `users(id, name, age)` table, inserts two records, and then queries and prints the results by column name, demonstrating the complete CREATE to INSERT to SELECT flow.

A successful test verifies SQLite operation for local data storage.

### 14.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → delete any leftover database file → create the table, insert, query, and print. Key steps:

- Delete any leftover database file: try to unlink the old database file to avoid data accumulation on repeated runs. If the file does not exist, ignore it.
- Create the table, insert, query, and print:
    - Connect to (or create) the SQLite database
    - Run `CREATE TABLE IF NOT EXISTS users (id PRIMARY KEY AUTOINCREMENT, name, age)` and commit
    - Run `INSERT INTO users VALUES ('Alice', 30), ('Bob', 25)` and commit
    - Run `SELECT id, name, age FROM users` to obtain the result set
    - Print each row in the form of column name plus value
    - Close the connection and print `[√] SQLite read/write test passed.`

### 14.3 Key Code Analysis

The `run_func` function in `sqlite_example.py` demonstrates the complete CRUD flow.

```python
# Create a SQLite table, insert data, and query
def run_func():
        sql_create = (
                "CREATE TABLE IF NOT EXISTS users ("
                "id   INTEGER PRIMARY KEY AUTOINCREMENT,"
                "name TEXT    NOT NULL,"
                "age  INTEGER);"
        )
        sql_insert = "INSERT INTO users (name, age) VALUES ('Alice', 30), ('Bob', 25);"
        sql_select = "SELECT id, name, age FROM users;"

        conn = sqlite3.connect(db_file)
        print(f"[*] Database opened: {db_file}")

        try:
                cur = conn.cursor()

                # create the table
                cur.execute(sql_create)
                conn.commit()
                print("[*] Table created.")

                # insert data
                cur.execute(sql_insert)
                conn.commit()
                print("[*] Data inserted.")

                # query and print
                print("[*] Query results:")
                cur.execute(sql_select)
                rows = cur.fetchall()
                col_names = [desc[0] for desc in cur.description]
                for row in rows:
                        for name, val in zip(col_names, row):
                                print(f"    {name} = {val}")
                        print()
        finally:
                conn.close()

        print(f"{COLOR_GREEN}[√] SQLite read/write test passed.{COLOR_RESET}")
```

### 14.4 Program Test

Run the test on the development board.

**Prerequisites:** The board provides the Python 3 standard library (the `sqlite3` module is built in and needs no extra installation), and the running directory is writable.

```bash
root@OK3588-UP5-buildroot:/# python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
3.44.2
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-f` | `--file <path>` | `test.db` | SQLite database file path |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Command:**

```bash
# specify a custom output file path
root@OK3588-UP5-buildroot:/# sqlite_example.py -f /tmp/my.db
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:~# sqlite_example.py -f /tmp/my.db
sqlite_example.py version: 1.0.0
[*] Initializing SQLite test...
[*] Database opened: /tmp/my.db
[*] Table created.
[*] Data inserted.
[*] Query results:
    id = 1
    name = Alice
    age = 30

    id = 2
    name = Bob
    age = 25

[√] SQLite read/write test passed.
```

---

## 15. Periodic Timer Test (`timerfd`)

### 15.1 Program Overview

`timerfd` is a Linux interface that represents a timer as a file descriptor and can be integrated into event loops such as `epoll / select` like an ordinary fd. Its behavior is as follows: the user creates a timerfd and sets a period; on each expiration the fd becomes readable, and reading 8 bytes returns the number of expirations accumulated since the last read. Compared with POSIX `timer_create` plus signal callbacks, it is better suited to event-driven frameworks.

`timerfd_example.py` uses ctypes to call the libc `timerfd_create` and `timerfd_settime` functions to create and start a `CLOCK_MONOTONIC` periodic timer. It then blocks on reads from the fd at the specified interval and exits when the accumulated number of expirations reaches the target.

A successful test verifies periodic timer events using `timerfd`.

### 15.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → print the timer configuration → create the timerfd and read expiration events. Key steps:

- Print the timer configuration: print `Interval: <ms> ms | Count: <n>`.
- Create the timerfd and read expiration events:
    - Call `timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)` through ctypes to create the timer fd
    - Build `itimerspec` with `struct.pack` (the first delay equals the period) and call `timerfd_settime` to start it
    - Read 8 bytes from the fd in a blocking loop. Each read returns the number of expirations since the previous read. Accumulate and print `total / this read`
    - Close the fd when the accumulated count reaches the target
    - Print `[√] timerfd test passed. <n> events received.`

### 15.3 Key Code Analysis

The key parts of `timerfd_example.py` are `_timerfd_settime` and `run_func`, which demonstrate the itimerspec ABI and fd event reading.

```python
# Call libc timerfd_settime to set a periodic timer
# struct itimerspec layout (64-bit):
#   it_interval.tv_sec(q), it_interval.tv_nsec(q), it_value.tv_sec(q), it_value.tv_nsec(q)
def _timerfd_settime(fd, ms):
        sec  = ms // 1000
        nsec = (ms % 1000) * 1_000_000
        # first firing delay = interval, then repeat with it_interval
        buf = ctypes.create_string_buffer(struct.pack("qqqq", sec, nsec, sec, nsec))
        ret = _libc.timerfd_settime(fd, 0, buf, None)
        if ret < 0:
                errno = ctypes.get_errno()
                raise OSError(errno, os.strerror(errno))


# Create a timerfd and wait for the specified number of timer events
def run_func():
        tfd = _timerfd_create()
        _timerfd_settime(tfd, interval_ms)

        print(f"[*] Timer started. Waiting for {target_count} events...")
        total = 0

        try:
                while total < target_count:
                        # read returns 8 bytes, the number of expirations accumulated since the last read
                        raw = os.read(tfd, 8)
                        expirations = struct.unpack("Q", raw)[0]
                        total += expirations
                        print(f"[*] Timer fired: total={total} (this read={expirations})")
        finally:
                os.close(tfd)

        print(f"{COLOR_GREEN}[√] timerfd test passed. {total} events received.{COLOR_RESET}")
```

### 15.4 Program Test

Run the test on the development board.

**Prerequisites:** The kernel supports `timerfd_create` (supported by default in 5.x kernels), and the board’s root file system provides libc.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-i` | `--interval <n>` | `100` | Timer period in milliseconds |
| `-c` | `--count <n>` | `10` | Number of expirations to wait for |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Command:**

```bash
# 500 ms period, wait for 5 expirations
root@OK3588-UP5-buildroot:/# timerfd_example.py -i 500 -c 5
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:~# timerfd_example.py -i 500 -c 5
timerfd_example.py version: 1.0.0
[*] Initializing timerfd test...
[*] Interval: 500 ms | Count: 5
[*] Timer started. Waiting for 5 events...
[*] Timer fired: total=1 (this read=1)
[*] Timer fired: total=2 (this read=1)
[*] Timer fired: total=3 (this read=1)
[*] Timer fired: total=4 (this read=1)
[*] Timer fired: total=5 (this read=1)
[√] timerfd test passed. 5 events received.
```

---

## 16. UART Test

### 16.1 Program Overview

UART (serial port) is the most commonly used low-speed serial communication interface in embedded systems and is widely used for debug output, module communication, and I/O expansion. Linux abstracts UART as a character device such as `/dev/ttySN` (or `/dev/ttyUSBN` and `/dev/ttymxcN`). Applications can use `open / read / write` together with `termios` to configure the baud rate, data bits, parity, and flow control.

`uart_example.py` supports both server and client modes. In server mode (`-L`), it opens the specified serial port, blocks on reads, and echoes the data back unchanged, acting as the echo endpoint for another development board. In client mode, it sends a message, reads the echo in a loop, and compares it. Connecting two boards (TX of A to RX of B, RX of A to TX of B, and GND connected together) completes the serial transceiver test.

A successful test verifies UART communication and `termios` configuration.

### 16.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → print the initialization log according to the role → send and receive data and verify according to the mode. Key steps:

- Print the initialization log according to the role: in server mode, prompt that the device is being listened on and that Ctrl+C stops it. In client mode, prompt the user to start the server on the peer board first.
- Send and receive data and verify according to the mode:
    - Common steps: map the integer baud rate to the termios B* constant; call `open_serial` to open the serial port with `O_RDWR | O_NOCTTY | O_SYNC`, and use `tcgetattr / tcsetattr` to configure 8N1, disable software and hardware flow control, disable canonical and echo modes, and set VMIN / VTIME according to the role (server blocks indefinitely, client uses a pure timeout)
    - Server mode: enter an infinite loop blocking on read, write the received data back unchanged, and exit on Ctrl+C
    - Client mode: write the message encoded in UTF-8, read in a loop until `msglen` bytes have been received or a timeout occurs, then compare byte by byte with the original message if data was received. On a match, print `[√] UART client test passed.`

### 16.3 Key Code Analysis

The key parts of `uart_example.py` are `open_serial` and `run_func`.

```python
# Open and configure the serial port (8N1, no flow control, raw mode)
def open_serial(portname, speed, vtime_ds):
        fd = os.open(portname, os.O_RDWR | os.O_NOCTTY | os.O_SYNC)
        tty = termios.tcgetattr(fd)

        # set input and output baud rates
        tty[4] = speed  # c_ispeed
        tty[5] = speed  # c_ospeed

        # c_cflag: 8N1, local, enable receiver
        tty[2] = (tty[2] & ~termios.CSIZE) | termios.CS8
        tty[2] |= (termios.CLOCAL | termios.CREAD)
        tty[2] &= ~(termios.PARENB | termios.PARODD | termios.CSTOPB | termios.CRTSCTS)

        # c_iflag: disable software flow control, raw input
        tty[0] &= ~(termios.IXON | termios.IXOFF | termios.IXANY | termios.IGNBRK)

        # c_oflag: raw output; c_lflag: raw mode (disable canonical, echo, etc.)
        tty[1] = 0
        tty[3] = 0

        # c_cc: VMIN/VTIME
        tty[6][termios.VMIN]  = 1 if vtime_ds == 0 else 0
        tty[6][termios.VTIME] = vtime_ds

        termios.tcsetattr(fd, termios.TCSANOW, tty)
        print(f"[*] Opened {portname} at {baud_rate} baud.")
        return fd


# Run the serial transceiver test
def run_func():
        speed = baud_to_speed(baud_rate)

        if listen_mode:
                # server mode: block on read indefinitely and echo unchanged
                fd = open_serial(device, speed, 0)
                print(f"[*] Server listening on {device}. Press Ctrl+C to stop.")
                try:
                        while True:
                                data = os.read(fd, BUF_SIZE)
                                if not data:
                                        continue
                                msg = data.decode("utf-8", errors="replace")
                                print(f"[*] Recv {len(data)} bytes: {msg}")
                                os.write(fd, data)
                                print(f"[*] Echoed {len(data)} bytes.")
                except KeyboardInterrupt:
                        print(f"\n{COLOR_YELLOW}[!] Server stopped by user.{COLOR_RESET}")
                finally:
                        os.close(fd)
                return

        # client mode: send a message, wait for echo, and verify
        msglen = len(message.encode("utf-8"))
        fd = open_serial(device, speed, timeout_s * 10)

        try:
                msg_bytes = message.encode("utf-8")
                os.write(fd, msg_bytes)
                print(f"[*] Sent {msglen} bytes via {device}: {message}")

                # read in a loop until the complete echo is received or a timeout occurs
                buf = b""
                while len(buf) < msglen:
                        chunk = os.read(fd, msglen - len(buf))
                        if not chunk:
                                break
                        buf += chunk
        finally:
                os.close(fd)

        if buf == msg_bytes:
                print(f"{COLOR_GREEN}[√] UART client test passed.{COLOR_RESET}")
```

### 16.4 Program Test

Run the test on the development board.

**Prerequisites:** The UART controller is enabled and the serial device node `/dev/ttySN` exists. When connecting two boards, cross-connect TX and RX on both ends, connect the grounds together, and use the same baud rate.

```bash
root@OK3588-UP5-buildroot:/# ls /dev/ttyS*		# list available serial ports
/dev/ttyS5  /dev/ttyS6  /dev/ttyS7  /dev/ttyS9
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <dev>` | `/dev/ttyS5` | Serial device |
| `-b` | `--baud <n>` | `115200` | Baud rate |
| `-L` | `--listen` | — | Server mode: continuously receive and echo |
| `-m` | `--message <msg>` | `Hello Serial!` | Client mode: message to send |
| `-t` | `--timeout <n>` | `5` | Client mode: timeout in seconds for waiting for the echo |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Commands (loopback test):**

```bash
# send on serial port /dev/ttyS5 and receive on /dev/ttyS7
# start the server listening on /dev/ttyS5
root@OK3588-UP5-buildroot-A:/# uart_example.py -L -d /dev/ttyS5 &

# start the client to send a message via /dev/ttyS7
root@OK3588-UP5-buildroot-B:/# uart_example.py -d /dev/ttyS7 -m "Test 123"
```

**Expected Terminal Output (loopback test):**

On the OK3588-UP5, these two serial ports are RS-485, so an RS-485 cross test can be performed.

```bash
root@OK3588-UP5-buildroot:~# uart_example.py -L -d /dev/ttyS5 &
[1] 1271
root@OK3588-UP5-buildroot:~# uart_example.py version: 1.0.0
[*] Initializing UART server...
[!] Note: listening on /dev/ttyS5. Connect peer TX to this RX. Ctrl+C to stop.
[*] Opened /dev/ttyS5 at 115200 baud.
[*] Server listening on /dev/ttyS5. Press Ctrl+C to stop.

root@OK3588-UP5-buildroot:~# uart_example.py -d /dev/ttyS7 -m "Test 123"
uart_example.py version: 1.0.0
[*] Initializing UART client...
[!] Note: run server first on peer board:
    python3 uart_example.py -L --device /dev/ttyS7
[*] Opened /dev/ttyS7 at 115200 baud.
[*] Sent 8 bytes via /dev/ttyS7: Test 123
[*] Recv 8 bytes: Test 123
[*] Echoed 8 bytes.
[*] Recv 8 bytes via /dev/ttyS7: Test 123
[√] UART client test passed.
```

---

## 17. Watchdog Test

### 17.1 Program Overview

A watchdog is a hardware protection mechanism in embedded systems that prevents software from hanging. The kernel or a user program periodically "feeds the watchdog" (resets the watchdog timer). If the watchdog is not fed before the configured timeout expires, the hardware triggers a system reset. Linux exposes the watchdog to user space through the `/dev/watchdog` character device, with several ioctl commands defined in `<linux/watchdog.h>` for setting the timeout, enabling, feeding, and disabling.

`watchdog_example.py` demonstrates the complete watchdog interaction flow: set the timeout with `WDIOC_SETTIMEOUT` (the kernel returns the actual value set), enable with `WDIOC_SETOPTIONS(WDIOS_ENABLECARD)`, feed N times with `WDIOC_KEEPALIVE`, and finally disable with `WDIOC_SETOPTIONS(WDIOS_DISABLECARD)` and close the device.

A successful test verifies watchdog operation and control of the keepalive interval.

### 17.2 Program Workflow

Workflow: print the script name and version → parse command-line arguments → print the watchdog configuration → execute the complete ioctl sequence. Key steps:

- Print the watchdog configuration: print the device path, timeout in seconds, feeding interval, and feeding count.
- Execute the complete ioctl sequence:
    - Open `/dev/watchdog` with `O_WRONLY` to obtain an fd
    - Write the timeout in seconds with `WDIOC_SETTIMEOUT`. The kernel fills in the effective value, which is printed
    - Enable the watchdog with `WDIOC_SETOPTIONS(WDIOS_ENABLECARD)`, telling the kernel to enter user-space feeding mode
    - Loop N times: sleep for `interval` seconds and then call `WDIOC_KEEPALIVE`, printing `Feed i/N` each time
    - Disable the watchdog with `WDIOC_SETOPTIONS(WDIOS_DISABLECARD)`, handing feeding control back to the kernel
    - Close the fd and print `[√] Watchdog test passed.`

### 17.3 Key Code Analysis

The `run_func` function in `watchdog_example.py` executes the ioctl sequence of opening, setting the timeout, enabling, feeding, and disabling.

```python
# Open the watchdog, set the timeout, feed periodically, then disable and close
def run_func():
        try:
                fd = os.open(device, os.O_WRONLY)
        except OSError as e:
                print(f"{COLOR_RED}Error: failed to open '{device}': {e}{COLOR_RESET}", file=sys.stderr)
                sys.exit(1)

        print(f"[*] Watchdog device opened: {device}")

        # set the timeout (WDIOC_SETTIMEOUT is read/write; the kernel returns the actual value set)
        try:
                buf = bytearray(struct.pack("i", timeout_sec))
                fcntl.ioctl(fd, WDIOC_SETTIMEOUT, buf)
                actual = struct.unpack("i", buf)[0]
                print(f"[*] Watchdog timeout set to {actual} s")
        except OSError as e:
                print(f"{COLOR_RED}Error: WDIOC_SETTIMEOUT failed: {e}{COLOR_RESET}", file=sys.stderr)
                os.close(fd)
                sys.exit(1)

        # enable the watchdog (hand feeding control to user space)
        fcntl.ioctl(fd, WDIOC_SETOPTIONS, struct.pack("i", WDIOS_ENABLECARD))
        print("[*] Watchdog enabled (userspace feeding mode)")

        # feed feed_count times, with interval_sec seconds between feeds
        for i in range(1, feed_count + 1):
                time.sleep(interval_sec)
                fcntl.ioctl(fd, WDIOC_KEEPALIVE, struct.pack("i", 0))
                print(f"[*] Feed {i}/{feed_count}: watchdog keepalive sent")

        # disable the watchdog (hand feeding control back to the kernel)
        try:
                fcntl.ioctl(fd, WDIOC_SETOPTIONS, struct.pack("i", WDIOS_DISABLECARD))
                print("[*] Watchdog disabled")
        except OSError as e:
                print(f"{COLOR_YELLOW}[!] Warning: WDIOC_SETOPTIONS(DISABLE) failed: {e}{COLOR_RESET}")

        os.close(fd)
        print(f"{COLOR_GREEN}[√] Watchdog test passed. {feed_count} feeds completed.{COLOR_RESET}")
```

### 17.4 Program Test

Run the test on the development board.

**Prerequisites:** Run as root. The watchdog driver is enabled in the kernel and the `/dev/watchdog` node exists.

```bash
root@OK3588-UP5-buildroot:/# ls /dev/watchdog*		# list watchdog devices
/dev/watchdog  /dev/watchdog0
```

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <path>` | `/dev/watchdog` | Watchdog device path |
| `-t` | `--timeout <n>` | `5` | Watchdog timeout in seconds |
| `-i` | `--interval <n>` | `2` | Feeding interval in seconds |
| `-c` | `--count <n>` | `3` | Number of feeds before disabling |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Example Test Command:**

```bash
# use the watchdog0 node with a 10-second timeout, feed every 6 seconds, and disable after 3 feeds
root@OK3588-UP5-buildroot:/# watchdog_example.py -d /dev/watchdog0 -t 10 -i 6 -c 3
```

**Expected Terminal Output:**

```bash
root@OK3588-UP5-buildroot:~# watchdog_example.py -d /dev/watchdog0 -t 10 -i 6 -c 3
watchdog_example.py version: 1.0.0
[*] Initializing watchdog test...
[*] Device: /dev/watchdog0 | Timeout: 10 s | Interval: 6 s | Count: 3
[*] Watchdog device opened: /dev/watchdog0
[*] Watchdog timeout set to 11 s
[*] Watchdog enabled (userspace feeding mode)
[*] Feed 1/3: watchdog keepalive sent
[*] Feed 2/3: watchdog keepalive sent
[*] Feed 3/3: watchdog keepalive sent
[*] Watchdog disabled
[√] Watchdog test passed. 3 feeds completed.
```
