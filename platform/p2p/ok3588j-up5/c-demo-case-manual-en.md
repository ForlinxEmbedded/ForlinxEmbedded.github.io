# C Development Example Manual

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 04/12/2026 | V1.0 | Initial manual, including 20 test cases: 4G/5G, ADC, camera, CAN, CPU, datetime, extgpio, file, I2C, mem_anonymous, mem_physical, socket_tcp, socket_udp, sound, sqlite, uart, watchdog, wifi, timerfd, and rtc |

## Overview

This manual describes the C-language hardware interface examples for the evaluation board, including cellular connectivity, ADC acquisition, Bluetooth device scanning, camera capture, CAN communication, CPU real-time performance, system time, extended GPIO, file I/O, I2C EEPROM, memory mapping, TCP and UDP echo, audio recording and playback, SQLite, UART, watchdog, Wi-Fi, timers, and RTC.

## Intended Readers

This manual is intended for software developers.

## Application Scope

This manual applies to Linux on the Forlinx OK3588 platform. Adapt the examples as necessary for other platforms.

## Preparation

### Development Environment

- Host development environment: Ubuntu 22.04 64-bit
- Qt Creator version: Qt Creator 4.7.0 (based on Qt 5.11.1)
- Cross toolchain: aarch64-linux-gnu
- Board bootloader: u-boot-2017.09
- Board kernel: linux-6.1.141
- Board Qt version: qt5.15.11

### Source Path

🛤️ Path: `User Materials\5-Examples and Patches\c_demos`

### Program Compilation

The examples use Makefiles. Build a single example in its subdirectory, or build all examples from the top-level `c_demos/` directory.

```bash
# set the cross-compilation toolchain
export PATH=$PATH:/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin

# compile all cases (run in the top-level c_demos/ directory)
make

# compile a single case (enter the corresponding subdirectory and run)
cd 4g5g && make
```

The following table lists the build outputs and dependencies:

| Program | Source Directory | Compilation Output | External Dependencies |
| --- | --- | --- | --- |
| 4G/5G dial-up | `4g5g/` | `4g5g_example` | None |
| ADC read | `adc/` | `adc` | None |
| Camera capture | `camera/` | `camera` | OpenCV + `libswresample` (packaged in `camera/lib/`) |
| CAN bus | `can/` | `can` | None |
| CPU real-time | `cpu/` | `cpu` | `cyclictest` (runtime dependency on the board) |
| System date and time | `datetime/` | `datetime` | None |
| Extended GPIO | `extgpio/` | `extgpio` | None |
| File read/write | `file/` | `file` | None |
| I2C EEPROM | `i2c/` | `i2c` | None |
| Anonymous memory | `mem_anonymous/` | `mem_anonymous` | None |
| Physical memory | `mem_physical/` | `mem_physical` | None |
| TCP echo | `socket_tcp/` | `tcp_server`, `tcp_client` | None |
| UDP echo | `socket_udp/` | `udp_server`, `udp_client` | None |
| Audio recording | `sound/` | `record` | `libasound.so` |
| Audio playback | `sound/` | `play` | `libasound.so` |
| SQLite database | `sqlite/` | `sqlite` | `libsqlite3.so` |
| Serial port transceiver | `uart/` | `uart` | None |
| Watchdog | `watchdog/` | `watchdog` | None |
| WiFi connection | `wifi/` | `wifi` | `wpa_supplicant`, `udhcpc` (runtime dependencies on the board) |
| timerfd timer | `timerfd/` | `timerfd` | None |
| RTC clock | `rtc/` | `rtc` | None |

---

## 1. 4G/5G Connectivity Test

### 1.1 Program Overview

4G (LTE) and 5G (NR) are cellular communication standards and provide wireless wide-area network access for embedded devices. On Linux, 4G/5G modules are usually connected to the host through a USB interface, enumerated as a network interface (such as `usb0` or `wwan0`), and use the dedicated dial-up tool `quectelCM` to establish a data connection, with DHCP assigning an IP address to the interface.

`4g5g_example` calls the `quectelCM` tool to dial the 4G/5G module and polls for the network interface to obtain an IP address, verifying whether the module's dial-up function is functioning correctly.

- Execution workflow: check dependencies → terminate old processes → bring down interface → dial in the background → poll for IP → clean up → output result

### 1.2 Key Code Analysis

1. Initialization: check `quectelCM` availability and the network interface

```c
static void init_func(void)
{
    char		path[128];
    struct stat	st;

    printf("[*] Initializing...\n");

    // check whether quectelCM is available
    if (system("which quectelCM > /dev/null 2>&1") != 0) {
        fprintf(stderr, COLOR_RED "Error: 'quectelCM' not found. Please install it first.\n" COLOR_RESET);
        exit(-1);
    }

    // check whether the specified network interface exists (the /sys/class/net/<iface> directory indicates registration)
    snprintf(path, sizeof(path), "/sys/class/net/%s", iface);
    if (stat(path, &st) != 0) {
        fprintf(stderr, COLOR_RED "Error: network interface '%s' not found.\n" COLOR_RESET, iface);
        printf(COLOR_YELLOW "[!] Available interfaces: " COLOR_RESET);
        fflush(stdout);
        system("ls /sys/class/net/ | tr '\\n' ' ' && echo");
        exit(-1);
    }
}
```

2. Terminate existing processes and bring down the interface

```c
// forcibly terminate any existing quectelCM processes to avoid conflicts
printf("[*] Killing existing quectelCM processes...\n");
system("killall -9 quectelCM 2>/dev/null || true");

// bring down the specified interface to ensure a clean dial-up environment
printf("[*] Bringing down %s...\n", iface);
snprintf(cmd, sizeof(cmd), "ifconfig %s down 2>/dev/null || true", iface);
system(cmd);
```

3. Start `quectelCM` dial-up in the background

```c
// start quectelCM in the background and write logs to /tmp to avoid polluting the current directory
printf("[*] Starting quectelCM...\n");
system("quectelCM > /tmp/quectelCM.log 2>&1 &");
```

4. Poll for the interface to obtain an IP

```c
// poll in a loop, waiting for the interface to obtain an IP (determined by Mask:255.255)
printf("[*] Waiting for IP assignment on %s (max %ds)...\n", iface, wait_time);
for (i = 0; i < wait_time; i++) {
    sleep(1);
    snprintf(cmd, sizeof(cmd),
        "ifconfig %s 2>/dev/null | grep -q 'Mask:255\\.255'", iface);
    if (system(cmd) == 0) {
        printf(COLOR_GREEN "[√] %s got IP successfully.\n" COLOR_RESET, iface);
        result = 0;
        break;
    }
    printf("[*] Waiting... (%d/%ds)\n", i + 1, wait_time);
}
```

5. Clean up resources and output the result

```c
printf("[*] Cleaning up...\n");
system("killall quectelCM 2>/dev/null || true");
system("rm -f /tmp/quectelCM.log");
snprintf(cmd, sizeof(cmd), "ifconfig %s down 2>/dev/null || true", iface);
system(cmd);

if (result == 0) {
    printf(COLOR_GREEN "[√] 4G/5G connection test passed.\n" COLOR_RESET);
    exit(0);
} else {
    fprintf(stderr, COLOR_RED "[×] 4G/5G connection test failed: "
        "%s did not get IP within %ds.\n" COLOR_RESET, iface, wait_time);
    exit(-1);
}
```

### 1.3 Program Test

**Prerequisites:** The 4G/5G module is connected to the board and recognized by the kernel (confirm the interface name with `ls /sys/class/net/`), and `quectelCM` is installed on the board.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-i` | `--iface <name>` | `wwan0/usb0` | Network interface name corresponding to the 4G/5G module |
| `-t` | `--time <n>` | `20` | Maximum seconds to wait for IP assignment |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# use the default interface usb0 and wait 20 seconds
Target# ./4g5g_example

# specify the interface wwan0 and wait 30 seconds
Target# ./4g5g_example --iface wwan0 --time 30
```

**Expected Terminal Output (Default Parameters):**

```bash
Target# ./4g5g_example
4g5g_example version: 1.0.0                                 # print program version
[*] Initializing...                                         # initialization begins, checking quectelCM and the network interface
[*] Killing existing quectelCM processes...                 # terminate any existing quectelCM processes to avoid conflicts
[*] Bringing down usb0...                                   # bring down the interface for a clean dial-up environment
[*] Starting quectelCM...                                   # start the quectelCM dial-up program in the background
[*] Waiting for IP assignment on usb0 (max 20s)...          # poll for IP, up to 20 seconds
[*] Waiting... (1/20s)                                      # second 1, the interface has not obtained an IP yet
[*] Waiting... (2/20s)                                      # second 2, continuing to wait
[√] usb0 got IP successfully.                               # usb0 obtained an IP address successfully
[*] Cleaning up...                                          # cleanup: terminate quectelCM, delete logs, bring down interface
[√] 4G/5G connection test passed.                           # the full dial-up test flow passed verification
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Dial-up succeeded and the interface obtained an IP |
| `-1` | Dial-up failed, parameter error, or missing dependency |

---

## 2. ADC Read Test

### 2.1 Program Overview

An ADC (Analog-to-Digital Converter) converts continuous analog signals into digital values and is commonly used for sensor data acquisition, battery monitoring, and similar applications. The Linux kernel manages ADCs uniformly through the IIO (Industrial I/O) subsystem, exposing sampled data as sysfs virtual files:

- `in_voltageN_raw`: the raw sample value of channel N (integer)
- `in_voltage_scale`: the scale factor (mV/raw), written by the kernel driver

Voltage conversion formula: `voltage (V) = raw × scale / 1000.0`. This formula works on all platforms without modification.

`adc` reads the IIO sysfs nodes and calculates and prints the voltage of the specified channel.

- Execution workflow: parse arguments → print unit notes → read raw and scale in a loop → calculate voltage → print result

### 2.2 Key Code Analysis

1. Read the ADC raw value and scale factor

```c
static int read_adc(long *raw_out, double *scale_out)
{
    char path[MAX_PATH_LEN];
    FILE *fp;

    snprintf(path, sizeof(path), "%s/in_voltage%d_raw", device_path, channel);
    fp = fopen(path, "r");
    if (!fp) {
        fprintf(stderr, COLOR_RED "Error: cannot open raw file: %s\n" COLOR_RESET, path);
        return -1;
    }
    fscanf(fp, "%ld", raw_out);
    fclose(fp);

    snprintf(path, sizeof(path), "%s/in_voltage_scale", device_path);
    fp = fopen(path, "r");
    if (!fp) {
        fprintf(stderr, COLOR_RED "Error: cannot open scale file: %s\n" COLOR_RESET, path);
        return -1;
    }
    fscanf(fp, "%lf", scale_out);
    fclose(fp);

    return 0;
}
```

2. Sample in a loop and calculate voltage

```c
static void run_func(void)
{
    long raw;
    double scale, voltage;
    int i;

    printf("[*] Reading ADC channel %d, %d time(s)...\n", channel, count);

    for (i = 0; i < count; i++) {
        if (read_adc(&raw, &scale) != 0)
            return;

        voltage = raw * scale / 1000.0;
        printf("  [%d] Raw: %ld, Scale: %.6f mV, Voltage: %.4f V\n",
            i + 1, raw, scale, voltage);

        if (i < count - 1)
            sleep(1);
    }

    printf(COLOR_GREEN "[√] ADC reading complete.\n" COLOR_RESET);
}
```

### 2.3 Program Test

**Prerequisites:** The board's ADC hardware is operational and the IIO device node `/sys/bus/iio/devices/iio:device0/` exists.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <PATH>` | `/sys/bus/iio/devices/iio:device0` | IIO device path |
| `-c` | `--channel <N>` | `4` | Voltage channel number |
| `-n` | `--count <N>` | `1` | Number of reads (1-second interval between reads) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# read once by default (channel 4)
Target# ./adc

# read channel 4, sampling 5 times continuously
Target# ./adc --channel 4 --count 5

# specify a different IIO device and channel
Target# ./adc --device /sys/bus/iio/devices/iio:device1 --channel 0
```

Expected terminal output (using `./adc --channel 4 --count 5` as an example):

```bash
Target# ./adc --channel 4 --count 5
adc version: 1.0.0                                                                                     # print program version
[*] Initializing ADC reader...                                                                         # initialization begins
[!] Note: 'in_voltage_scale' (mV/raw) is provided by the kernel IIO driver and is platform-specific.  # the scale factor is provided by the kernel IIO driver and is platform-specific
    The formula 'voltage = raw * scale / 1000.0' works on all platforms without modification.          # the voltage conversion formula is universal and needs no modification
[*] Reading ADC channel 4, 5 time(s)...                                                                # begin reading channel 4, 5 samples total
  [1] Raw: 2197, Scale: 0.439453 mV, Voltage: 0.9655 V                                                # sample 1: raw value, scale factor, and converted voltage
  [2] Raw: 2198, Scale: 0.439453 mV, Voltage: 0.9659 V                                                # sample 2 result
  [3] Raw: 2199, Scale: 0.439453 mV, Voltage: 0.9664 V                                                # sample 3 result
  [4] Raw: 2232, Scale: 0.439453 mV, Voltage: 0.9809 V                                                # sample 4 result
  [5] Raw: 2239, Scale: 0.439453 mV, Voltage: 0.9839 V                                                # sample 5 result
[√] ADC reading complete.                                                                              # sampling complete, program exits
```

**Verification:** Adjust the potentiometer on the board and verify that the reported voltage changes, indicating that the ADC read function is functioning correctly.

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Reading completed normally |
| `-1` | Parameter error or failure to open the ADC node |

---

## 3. Camera Capture Test

### 3.1 Program Overview

In Linux, cameras are accessed through the V4L2 (Video4Linux2) framework, and the kernel creates a `/dev/videoN` device node for each video device. V4L2 supports two capture modes: single-planar (`VIDEO_CAPTURE`) and multi-planar (`VIDEO_CAPTURE_MPLANE`). OpenCV's `cv::VideoCapture` supports single-planar devices; multi-planar devices, commonly seen on MIPI ISP outputs, need to be captured through a GStreamer pipeline.

`camera` captures one frame from the specified camera and saves it as a JPEG file. It automatically detects the device type to select the proper capture path, and supports USB cameras, MIPI cameras, and RTSP network video streams.

- Execution workflow: detect device type → open camera → discard warm-up frames → capture one frame → save JPEG

### 3.2 Key Code Analysis

1. Detect whether the device uses the multi-planar format

```c
// Check whether a V4L2 device is purely multi-planar (the default OpenCV backend cannot read it, so GStreamer is required)
static bool is_mplane_device(const char *path)
{
    struct v4l2_capability cap;
    int fd = open(path, O_RDONLY | O_NONBLOCK);
    if (fd < 0)
        return false;
    bool result = (ioctl(fd, VIDIOC_QUERYCAP, &cap) == 0)
        && (cap.capabilities & V4L2_CAP_VIDEO_CAPTURE_MPLANE)
        && !(cap.capabilities & V4L2_CAP_VIDEO_CAPTURE);
    close(fd);
    return result;
}
```

2. Open the camera and set the resolution (normal devices)

```c
// Normal device: OpenCV path
cap.open(device_path);
cap.set(cv::CAP_PROP_FRAME_WIDTH,  width);
cap.set(cv::CAP_PROP_FRAME_HEIGHT, height);

if (!cap.isOpened()) {
    fprintf(stderr, COLOR_RED "Error: cannot open camera: %s\n" COLOR_RESET, device_path);
    exit(-1);
}

printf(COLOR_YELLOW "[!] Note: resolution setting may be ignored for RTSP sources.\n" COLOR_RESET);
printf("[*] Requested resolution: %dx%d, warmup frames: %d\n", width, height, warmup);
```

3. Discard warm-up frames, then capture one frame and save it

```c
// Discard the first 'warmup' frames to allow auto exposure and white balance to settle
if (warmup > 0) {
    printf("[*] Warming up (%d frame(s))...\n", warmup);
    for (i = 0; i < warmup; i++)
        cap >> frame;
}

printf("[*] Capturing frame...\n");
cap >> frame;

if (frame.empty()) {
    fprintf(stderr, COLOR_RED "Error: captured frame is empty.\n" COLOR_RESET);
    cap.release();
    exit(-1);
}

if (!cv::imwrite(output_file, frame)) {
    fprintf(stderr, COLOR_RED "Error: failed to save image: %s\n" COLOR_RESET, output_file);
    cap.release();
    exit(-1);
}

cap.release();
printf(COLOR_GREEN "[√] Saved: %s (%dx%d)\n" COLOR_RESET,
    output_file, frame.cols, frame.rows);
```

4. Capture from multi-planar devices through GStreamer

```c
// Multi-planar device: capture directly with gst-launch and save JPEG, bypassing OpenCV
if (gst_direct) {
    printf("[*] Capturing frame via GStreamer...\n");
    // num-buffers=90 (30 fps x 3 s) gives the camera enough time to warm up; multifilesink max-files=1
    // keeps overwriting the file so that only the last frame (with stable colors) is retained
    snprintf(cmd, sizeof(cmd),
        "gst-launch-1.0 -q v4l2src device=%s num-buffers=90 ! "
        "video/x-raw,format=NV12,width=%d,height=%d,framerate=30/1 ! "
        "videoconvert ! jpegenc ! multifilesink location=%s max-files=1",
        device_path, width, height, output_file);
    if (system(cmd) != 0) {
        fprintf(stderr, COLOR_RED "Error: GStreamer capture failed.\n" COLOR_RESET);
        exit(-1);
    }
    printf(COLOR_GREEN "[√] Saved: %s\n" COLOR_RESET, output_file);
    return;
}
```

5. Automatically generate the output filename (multi-camera scenario)

```bash
// When --output is not specified explicitly, generate the filename from the last segment of the device
// path to prevent multiple cameras from overwriting each other
// Example: /dev/video0 -> snapshot_video0.jpg
if (!output_set) {
    const char *dev_name = strrchr(device_path, '/');
    dev_name = dev_name ? dev_name + 1 : device_path;
    snprintf(auto_output, sizeof(auto_output), "snapshot_%s.jpg", dev_name);
    output_file = auto_output;
}
```

### 3.3 Program Test

**Prerequisites:** The camera is connected to the development board and recognized by the kernel (the device node is visible with `ls /dev/video*`). For MIPI multi-planar cameras, GStreamer must be installed.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <PATH>` | — | Camera device path or RTSP URL (**required**) |
| `-o` | `--output <FILE>` | Auto-generated (for example `snapshot_video0.jpg`) | Output image filename |
| — | `--width <N>` | `1280` | Capture width in pixels |
| — | `--height <N>` | `720` | Capture height in pixels |
| `-w` | `--warmup <N>` | `3` | Number of warm-up frames to discard before capture |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Note: `--width` / `--height` usually have no effect on RTSP cameras, because the resolution is determined by the video stream itself.**

Test Commands:

```bash
# USB/MIPI camera; snapshot_video44.jpg is generated automatically
Target# ./camera --device /dev/video44

# Specify the resolution (1080p) and output filename
Target# ./camera --device /dev/video0 --width 1920 --height 1080 --output photo.jpg

# Capture from multiple cameras at the same time (each writes to its own file)
Target# ./camera --device /dev/video0 &
Target# ./camera --device /dev/video1 &

# RTSP network camera
Target# ./camera --device rtsp://admin:123456@192.168.1.5:554/stream --output cap.jpg
```

Expected terminal output (USB/MIPI single-planar camera, using `./camera --device /dev/video58` as an example):

```bash
Target# ./camera --device /dev/video58
camera version: 1.1.0                                                # print program version
[*] Opening camera: /dev/video58                                      # detect device type and open the camera
[!] Note: resolution setting may be ignored for RTSP sources.        # note: RTSP camera resolution is determined by the stream
[*] Requested resolution: 1280x720, warmup frames: 3                 # display the requested resolution and warm-up frame count
[*] Warming up (3 frame(s))...                                       # discard the first 3 frames to let exposure and white balance settle
[*] Capturing frame...                                               # capture one frame
[√] Saved: snapshot_video58.jpg (1280x720)                            # image saved; filename and actual resolution are displayed
```

Expected terminal output (MIPI multi-planar camera, using `./camera --device /dev/video44` as an example):

```bash
Target# ./camera --device /dev/video44
camera version: 1.1.0                                                                       # print program version
[*] Opening camera: /dev/video44                                                            # multi-planar device detected; switch to the GStreamer path
[!] Note: multiplanar device, using GStreamer direct capture; warmup option ignored.        # note: OpenCV is bypassed and the warm-up option is ignored
[*] Capturing frame via GStreamer...                                                        # capture through GStreamer and save as JPEG
[√] Saved: snapshot_video44.jpg                                                             # image saved
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Capture succeeded |
| `-1` | Parameter error, camera open failure, empty frame, or save failure |

---

## 4. CAN Bus Test

### 4.1 Program Overview

CAN (Controller Area Network) is a differential serial bus widely used in industrial control, automotive electronics, and similar applications. The Linux kernel provides a unified CAN interface through the SocketCAN subsystem. Each CAN controller corresponds to a network interface (such as `can0` or `can1`), and applications send and receive raw frames through `PF_CAN` + `SOCK_RAW` sockets. Both classic CAN frames (up to 8 bytes of payload) and CAN FD frames (up to 64 bytes of payload) are supported.

`can` provides two working modes: sender and receiver. CAN/CAN FD transmission and reception can be verified in a single-interface loopback setup or with two interfaces connected by hardware. Interface parameters (bitrate and control mode) can also be configured directly through netlink, without depending on the `ip link` command.

- Sender flow: optional interface configuration → open socket → send frame → wait for echo frame → verify data
- Receiver flow: optional interface configuration → open socket → listen for target frame → echo frame back

### 4.2 Key Code Analysis

1. Configure CAN interface parameters through netlink

```c
// Set CAN parameters (bitrate and control mode) through netlink
static void iface_set_can(void)
{
    // Initialize an RTM_NEWLINK request with nested IFLA_LINKINFO / IFLA_INFO_DATA settings
    memset(&req, 0, sizeof(req));
    req.nlh.nlmsg_type  = RTM_NEWLINK;
    req.nlh.nlmsg_flags = NLM_F_REQUEST | NLM_F_ACK;

    // Set the arbitration segment bitrate
    bt.bitrate = (uint32_t)bitrate;
    addattr(&req.nlh, sizeof(req), IFLA_CAN_BITTIMING, &bt, sizeof(bt));

    // Set the control mode (loopback / FD)
    cm.mask |= CAN_CTRLMODE_LOOPBACK;
    if (can_loopback)
        cm.flags |= CAN_CTRLMODE_LOOPBACK;
    addattr(&req.nlh, sizeof(req), IFLA_CAN_CTRLMODE, &cm, sizeof(cm));

    // Send the netlink message and check the ACK
    send(nl_fd, &req, req.nlh.nlmsg_len, 0);
}
```

2. Unified read/write interface that hides the difference between classic and FD frames

```c
// Unified frame write interface
static ssize_t can_write(int s, canid_t id, const uint8_t *data, int len)
{
    if (can_fd) {
        struct canfd_frame f;
        f.can_id = id;
        f.len    = (uint8_t)len;
        f.flags  = CANFD_BRS;	// use the higher data segment bitrate
        memcpy(f.data, data, len);
        return write(s, &f, sizeof(f));
    } else {
        struct can_frame f;
        f.can_id  = id;
        f.can_dlc = (uint8_t)len;
        memcpy(f.data, data, len);
        return write(s, &f, sizeof(f));
    }
}
```

3. Sender mode: send and wait for echo verification

```c
// The sender transmits a fixed payload and waits for the receiver to echo it
static void run_sender(int s)
{
    const uint8_t payload[8] = "HelloCAN";

    can_write(s, tx_id, payload, 8);	// send a frame with ID=tx_id
    printf("[*] Waiting for echo frame (ID=0x%03X)...\n", rx_id);

    while (1) {
        can_read(s, &recv_id, recv_data, &recv_len);
        if (recv_id != rx_id)
            continue;	// filter out frames other than the target

        if (recv_len == 8 && memcmp(recv_data, payload, 8) == 0)
            printf(COLOR_GREEN "[√] Echo verified. Test passed.\n" COLOR_RESET);
        break;
    }
}
```

4. Receiver mode: listen and echo

```c
// The receiver listens for tx_id frames and echoes them back with rx_id
static void run_receiver(int s)
{
    while (1) {
        can_read(s, &recv_id, recv_data, &recv_len);
        if (recv_id != tx_id)
            continue;
        can_write(s, rx_id, recv_data, recv_len);
        printf(COLOR_GREEN "[√] Echo sent: ID=0x%03X\n" COLOR_RESET, rx_id);
        break;
    }
}
```

### 4.3 Program Test

**Prerequisites:** The CAN interface is recognized by the kernel (`can0` and others are visible with `ip link show`). The loopback test needs no external wiring. For the dual-interface hardware test, the H and L lines of the two CAN transceivers must be connected correspondingly.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-i` | `--interface <IFACE>` | `can0` | CAN interface name |
| `-m` | `--mode <MODE>` | `sender` | Working mode: `sender` or `receiver` |
| — | `--tx-id <HEX>` | `0x100` | Frame ID sent by the sender |
| — | `--rx-id <HEX>` | `0x101` | Echo frame ID awaited by the sender |
| — | `--bitrate <N>` | `0` (skip configuration) | Configure the interface bitrate (requires root) |
| — | `--dbitrate <N>` | — | CAN FD data segment bitrate (used with `--fd`) |
| — | `--fd` | — | Enable CAN FD mode |
| — | `--loopback` | — | Enable software loopback mode |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Test Commands (single-interface loopback, classic CAN):**

```bash
# Start the receiver first (runs in the background)
Target# ./can --bitrate 500000 --loopback --mode receiver &

# Then start the sender (the interface has already been configured by the receiver)
Target# ./can --mode sender
```

**Test Commands (two interfaces connected by hardware, classic CAN):**

```bash
# can0 as receiver
Target# ./can -i can0 --bitrate 500000 --mode receiver &

# can1 as sender
Target# ./can -i can1 --bitrate 500000 --mode sender
```

**Expected Terminal Output (loopback mode, sender side):**

```bash
Target# ./can --mode sender
can version: 1.1.0                                      # print program version
[*] Interface : can0                                    # current interface
[*] Mode      : sender                                  # working mode
[*] TX ID     : 0x100                                   # sent frame ID
[*] RX ID     : 0x101                                   # expected echo frame ID
[*] Sending CAN frame: ID=0x100, Data=HelloCAN          # send the fixed test payload
[*] Waiting for echo frame (ID=0x101)...                # wait for the receiver to echo the frame
[*] Echo received: ID=0x101, Data=HelloCAN              # echo frame received
[√] Echo verified. Test passed.                         # data verification passed
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Transmission and reception verification passed |
| `-1` | Parameter error, interface configuration failure, or transmission/reception error |

---

## 5. CPU Real-Time Test

### 5.1 Program Overview

Real-time operating systems (RTOS) and real-time Linux (RT-Linux) require task response latency to stay within an acceptable range. `cyclictest` is the standard tool for Linux real-time performance testing. It periodically wakes up a high-priority RT thread, records the wake-up latency (the difference between the expected time and the actual time), and calculates the minimum, average, and maximum latency values to evaluate the real-time capability of the system.

`cpu` performs the CPU real-time test by invoking `cyclictest` to verify the RT-Linux scheduling capability of the board.

- Execution workflow: check whether `cyclictest` is available → build command parameters → run the test → output latency statistics

### 5.2 Key Code Analysis

1. Initialization: check the `cyclictest` dependency

```c
static void init_func(void)
{
    printf("[*] Initializing CPU real-time test...\n");
    if (system("which cyclictest > /dev/null 2>&1") != 0) {
        fprintf(stderr, COLOR_RED "Error: 'cyclictest' not found. Install rt-tests package.\n" COLOR_RESET);
        exit(-1);
    }
    printf(COLOR_YELLOW "[!] Note: cyclictest requires root privileges for RT scheduling.\n" COLOR_RESET);
}
```

2. Build and execute the `cyclictest` command

```c
static void run_func(void)
{
    char cmd[256];

    printf("[*] Running cyclictest: priority=%d, interval=%dus, loops=%d...\n",
        priority, interval, loops);

    // -p: RT thread priority; -i: wake-up interval in microseconds; -l: number of measurements
    snprintf(cmd, sizeof(cmd), "cyclictest -p %d -i %d -l %d",
        priority, interval, loops);

    int ret = system(cmd);
    if (ret != 0) {
        fprintf(stderr, COLOR_RED "[×] cyclictest exited with error (code %d).\n" COLOR_RESET, ret);
        exit(-1);
    }

    printf(COLOR_GREEN "[√] CPU real-time test complete.\n" COLOR_RESET);
}
```

### 5.3 Program Test

**Prerequisites:** The board runs an RT-Linux kernel, `cyclictest` is installed (from the `rt-tests` package), and the test is executed as root.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-p` | `--priority <N>` | `99` | RT thread priority (1 to 99) |
| `-i` | `--interval <N>` | `1000` | Wake-up interval in microseconds |
| `-l` | `--loops <N>` | `1000` | Number of measurement loops |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# default parameters (priority 99, interval 1000 us, 1000 loops)
Target# ./cpu

# custom parameters
Target# ./cpu --priority 80 --interval 500 --loops 2000
```

**Expected Terminal Output (Default Parameters):**

```bash
Target# ./cpu
cpu version: 1.0.0                                              # print program version
[*] Initializing CPU real-time test...                          # initialization begins, checking cyclictest
[!] Note: cyclictest requires root privileges for RT scheduling. # note that root privileges are required
[*] Running cyclictest: priority=99, interval=1000us, loops=1000... # start the test
T: 0 (  xxx) P:99 I:1000 C:   1000 Min:      3 Act:    5 Avg:    5 Max:     12
[√] CPU real-time test complete.                                # test complete
```

**Note: `Min` / `Avg` / `Max` are the minimum, average, and maximum wake-up latencies in microseconds. Smaller values indicate better real-time performance.**

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Test completed normally |
| `-1` | Parameter error, `cyclictest` not found, or execution failure |

---

## 6. System Date and Time Test

### 6.1 Program Overview

The Linux system time is maintained by the kernel and can be modified with `settimeofday()`. The RTC (Real-Time Clock) is an independent hardware timer, synchronized with the system time through the `hwclock` utility.

`datetime` supports reading the current system time, setting the system time, and synchronizing the system time to the RTC hardware through `hwclock -w`. These operations can be used individually or in combination.

- Execution workflow: print the current system time → optionally set the time → optionally synchronize the RTC

### 6.2 Key Code Analysis

1. Read and print the current system time

```c
now      = time(NULL);
tm_local = localtime(&now);
strftime(buf, sizeof(buf), "%Y-%m-%d %H:%M:%S", tm_local);
printf("[*] Current system time: %s\n", buf);
```

2. Parse a string into a timestamp and set the system time

```c
// Parse "YYYY-MM-DD HH:MM:SS" into time_t
static time_t str_to_timestamp(const char *time_str)
{
    if (sscanf(time_str, "%d-%d-%d %d:%d:%d",
            &year, &month, &day, &hour, &minute, &second) != 6)
        return (time_t)(-1);
    // Fill in struct tm, then call mktime
    return mktime(&tm_s);
}

// Set the system time through settimeofday
static int set_system_time(time_t new_ts)
{
    struct timeval tv = { .tv_sec = new_ts, .tv_usec = 0 };
    return settimeofday(&tv, NULL);
}
```

3. Safely execute `hwclock -w` (using fork+execvp to avoid shell injection)

```c
static int safe_exec_cmd(const char *program, char *const args[])
{
    pid_t pid = fork();
    if (pid == 0) {
        execvp(program, args);
        _exit(127);
    } else if (pid > 0) {
        waitpid(pid, &status, 0);
        return WIFEXITED(status) ? WEXITSTATUS(status) : -1;
    }
    return -1;
}
```

### 6.3 Program Test

**Prerequisites:** Both setting the system time and synchronizing the RTC require root privileges.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-s` | `--set "YYYY-MM-DD HH:MM:SS"` | — | Set the system time to the specified value |
| — | `--hwclock` | — | Synchronize the system time to the RTC (runs `hwclock -w`) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# only read the current system time
Target# ./datetime

# set the system time
Target# ./datetime --set "2026-04-25 10:30:00"

# set the system time and synchronize it to the RTC
Target# ./datetime --set "2026-04-25 10:30:00" --hwclock
```

**Expected Terminal Output (the read-only case):**

```bash
Target# ./datetime
datetime version: 1.0.0                                                     # print program version
[*] Initializing datetime test...                                           # initialization
[!] Note: setting system time and syncing RTC require root privileges.      # note that root privileges are required
[*] Current system time: 2026-04-25 10:30:00                                # current system time
[√] Datetime read complete.                                                 # read complete
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Operation succeeded |
| `-1` | Parameter error, invalid time format, `settimeofday` failure, or `hwclock` failure |

---

## 7. Extended GPIO Test

### 7.1 Program Overview

The OK3588 development board provides additional GPIO pins (connector pins P10 to P27) through an I2C I/O expander. Linux integrates them into the GPIO sysfs framework (`/sys/class/gpio/`). Applications can configure the pin direction and read or write the level through the three nodes: export → direction → value.

`extgpio` first reads the base number of the extended IO chip from `/sys/kernel/debug/gpio`, then calculates the corresponding Linux GPIO number from the connector pin offset, and finally performs the output or input operation.

- Execution workflow: check the sysfs interface → read the GPIO base → calculate the Linux GPIO number → export → set the direction → output or read

### 7.2 Key Code Analysis

1. Read the base number of the extended IO chip from debugfs

```c
static int get_gpio_base(void)
{
    fp = fopen("/sys/kernel/debug/gpio", "r");
    while (fgets(line, sizeof(line), fp)) {
        // Look for a line containing "i2c" and extract the base from "GPIOs <base>"
        if (strstr(line, "i2c")) {
            char *p = strstr(line, "GPIOs");
            if (p && sscanf(p + 5, "%d", &base) == 1)
                return base;
        }
    }
}
```

2. Calculate the Linux GPIO number from the connector pin offset

```bash
// There is a fixed offset between the RK3588 extended IO pin numbers and the Linux GPIO numbers
if (pin_offset >= 10 && pin_offset <= 17)
    pin = base + pin_offset - 2;
else if (pin_offset >= 20 && pin_offset <= 27)
    pin = base + pin_offset - 4;
else
    pin = base + pin_offset;
```

3. Export the GPIO and set its direction

```c
static int export_gpio(int pin, const char *dir)
{
    // Write the pin number to export
    fd = open("/sys/class/gpio/export", O_WRONLY);
    snprintf(buf, sizeof(buf), "%d", pin);
    write(fd, buf, strlen(buf));
    usleep(100000);	// wait for sysfs to finish creating the nodes

    // Set the direction (in / out)
    snprintf(path, sizeof(path), "/sys/class/gpio/gpio%d/direction", pin);
    fd = open(path, O_WRONLY);
    write(fd, dir, strlen(dir));
}
```

### 7.3 Program Test

**Prerequisites:** The I2C I/O expander on the development board is operational, `/sys/kernel/debug/gpio` is readable (requires root), and `/sys/class/gpio/export` is writable (requires root).

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-n` | `--pin <N>` | `17` | Connector pin offset (P10 to P27) |
| `-d` | `--direction <DIR>` | `out` | Direction: `out` or `in` |
| `-s` | `--set <VALUE>` | `1` | Output value 0 or 1 (only valid with `--direction out`) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# set P17 high (default behavior)
Target# ./extgpio --pin 17 --direction out --set 1

# set P17 low
Target# ./extgpio --pin 17 --direction out --set 0

# read the input level of P17
Target# ./extgpio --pin 17 --direction in
```

**Expected Terminal Output (output mode):**

```bash
Target# ./extgpio --pin 17 --direction out --set 1
extgpio version: 1.0.0                                      # print program version
[*] Initializing GPIO test (sysfs)...                       # initialization begins, checking the sysfs interface
[*] Detected GPIO base: 496                                 # base number of the extended IO chip detected
[*] Linux GPIO number for P17: 511                          # Linux GPIO number calculated
[√] GPIO P17 (linux gpio511) set to HIGH.                   # pin set to a high level
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Operation succeeded |
| `-1` | Parameter error, sysfs not accessible, or GPIO operation failure |

---

## 8. File Read/Write Test

### 8.1 Program Overview

File read/write speed is an important indicator of storage media performance. `file` performs sequential writes and reads in the specified directory using `fwrite` + `fsync` (to ensure data reaches the storage medium) and `fread` (after clearing the page cache), calculates the throughput in MiB/s, and verifies data integrity byte by byte after reading.

- Execution workflow: change to the target directory → clear the page cache → write the test file (with fsync) → record the write speed → clear the page cache → read the test file → record the read speed → verify data → delete the test file

### 8.2 Key Code Analysis

1. Write and use `fsync` to ensure data reaches the storage medium

```bash
fp = fopen(TEST_FILENAME, "wb");
fwrite(data_in, 1, (size_t)data_size, fp);
fsync(fileno(fp));	// force kernel buffer data to be flushed to the storage medium
fclose(fp);
```

2. Clear the page cache (reduce interference from caching in the read speed measurement)

```c
static void drop_page_cache(void)
{
    FILE *f = fopen("/proc/sys/vm/drop_caches", "w");
    if (f) {
        fprintf(f, "1\n");	// 1 = drop pagecache only
        fclose(f);
    }
}
```

3. Calculate throughput

```bash
clock_gettime(CLOCK_MONOTONIC, &start);
// ... fwrite / fread ...
clock_gettime(CLOCK_MONOTONIC, &end);

elapsed_ms = (end.tv_sec - start.tv_sec) * 1000.0
    + (end.tv_nsec - start.tv_nsec) / 1000000.0;
printf("[*] Write: %.3f ms  (%.2f MiB/s)\n",
    elapsed_ms, (data_size / 1048576.0) / (elapsed_ms / 1000.0));
```

### 8.3 Program Test

**Prerequisites:** The target directory must be writable. Clearing the page cache requires root privileges. Without root privileges, the read speed is affected by caching and the program prints a note about this.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--dir <PATH>` | `.` (current directory) | Directory for the test file |
| `-s` | `--size <N>` | `1048576` (1 MiB) | Size of test data in bytes |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# test the current directory (1 MiB)
Target# ./file

# test the SD card write speed
Target# ./file --dir /mnt/sdcard

# test the /tmp directory with 4 MiB of data
Target# ./file --dir /tmp --size 4194304
```

Expected terminal output (using `./file` with default parameters as an example):

```bash
Target# ./file
file version: 1.0.0                                                                     # print program version
[*] Initializing file I/O test...                                                       # initialization, change to the target directory
[!] Note: drop_caches requires root. Without root the page cache is not cleared,        # without root the read speed may appear higher
    so read speed may appear faster than actual device speed.
[*] Writing 1048576 bytes to ./data.bin...                                              # start writing the 1 MiB test file
[*] Page cache dropped.                                                                 # page cache cleared (requires root)
[*] Write: 12.345 ms  (80.56 MiB/s)                                                    # write duration and speed
[*] Reading ./data.bin...                                                               # start reading
[*] Page cache dropped.                                                                 # page cache cleared
[*] Read:  8.123 ms  (122.40 MiB/s)                                                    # read duration and speed
[√] File I/O test passed. Data verified.                                                # data verification passed
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Read/write completed and data verification passed |
| `-1` | Parameter error, directory not accessible, file operation failure, or data verification failure |

---

## 9. I2C EEPROM Read/Write Test

### 9.1 Program Overview

I2C (Inter-Integrated Circuit) is a two-wire serial bus commonly used to connect low-speed peripherals such as sensors and EEPROMs. The OK3588 development board is equipped with an AT24Cxx series EEPROM (8 KiB), and Linux exposes raw I2C bus access through the `/dev/i2c-N` character device.

`i2c` writes the string `"Hello I2C"` to the EEPROM, then reads it back and verifies it, confirming that the I2C bus and EEPROM are functioning correctly. Write operations are performed page by page with 32-byte page alignment (as required by the AT24Cxx protocol), and read operations use the `I2C_RDWR` ioctl to complete address setting and data reading in a single transaction.

- Execution workflow: check the I2C device → write the EEPROM page by page → read the data back → verify by string comparison

### 9.2 Key Code Analysis

1. Page-by-page writes (AT24Cxx protocol: send the 2-byte address first, then the data)

```c
static int write_eeprom(uint16_t addr, const unsigned char *data, uint16_t data_len)
{
    while (written < data_len) {
        page_offset    = (addr + written) % PAGE_SIZE_LOGICAL;
        bytes_to_write = PAGE_SIZE_LOGICAL - page_offset;	// do not cross a page boundary

        buf[0] = (unsigned char)((addr + written) >> 8);	// high address byte
        buf[1] = (unsigned char)((addr + written) & 0xFF);	// low address byte
        memcpy(buf + 2, data + written, bytes_to_write);

        write(fd, buf, buf_size);
        written += bytes_to_write;
        usleep(5000);	// wait for the EEPROM internal write cycle (typically 5 ms)
    }
}
```

2. Read in a single transaction with `I2C_RDWR` (avoids the address reset caused by a STOP condition)

```c
static int read_eeprom(uint16_t addr, unsigned char *data, uint16_t data_len)
{
    // Message 0: write the address (2 bytes)
    msgs[0].flags = 0;
    msgs[0].buf   = addr_buf;	// high byte + low byte

    // Message 1: read the data
    msgs[1].flags = I2C_M_RD;
    msgs[1].buf   = data;

    msgset.nmsgs = 2;
    ioctl(fd, I2C_RDWR, &msgset);	// single transaction: write address + read data
}
```

### 9.3 Program Test

**Prerequisites:** The I2C bus `/dev/i2c-1` exists and the EEPROM device address `0x51` is correct (confirm with `i2cdetect -y 1`).

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-b` | `--bus <PATH>` | `/dev/i2c-1` | I2C bus device path |
| `-a` | `--addr <ADDR>` | `0x51` | EEPROM slave address in hexadecimal |
| `-o` | `--offset <N>` | `4096` | Starting byte address for reads and writes |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# use the default parameters
Target# ./i2c

# specify the bus and address
Target# ./i2c --bus /dev/i2c-1 --addr 0x59

# read and write starting from offset 0
Target# ./i2c --offset 0
```

**Expected Terminal Output:**

```bash
Target# ./i2c --bus /dev/i2c-1 --addr 0x59
i2c version: 1.0.0                                               # print program version
[*] Initializing I2C EEPROM test...                              # initialization begins, checking the I2C device
[*] Writing 'Hello I2C' to EEPROM at offset 4096 (bus=/dev/i2c-1, addr=0x59)... # start writing
[*] Reading back from EEPROM at offset 4096...                   # read the data back
[*] Read back: 'Hello I2C'                                       # display the data read back
[√] I2C EEPROM read/write test passed.                           # verification passed
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Read/write verification passed |
| `-1` | Parameter error, I2C device not present, or read/write failure |

---

## 10. Anonymous Memory Test

### 10.1 Program Overview

The `mmap` system call maps a file or anonymous (file-independent) memory region into the process address space. Anonymous mapping (`MAP_ANONYMOUS`) is one of the underlying implementations of `malloc` and is suitable for large memory allocations. The allocated memory is page-aligned and its physical pages are managed directly by the kernel.

`mem_anonymous` allocates a specified amount of memory through `mmap(MAP_ANONYMOUS)`, writes a test string and reads it back for comparison, and finally releases it with `munmap`. This verifies the sequence of anonymous memory allocation, read/write, and release.

- Execution workflow: print the page size → allocate memory with mmap → write → read back and verify → release with munmap

### 10.2 Key Code Analysis

1. Page-aligned anonymous memory allocation

```c
static void *alloc_anonymous_memory(size_t size)
{
    size_t page_size    = (size_t)getpagesize();
    size_t aligned_size = (size + page_size - 1) & ~(page_size - 1);	// round up to a page boundary

    void *addr = mmap(NULL, aligned_size,
        PROT_READ | PROT_WRITE,
        MAP_PRIVATE | MAP_ANONYMOUS,
        -1, 0);	// fd=-1 indicates an anonymous mapping

    return (addr == MAP_FAILED) ? NULL : addr;
}
```

2. Write, verify, and release

```c
strncpy((char *)mem, msg, (size_t)alloc_size - 1);

if (strcmp((char *)mem, msg) == 0)
    printf(COLOR_GREEN "[√] Read back matches. Anonymous memory test passed.\n" COLOR_RESET);

free_anonymous_memory(mem, (size_t)alloc_size);	// call munmap
```

### 10.3 Program Test

**Prerequisites:** None. Root privileges are not required.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-s` | `--size <N>` | `1024` | Allocation size in bytes |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# allocate 1024 bytes by default
Target# ./mem_anonymous

# allocate 64 KiB
Target# ./mem_anonymous --size 65536
```

**Expected Terminal Output:**

```bash
Target# ./mem_anonymous
mem_anonymous version: 1.0.0                                            # print program version
[*] Initializing anonymous memory test...                               # initialization
[*] System page size: 4096 bytes.                                       # display the system page size
[*] Allocating 1024 bytes via mmap (MAP_ANONYMOUS)...                   # start the mmap allocation
[*] Allocated at address: 0x7f8a3c000000                                # display the mapping address
[*] Written: 'Hello, mmap!'                                             # test string written
[√] Read back matches. Anonymous memory test passed.                    # verification passed
[*] Memory released.                                                    # munmap complete
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Allocation, read/write, and release all succeeded |
| `-1` | Parameter error or mmap allocation failure |

---

## 11. Physical Memory Mapping Test

### 11.1 Program Overview

`/dev/mem` is a character device provided by Linux that allows user space to directly access physical memory addresses through `mmap`. It is commonly used for FPGA register mapping and accessing DTS-reserved memory regions. Because of the `CONFIG_STRICT_DEVMEM` kernel configuration, System RAM address ranges usually cannot be mapped; a DTS `no-map` reserved region must be used instead.

`mem_physical` maps a specified physical address into the process virtual address space and can optionally print the memory contents as a hexadecimal dump to verify physical memory access.

- Execution workflow: print a safety warning → open `/dev/mem` → map with mmap → optionally read and print → release with munmap

### 11.2 Key Code Analysis

1. Map a physical address through `/dev/mem`

```c
fd = open("/dev/mem", O_RDWR | O_SYNC);

map_base = (char *)mmap(NULL, (size_t)map_size,
    PROT_READ | PROT_WRITE, MAP_SHARED,
    fd, (off_t)phys_addr);	// offset = target physical address

if (map_base == MAP_FAILED) {
    if (errno == EPERM)
        // CONFIG_STRICT_DEVMEM restriction: System RAM cannot be mapped; use a no-map region
        fprintf(stderr, "  Hint: use a DTS 'no-map' reserved region instead.\n");
    exit(-1);
}
```

2. Dump the memory contents in hexadecimal

```c
if (do_read) {
    printf("[*] Memory content (hex bytes):\n    ");
    for (i = 0; i < map_size; i++) {
        printf("%02X ", (unsigned char)map_base[i]);
        if ((i + 1) % 16 == 0)
            printf("\n    ");
    }
}
```

### 11.3 Program Test

**Prerequisites:** Root privileges are required. The default physical address `0x47D00000` is a DTS `no-map` reserved region on the RK3588. On other platforms, find a suitable reserved address through `/proc/iomem` first.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-p` | `--phys <ADDR>` | `0x47D00000` | Target physical address in hexadecimal |
| `-s` | `--size <N>` | `32` | Mapping size in bytes |
| — | `--read` | — | Read and print the mapped memory contents |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# only map the address without reading (verify that the mapping succeeds)
Target# ./mem_physical

# map and print the first 64 bytes (OK3588 default address)
Target# ./mem_physical --phys 0x47D00000 --size 64 --read
```

Expected terminal output (`--read` mode):

```bash
Target# ./mem_physical --phys 0x0010f000 --size 64 --read
mem_physical version: 1.0.0                                              # print program version
[*] Initializing physical memory mapping test...                         # initialization
[!] Warning: writing to arbitrary physical addresses can crash the system. # safety warning
    Ensure the target address is reserved/free before enabling writes.
    Requires root privileges.
[*] Mapped physical address 0x47D00000, size=64 bytes, virt=0x7f9abc0000 # mapping information
[*] Memory content (hex bytes):
    00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 00
    ...
[√] Physical memory read complete.                                       # read complete
[*] Mapping released.                                                    # munmap complete
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Mapping succeeded (with `--read`, reading also succeeded) |
| `-1` | Parameter error, `/dev/mem` open failure, or mmap failure |

---

## 12. TCP Echo Test

### 12.1 Program Overview

TCP (Transmission Control Protocol) is a connection-oriented reliable transport protocol widely used in embedded network communication scenarios. `socket_tcp` contains two programs: the server (`tcp_server`) and the client (`tcp_client`). They verify network transmission and reception through a TCP echo test.

`tcp_server` listens on the specified port, accepts one client connection, echoes back the received message unchanged, and then exits. `tcp_client` connects to the server, sends the specified message, reads the echo, and compares it with the original message.

- tcp_server flow: create socket → bind → listen → accept connection → receive → echo → close
- tcp_client flow: create socket → connect to server → send → receive echo → verify → close

### 12.2 Key Code Analysis

1. Server: bind and listen, then echo after accepting one connection

```bash
// Set SO_REUSEADDR to avoid the port being occupied during TIME_WAIT
setsockopt(server_fd, SOL_SOCKET, SO_REUSEADDR, &opt, sizeof(opt));

bind(server_fd, (struct sockaddr *)&address, sizeof(address));
listen(server_fd, 3);

client_fd = accept(server_fd, (struct sockaddr *)&address, &addrlen);
n = read(client_fd, buffer, sizeof(buffer) - 1);
write(client_fd, buffer, (size_t)n);	// echo back
```

2. Client: connect, send, receive, and verify

```c
connect(sock, (struct sockaddr *)&serv_addr, sizeof(serv_addr));
send(sock, message, strlen(message), 0);

n = read(sock, buffer, sizeof(buffer) - 1);
buffer[n] = '\0';

if (strcmp(buffer, message) == 0)
    printf(COLOR_GREEN "[√] TCP echo test passed.\n" COLOR_RESET);
```

### 12.3 Program Test

**Prerequisites:** Networking works on the development board, and the server and client can reach each other (on the same board or on different boards).

**tcp_server** supported command-line options:

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-p` | `--port <N>` | `8850` | Listening port |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**tcp_client** supported command-line options:

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-s` | `--server <IP>` | `127.0.0.1` | Server IP address |
| `-p` | `--port <N>` | `8850` | Server port |
| `-m` | `--message <MSG>` | `Hello from TCP client!` | Message to send |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Test Commands (local loopback on the same board):**

```bash
# terminal 1: start the server
Target# ./tcp_server &

# terminal 2: start the client
Target# ./tcp_client
```

**Test Commands (cross-board test):**

```bash
# server board
Target# ./tcp_server --port 9000

# client board
Target# ./tcp_client --server 192.168.1.100 --port 9000
```

**Expected Terminal Output (same board, server side):**

```bash
Target# ./tcp_server
tcp_server version: 1.0.0                                   # print program version
[*] Initializing TCP echo server...                         # initialization
[*] Listening on port 8850 (waiting for one client)...      # start listening
[*] Client connected: 127.0.0.1:xxxxx                       # client connected successfully
[*] Received: Hello from TCP client!                        # client message received
[*] Echoed back: Hello from TCP client!                     # message echoed back
[√] TCP echo server test passed.                            # server test passed
[*] Server closed.                                          # server closed
```

**Expected Terminal Output (client side):**

```bash
Target# ./tcp_client
tcp_client version: 1.0.0                                   # print program version
[*] Initializing TCP echo client...                         # initialization
[*] Target: 127.0.0.1:8850                                  # target address
[*] Connected to 127.0.0.1:8850                             # connection established
[*] Sent: Hello from TCP client!                            # message sent
[*] Echo: Hello from TCP client!                            # echo received
[√] TCP echo test passed.                                   # verification passed
[*] Connection closed.                                      # connection closed
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Transmission and reception verification passed |
| `-1` | Parameter error, connection failure, or read/write failure |

---

## 13. UDP Echo Test

### 13.1 Program Overview

UDP (User Datagram Protocol) is a connectionless lightweight transport protocol suitable for latency-sensitive scenarios or scenarios where a small amount of packet loss is acceptable. `socket_udp` contains two programs: the server (`udp_server`) and the client (`udp_client`). They verify network transmission and reception through a UDP datagram echo test.

`udp_server` listens on the specified port, receives one datagram, sends it back unchanged to the sender, and then exits. `udp_client` sends the specified message to the server, receives the echo, and compares it.

- udp_server flow: create socket → bind → receive datagram → send back → close
- udp_client flow: create socket → send datagram → receive echo → verify → close

### 13.2 Key Code Analysis

1. Server: receive and send back

```bash
// Use recvfrom to obtain the client address at the same time
n = recvfrom(sockfd, buffer, sizeof(buffer) - 1, 0,
    (struct sockaddr *)&client_addr, &client_len);

// Use sendto to send the datagram back to the original sender
sendto(sockfd, buffer, (size_t)n, 0,
    (const struct sockaddr *)&client_addr, client_len);
```

2. Client: send and receive echo

```c
sendto(sockfd, message, strlen(message), 0,
    (const struct sockaddr *)&server_addr, sizeof(server_addr));

n = recvfrom(sockfd, buffer, sizeof(buffer) - 1, 0,
    (struct sockaddr *)&server_addr, &server_len);

if (strcmp(buffer, message) == 0)
    printf(COLOR_GREEN "[√] UDP echo test passed.\n" COLOR_RESET);
```

### 13.3 Program Test

**Prerequisites:** Networking works on the development board, and the server and client can reach each other.

**udp_server** supported command-line options:

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-p` | `--port <N>` | `8851` | Listening port |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**udp_client** supported command-line options:

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-s` | `--server <IP>` | `127.0.0.1` | Server IP address |
| `-p` | `--port <N>` | `8851` | Server port |
| `-m` | `--message <MSG>` | `Hello from UDP client!` | Message to send |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# terminal 1: start the server
Target# ./udp_server &

# terminal 2: start the client
Target# ./udp_client
```

**Expected Terminal Output (client side):**

```bash
Target# ./udp_client
udp_client version: 1.0.0                                   # print program version
[*] Initializing UDP echo client...                         # initialization
[*] Target: 127.0.0.1:8851                                  # target address
[*] Sent: Hello from UDP client!                            # datagram sent
[*] Echo: Hello from UDP client!                            # echo received
[√] UDP echo test passed.                                   # verification passed
[*] Done.                                                   # complete
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Transmission and reception verification passed |
| `-1` | Parameter error, socket operation failure, or read/write timeout |

---

## 14. Audio Recording and Playback Test

### 14.1 Program Overview

The OK3588 development board is equipped with a NAU8822 audio codec (sound card 1), which provides recording and playback interfaces through the ALSA (Advanced Linux Sound Architecture) framework. The `sound` directory contains two independent programs: `record` (recording) and `play` (playback).

`record` captures PCM data from the microphone through the ALSA PCM interface, saves it as a raw PCM file, and configures the ADC gain and microphone input routing through snd_mixer. `play` reads a PCM file and plays it through ALSA while configuring the headphone volume and output routing. Both programs handle the DAPM initialization timing of the Rockchip BSP (a 1-second delay after `snd_pcm_prepare` before setting the mixer).

- record flow: open the PCM device → configure sample rate / channels / format → prepare → set the mixer → read PCM data in a loop → save the file
- play flow: open the PCM file → open the PCM device → configure parameters → prepare → set the mixer → write PCM data in a loop → drain the buffer

### 14.2 Key Code Analysis

1. record: ALSA PCM parameter configuration

```bash
snd_pcm_open(&pcm_handle, device, SND_PCM_STREAM_CAPTURE, 0);

snd_pcm_hw_params_set_access(pcm_handle, params, SND_PCM_ACCESS_RW_INTERLEAVED);
snd_pcm_hw_params_set_format(pcm_handle, params, SND_PCM_FORMAT_S16_LE);
snd_pcm_hw_params_set_channels(pcm_handle, params, (unsigned int)channels);
snd_pcm_hw_params_set_rate_near(pcm_handle, params, &rate, NULL);
```

2. record: DAPM timing handling and mixer configuration

```bash
snd_pcm_prepare(pcm_handle);
// wait for Rockchip DAPM initialization to complete (prevents the mixer from being reset)
sleep(1);
set_capture_mixer(volume);	// set the ADC gain and microphone routing
```

3. play: write PCM data in a loop (handling underruns)

```bash
while (!feof(fp)) {
    bytes_read = fread(buf, 1, sizeof(buf), fp);
    frames = bytes_read / (channels * sample_size);

    while (frames > 0) {
        err = snd_pcm_writei(handle, buf, frames);
        if (err == -EPIPE)
            snd_pcm_prepare(handle);	// recover from overrun/underrun
        else
            frames -= (snd_pcm_uframes_t)err;
    }
}
snd_pcm_drain(handle);	// drain the buffer to ensure the last frame is played
```

### 14.3 Program Test

**Prerequisites:** For recording, insert a headset with a microphone (MIC terminal). For playback, insert headphones (HP terminal).

**record** supported command-line options:

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <DEV>` | `hw:1,0` | ALSA PCM device |
| `-r` | `--rate <N>` | `16000` | Sample rate in Hz |
| `-c` | `--channels <N>` | `2` | Number of channels |
| `-t` | `--time <N>` | `3` | Recording duration in seconds |
| `-o` | `--output <FILE>` | `record.pcm` | Output PCM file |
| `-V` | `--volume <N>` | `255` | ADC capture volume (0 to 255) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**play** supported command-line options:

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <DEV>` | `hw:1,0` | ALSA PCM device |
| `-r` | `--rate <N>` | `16000` | Sample rate in Hz |
| `-c` | `--channels <N>` | `2` | Number of channels |
| `-i` | `--input <FILE>` | `record.pcm` | Input PCM file |
| `-V` | `--volume <N>` | `50` | Headphone volume (0 to 63) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# record for 3 seconds (insert a headset with a MIC)
Target# ./record

# play back the recorded file (insert headphones)
Target# ./play

# record for 5 seconds and save to my.pcm
Target# ./record --time 5 --output my.pcm

# play back at a lower volume
Target# ./play --input my.pcm --volume 40
```

**Expected Terminal Output (record, default parameters):**

```bash
Target# ./record
record version: 1.0.0                                                             # print program version
[*] Initializing audio recording...                                               # initialization
[!] Note: insert a headset with microphone before recording.                      # note to insert a headset with a MIC
    Play back with: aplay -D hw:1,0 -f S16_LE -r 16000 -c 2 record.pcm           # playback command hint
[*] Recording 3 seconds to record.pcm (rate=16000, ch=2)...                       # start recording
[√] Recording complete. Saved to record.pcm.                                      # recording complete
[*] Playback: aplay -D hw:1,0 -f S16_LE -r 16000 -c 2 record.pcm                 # playback command hint again
```

**Expected Terminal Output (play, default parameters):**

```bash
Target# ./play
play version: 1.0.0                                                     # print program version
[*] Initializing audio playback...                                      # initialization
[!] Note: insert headphones. Volume range: 0-63 (50 is ear-safe).       # headphone volume range note
[*] Playing record.pcm (rate=16000, ch=2)...                            # start playback
[√] Playback complete.                                                  # playback complete
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Operation completed normally |
| `-1` | Parameter error, device open failure, or file operation failure |

---

## 15. SQLite Database Read/Write Test

### 15.1 Program Overview

SQLite is a lightweight relational database widely used in embedded systems. It requires no separate server process and stores data in a single file. `sqlite` performs the three basic operations of table creation, insertion, and querying through the SQLite3 C API to verify that the SQLite library works properly on the board.

- Execution workflow: delete the old database → open the database → create the table → insert two records → query and print → close the database

### 15.2 Key Code Analysis

1. Open the database and create the table

```bash
sqlite3_open(db_file, &db);

const char *sql_create =
    "CREATE TABLE IF NOT EXISTS users ("
    "id   INTEGER PRIMARY KEY AUTOINCREMENT,"
    "name TEXT    NOT NULL,"
    "age  INTEGER);";

sqlite3_exec(db, sql_create, NULL, NULL, &err_msg);
```

2. Insert data

```bash
const char *sql_insert =
    "INSERT INTO users (name, age) VALUES ('Alice', 30), ('Bob', 25);";

sqlite3_exec(db, sql_insert, NULL, NULL, &err_msg);
```

3. Query result callback

```c
// The on_row callback is triggered for each row read
static int on_row(void *data, int col_count, char **col_values, char **col_names)
{
    for (i = 0; i < col_count; i++)
        printf("    %s = %s\n", col_names[i], col_values[i]);
    return 0;
}

sqlite3_exec(db, "SELECT id, name, age FROM users;", on_row, NULL, &err_msg);
```

### 15.3 Program Test

**Prerequisites:** The SQLite3 library is installed on the board (`libsqlite3.so`) and the target path is writable.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-f` | `--file <PATH>` | `test.db` | SQLite database file path |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# use the default database file
Target# ./sqlite

# use a custom path
Target# ./sqlite --file /tmp/my.db
```

**Expected Terminal Output:**

```bash
Target# ./sqlite
sqlite version: 1.0.0              # print program version
[*] Initializing SQLite test...    # initialization, delete the old database
[*] Database opened: test.db       # database opened
[*] Table created.                 # table created successfully
[*] Data inserted.                 # two records inserted
[*] Query results:                 # query results
    id = 1
    name = Alice
    age = 30

    id = 2
    name = Bob
    age = 25

[√] SQLite read/write test passed. # test passed
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Table creation, insertion, and querying all succeeded |
| `-1` | Parameter error, database open failure, or SQL execution failure |

---

## 16. Serial Port Communication Test

### 16.1 Program Overview

UART (Universal Asynchronous Receiver-Transmitter) is one of the most commonly used debugging and communication interfaces in embedded systems. `uart` provides two working modes: server (receive and echo) and client (send and verify the echo). It supports testing two development boards connected by a serial cable, or a single board with TX and RX shorted for self-transmission and self-reception.

- Server flow: open the serial port → block on read indefinitely → echo unchanged → loop (stop with Ctrl+C)
- Client flow: open the serial port → send a message → wait for the echo (with timeout) → verify the data

### 16.2 Key Code Analysis

1. Configure the serial port (8N1, raw mode)

```c
static int open_serial(const char *portname, speed_t speed, int vtime_ds)
{
    cfsetospeed(&tty, speed);
    cfsetispeed(&tty, speed);

    // 8N1: 8 data bits, no parity, 1 stop bit
    tty.c_cflag = (tty.c_cflag & ~CSIZE) | CS8;
    tty.c_cflag &= ~(PARENB | PARODD | CSTOPB | CRTSCTS);

    // raw input and output, disable software flow control
    tty.c_iflag &= ~(IXON | IXOFF | IXANY | IGNBRK);
    tty.c_oflag = 0;
    tty.c_lflag = 0;

    // server mode VMIN=1 (block indefinitely); client mode VMIN=0 + VTIME (pure timeout)
    tty.c_cc[VMIN]  = (vtime_ds == 0) ? 1 : 0;
    tty.c_cc[VTIME] = (cc_t)vtime_ds;	// unit: 0.1 s
}
```

2. Server: read and echo indefinitely

```bash
while (1) {
    n = read(fd, buf, BUF_SIZE - 1);
    if (n <= 0) continue;
    write(fd, buf, (size_t)n);	// echo unchanged
}
```

3. Client: send and read in a loop until the echo is complete

```bash
write(fd, message, msglen);

// read in a loop until the complete message is received or a timeout occurs
while (total < msglen) {
    n = read(fd, buf + total, msglen - total);
    if (n <= 0) break;	// n=0 on timeout
    total += (size_t)n;
}
```

### 16.3 Program Test

**Prerequisites:** The serial device `/dev/ttyS5` exists. During the test, connect the sender's TX to the receiver's RX (two boards: connect the two development boards with a serial cable; single board: short TX and RX together).

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <DEV>` | `/dev/ttyS5` | Serial device path |
| `-b` | `--baud <N>` | `115200` | Baud rate |
| `-L` | `--listen` | — | Server mode (continuous echo) |
| `-m` | `--message <MSG>` | `Hello Serial!` | Message sent by the client |
| `-t` | `--timeout <N>` | `5` | Timeout in seconds for the client to wait for the echo |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

**Test Commands (two-board test):**

```bash
# development board A (server, using ttyS7)
Target# ./uart -L --device /dev/ttyS7

# development board B (client, using ttyS5)
Target# ./uart --device /dev/ttyS5
```

**Expected Terminal Output (client side):**

```bash
Target# ./uart --device /dev/ttyS5
uart version: 1.0.0                                             # print program version
[*] Initializing UART client...                                 # initialization
[!] Note: run server first on peer board:                       # note to start the server first
    ./uart -L --device /dev/ttyS5
[*] Opened /dev/ttyS5 at 115200 baud.                           # serial port opened
[*] Sent 13 bytes via /dev/ttyS5: Hello Serial!                 # message sent
[*] Recv 13 bytes via /dev/ttyS5: Hello Serial!                 # echo received
[√] UART client test passed.                                    # verification passed
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Transmission and reception verification passed |
| `-1` | Parameter error, serial port open failure, send failure, or timeout with no data |

---

## 17. Watchdog Test

### 17.1 Program Overview

A Watchdog Timer is a hardware safety mechanism. If system software fails to feed the watchdog (keepalive) within the specified time, the timer overflows and automatically triggers a system reset, preventing a system deadlock. Linux exposes the watchdog interface through the `/dev/watchdog` character device, and user space uses ioctl calls to set the timeout, start and stop the timer, and send keepalive signals.

`watchdog` opens the watchdog device, sets the timeout, enables the timer, feeds the watchdog a specified number of times, then disables the timer and closes the device, verifying the basic watchdog functionality.

- Execution workflow: open the device → set the timeout → enable → feed in a loop → disable → close

### 17.2 Key Code Analysis

1. Open the device, set the timeout, and enable

```bash
fd = open(device, O_WRONLY);

ioctl(fd, WDIOC_SETTIMEOUT, &timeout_sec);	// set the timeout in seconds

opt = WDIOS_ENABLECARD;
ioctl(fd, WDIOC_SETOPTIONS, &opt);	// enable: hand feeding control over to user space
```

2. Feed the watchdog in a loop

```c
for (i = 1; i <= feed_count; i++) {
    sleep((unsigned int)interval_sec);
    ioctl(fd, WDIOC_KEEPALIVE, &dummy);	// feed the watchdog: reset the counter
    printf("[*] Feed %d/%d: watchdog keepalive sent\n", i, feed_count);
}
```

3. Disable and close

```c
opt = WDIOS_DISABLECARD;
ioctl(fd, WDIOC_SETOPTIONS, &opt);	// disable: hand feeding control back to the kernel
close(fd);
```

### 17.3 Program Test

**Prerequisites:** The watchdog device `/dev/watchdog` exists and the test runs as root.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <PATH>` | `/dev/watchdog` | Watchdog device path |
| `-t` | `--timeout <N>` | `5` | Timeout in seconds |
| `-i` | `--interval <N>` | `2` | Feeding interval in seconds |
| `-c` | `--count <N>` | `3` | Number of feeds |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# default parameters (timeout 5 s, feed every 2 s, 3 feeds)
Target# ./watchdog

# custom parameters
Target# ./watchdog --device /dev/watchdog0 --timeout 10 --interval 3 --count 5
```

**Expected Terminal Output:**

```bash
Target# ./watchdog
watchdog version: 1.0.0                                         # print program version
[*] Initializing watchdog test...                               # initialization
[*] Device: /dev/watchdog | Timeout: 5 s | Interval: 2 s | Count: 3  # display the configuration
[*] Watchdog device opened: /dev/watchdog                       # device opened
[*] Watchdog timeout set to 5 s                                 # timeout set
[*] Watchdog enabled (userspace feeding mode)                   # watchdog enabled
[*] Feed 1/3: watchdog keepalive sent                           # first feed
[*] Feed 2/3: watchdog keepalive sent                           # second feed
[*] Feed 3/3: watchdog keepalive sent                           # third feed
[*] Watchdog disabled                                           # watchdog disabled
[√] Watchdog test passed. 3 feeds completed.                    # test passed
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Feeding completed and the watchdog was disabled normally |
| `-1` | Parameter error, device open failure, or ioctl operation failure |

---

## 18. Wi-Fi Connection Test

### 18.1 Program Overview

Wi-Fi connections on embedded Linux typically use `wpa_supplicant` for authentication, with `udhcpc` responsible for dynamically obtaining an IP address. `wifi` combines these two steps into an end-to-end test: it automatically generates the `wpa_supplicant` configuration file, starts `wpa_supplicant` in the background, polls the log until association succeeds, then runs `udhcpc` to obtain an IP address, and finally verifies that the interface has been assigned a valid IP address. After the test, temporary logs and processes are cleaned up automatically and the original `wpa_supplicant.conf` is restored.

- Execution workflow: validate parameters → generate wpa_supplicant.conf → stop existing processes → start wpa_supplicant in the background → poll and wait for association → run udhcpc → poll and wait for the IP → print interface information → clean up

### 18.2 Key Code Analysis

1. Generate the wpa_supplicant configuration file

```c
static int write_wpa_conf(void)
{
    // Back up the existing configuration so it can be restored after the test
    rename(WPA_CONF, WPA_CONF_BAK);

    fprintf(fp,
        "network={\n"
        "    ssid=\"%s\"\n"
        "    psk=\"%s\"\n"
        "    key_mgmt=WPA-PSK\n"
        "}\n",
        ssid, password);
}
```

2. Start wpa_supplicant in the background and poll the log

```bash
snprintf(cmd, sizeof(cmd),
    "wpa_supplicant -i %s -c %s > %s 2>&1 &",
    iface, WPA_CONF, log_file);
system(cmd);

// Poll the log, waiting for the CTRL-EVENT-CONNECTED event
for (i = 1; i <= timeout_sec; i++) {
    sleep(1);
    snprintf(cmd, sizeof(cmd),
        "grep -q 'CTRL-EVENT-CONNECTED' %s 2>/dev/null", log_file);
    if (system(cmd) == 0) {
        connected = 1;
        break;
    }
}
```

3. Verify that the interface has obtained a valid IP address

```c
static int check_ip_assigned(void)
{
    snprintf(cmd, sizeof(cmd), "ifconfig %s 2>/dev/null", iface);
    fp = popen(cmd, "r");
    while (fgets(line, sizeof(line), fp)) {
        if (strstr(line, "Mask:255.255"))
            return 1;	// valid IP (the first two bytes of the mask are 255.255)
    }
    return 0;
}
```

### 18.3 Program Test

**Prerequisites:** A Wi-Fi network is within range and its SSID and password are known. The wireless interface is recognized by the kernel. The test runs as root.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-s` | `--ssid <SSID>` | — | SSID of the target WiFi network |
| `-p` | `--password <PSK>` | — | Password of the target WiFi network |
| `-i` | `--interface <IFACE>` | `wlan0` | Wireless interface name |
| `-t` | `--timeout <N>` | `20` | Maximum seconds to wait for association and IP assignment |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# connect to the specified WiFi network (replace the placeholders with your own credentials)
Target# ./wifi --ssid "<SSID>" --password "<PASSWORD>"

# specify the interface and timeout
Target# ./wifi --ssid "<SSID>" --password "<PASSWORD>" --interface wlan0 --timeout 30
```

**Expected Terminal Output (with placeholder credentials):**

```bash
Target# ./wifi --ssid "<SSID>" --password "<PASSWORD>"
wifi version: 1.0.0                                       # print program version
[*] Initializing WiFi test...                             # initialization
[*] SSID: <SSID> | Interface: wlan0 | Timeout: 20 s       # display the configuration
[*] Backup created: /etc/wpa_supplicant.conf.bak          # original configuration backed up
[*] wpa_supplicant.conf generated.                        # configuration file generated
[*] Starting wpa_supplicant...                            # start wpa_supplicant in the background
[*] Waiting for association...                            # poll for the CTRL-EVENT-CONNECTED event
[*] Associated with <SSID>.                               # association succeeded
[*] Running udhcpc to obtain an IP address...             # obtain an IP address dynamically
[*] Interface wlan0: IP=<assigned IP> Mask=<assigned mask> # valid IP assigned
[*] Cleaning up and restoring original configuration...   # cleanup and restoration
[√] WiFi connection test passed.                          # test passed
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | WiFi association succeeded and a valid IP address was obtained |
| `-1` | Parameter error, wpa_supplicant startup failure, association timeout, or no IP obtained |

---

## 19. Periodic Timer Test (`timerfd`)

### 19.1 Program Overview

`timerfd` is a file-descriptor-based timer interface provided by Linux. After creation with `timerfd_create`, it can be read like a normal file to block and wait for timer events, and can also be combined with `select` / `epoll` for multiplexing. Compared with `SIGALRM`, `timerfd` does not use signals and is better suited to multithreaded scenarios.

`timerfd` creates a periodic timer that fires at the specified millisecond interval. It exits after accumulating the specified number of firing events, verifying that the timer works properly.

- Execution workflow: create timerfd → set the period → read in a loop to wait for events → exit when the target count is reached

### 19.2 Key Code Analysis

1. Create and set a periodic timer

```bash
tfd = timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC);

// The valid range for tv_nsec is [0, 999999999]; values above 999 ms must be carried into tv_sec
timer_spec.it_value.tv_sec     = interval_ms / 1000;
timer_spec.it_value.tv_nsec    = (long)(interval_ms % 1000) * 1000000L;
timer_spec.it_interval.tv_sec  = interval_ms / 1000;
timer_spec.it_interval.tv_nsec = (long)(interval_ms % 1000) * 1000000L;

timerfd_settime(tfd, 0, &timer_spec, NULL);
```

2. Read timer events in a loop

```bash
while (total < target_count) {
    n = read(tfd, &expirations, sizeof(expirations));
    // expirations is the number of firings accumulated since the last read (>=1)
    total += (int)expirations;
    printf("[*] Timer fired: total=%d (this read=%llu)\n",
        total, (unsigned long long)expirations);
}
```

### 19.3 Program Test

**Prerequisites:** None. Root privileges are not required.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-i` | `--interval <N>` | `100` | Timer interval in milliseconds |
| `-c` | `--count <N>` | `10` | Number of firings to wait for |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# default (fire every 100 ms, wait for 10 events in total)
Target# ./timerfd

# fire every 500 ms and wait for 5 events
Target# ./timerfd --interval 500 --count 5
```

**Expected Terminal Output (default parameters):**

```bash
Target# ./timerfd
timerfd version: 1.0.0                              # print program version
[*] Initializing timerfd test...                    # initialization
[*] Interval: 100 ms | Count: 10                    # display the configuration
[*] Timer started. Waiting for 10 events...         # timer started
[*] Timer fired: total=1 (this read=1)              # first firing
[*] Timer fired: total=2 (this read=1)              # second firing
[*] Timer fired: total=3 (this read=1)
[*] Timer fired: total=4 (this read=1)
[*] Timer fired: total=5 (this read=1)
[*] Timer fired: total=6 (this read=1)
[*] Timer fired: total=7 (this read=1)
[*] Timer fired: total=8 (this read=1)
[*] Timer fired: total=9 (this read=1)
[*] Timer fired: total=10 (this read=1)             # tenth firing
[√] timerfd test passed. 10 events received.        # test passed
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | The specified number of timer events was received |
| `-1` | Parameter error, timerfd creation failure, or read failure |

---

## 20. RTC Hardware Clock Test

### 20.1 Program Overview

The RTC (Real-Time Clock) is a low-power timing chip on the board that runs independently of the main CPU and keeps time after power loss by means of a coin-cell battery. Linux exposes the RTC interface through the `/dev/rtcN` character device, and applications can read the time with the `RTC_RD_TIME` ioctl and set the time with the `RTC_SET_TIME` ioctl.

`rtc` reads and prints the current RTC time, can optionally write the system time to the RTC, and validates the read time fields through range checks to detect an uninitialized RTC.

- Execution workflow: check the device → read the RTC time → validate → optionally write the system time to the RTC

### 20.2 Key Code Analysis

1. Read the RTC time and validate it

```c
ioctl(fd, RTC_RD_TIME, &rtc_tm);

// Validate field ranges (a date earlier than 1970 is treated as uninitialized)
static int is_rtc_time_valid(const struct rtc_time *t)
{
    if (t->tm_sec < 0 || t->tm_sec > 59) return 0;
    if (t->tm_year < 70)                  return 0;	// earlier than 1970
    return 1;
}
```

2. Write the system time to the RTC

```bash
time_t t        = time(NULL);
struct tm *tm_local = localtime(&t);

// struct tm fields are assigned directly to struct rtc_time (identical field layout)
set_rtc.tm_sec  = tm_local->tm_sec;
set_rtc.tm_year = tm_local->tm_year;
// ...

ioctl(fd, RTC_SET_TIME, &set_rtc);	// write to the RTC (requires root)
```

### 20.3 Program Test

**Prerequisites:** The RTC device `/dev/rtc0` exists. Writing requires root privileges.

**Command-Line Options:**

| Short Option | Long Option | Default Value | Description |
| :---: | --- | --- | --- |
| `-d` | `--device <PATH>` | `/dev/rtc0` | RTC device path |
| — | `--set` | — | Synchronize the system time to the RTC |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# read the RTC time
Target# ./rtc

# synchronize the system time to the RTC (set the system time with datetime first)
Target# ./rtc --set

# use another RTC device
Target# ./rtc --device /dev/rtc1
```

**Expected Terminal Output (read mode):**

```bash
Target# ./rtc
rtc version: 1.0.1                                              # print program version
[*] Initializing RTC test...                                    # initialization, check the device
[!] Note: writing RTC requires root privileges.                 # note that writing requires root
[*] RTC time: 2026-04-25 10:30:05                               # current RTC time
[√] RTC read complete.                                          # read complete
```

**Expected Terminal Output (synchronizing the system time to the RTC):**

```bash
Target# ./rtc --set
rtc version: 1.0.1                                              # print program version
[*] Initializing RTC test...                                    # initialization
[!] Note: writing RTC requires root privileges.                 # note that root is required
[*] RTC time: 2026-04-25 10:30:05                               # current RTC time
[*] System time: 2026-04-25 10:35:20                            # current system time
[√] RTC set to system time successfully.                        # RTC written successfully
```

**Exit Codes:**

| Exit Code | Meaning |
| :---: | --- |
| `0` | Read succeeded (or write succeeded) |
| `-1` | Parameter error, device not present, invalid RTC time, or ioctl failure |
