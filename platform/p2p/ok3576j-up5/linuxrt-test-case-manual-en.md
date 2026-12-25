# Linux Real-Time Test Manual

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| **Date** | **Manual Version** | **SoM Version** | **Carrier Board Version** | **Revision History** |
| :---: | :---: | :---: | :---: | --- |
| **09/10/2026** | **V1.0** | **RK3576-UP5 V1.1** | **V1.1** | Initial release |

## Overview

This manual describes Linux real-time optimization on the Forlinx OK3576-UP5 embedded platform, including PREEMPT_RT, CPU core isolation, and real-time performance testing.

**Symbols and Conventions:**

| Representation | Meaning |
| :---: | --- |
| **Note** | Important information requiring careful attention |
| 📚 | Test-related information |
| 🛤️ | Relevant file or directory path |
| Command | Command to enter at the terminal |
| Command output | Terminal or serial console output |
| **Highlighted output** | Key information in the output |
| // | Explanation of an entered command or output information |
| username@hostname | forlinx@ubuntu: development environment Ubuntu account information. Users can use this to determine the environment in which an operation is performed |

Example: After packaging the file system, use ls to view the generated files:

```bash
forlinx@ubuntu:~/3576$ ls                                  // list the files in this directory
OK3576-linux-source  OK3576-linux-source.tar.bz2
```

- forlinx@ubuntu: the username is forlinx and the hostname is ubuntu, indicating that the operation is performed in the Ubuntu development environment.
- // : an explanation of the operation command; no input is required.
- `ls`: command to enter at the terminal.
- **OK3576-linux-source**: highlighted output identifying the packaged file system.

## Intended Readers

This manual is intended for software developers.

## Application Scope

This manual applies to the Linux 6.1.141 operating system on the Forlinx RK3576-UP5 platform. Adapt the examples as required for other platforms.

## Preparation

**Scope and Objectives:**

- PREEMPT_RT principles, patch application, and verification.
- CPU core isolation principles, configuration, and verification.
- Real-time performance tests on the 3576-UP5 platform.

**Real-Time Kernel Requirements:**

The standard Linux kernel is designed for general-purpose computing and does not guarantee deterministic task response times. Industrial control, robotics, and motor drive applications may require responses within tens to hundreds of microseconds. Missed deadlines can cause equipment damage or production interruptions. Hard real-time systems have strict response-time limits; soft real-time systems tolerate occasional missed deadlines. PREEMPT_RT is a widely used approach to improve Linux real-time determinism.

**Real-Time Optimization Methods:**

Real-time performance can be improved at both system and application levels.

System-level optimization includes PREEMPT_RT and CPU core isolation.

Application-level optimization includes memory locking and other techniques.

**Development Environment:**

Host development environment: VMware 17.0.0, Ubuntu 22.04.4 LTS

U-Boot version: U-Boot 2017.09-g643df32e

Kernel version: Linux 6.1.141

Board operating system: Linux 6.1.141 + buildroot

## 1. PREEMPT_RT

**PREEMPT_RT** modifies Linux kernel locking and interrupt handling to improve preemption and reduce scheduling latency.

### 1.1 PREEMPT_RT Overview

#### 1.1.1 Real-Time Patch Principles

PREEMPT_RT makes most non-preemptible kernel sections preemptible. High-priority real-time tasks can preempt kernel execution except in critical sections that must disable interrupts, such as parts of the scheduler.

#### 1.1.2 PREEMPT_RT and Standard Kernel Comparison

| **Dimension** | **Normal Kernel** | **RT Kernel (after patching)** |
| :---: | :---: | :---: |
| Kernel preemption | Some paths are non-preemptible | Almost entirely preemptible |
| Interrupt handling | Interrupt context is not schedulable | Soft interrupts and most hard interrupts are threaded |
| Locking mechanism | Spinlocks with busy waiting | Sleepable rtmutex |
| CPU frequency | Dynamic frequency scaling (power saving) | Locked at the highest frequency |
| Clock mode | tickless (power saving) | 1000Hz periodic clock |
| swap / memory migration | Supported | Disabled (eliminates sources of latency jitter) |
| perf / ftrace | Available | Disabled (reduces tracing overhead) |
| printk | Synchronous, may block | Asynchronous, does not block the real-time path |

### 1.2 Configuration Procedure

#### 1.2.1 Real-Time Patch Location and Application

Patch archive: `5-Examples and Patches\Patches.zip`

```bash
0001-patch-6.1.99-rt36-on-rockckip-base-4f5be722d4021013.patch
0002-sched-isolation-remove-HK_FLAG_TICK-for-nohz_full-fo.patch
0003-mm-Kconfig-remove-selection-of-MIGRATION-for-CMA-to-.patch
0004-fix-preempt_rt-build-qmi_wwan_q.patch
```

**Note: Before applying the patches, verify that the current kernel version is 6.1.141 using the following command:**
```bash
forlinx@ubuntu:~$ vi /work/OK3576-linux-source/kernel/Makefile
# confirm VERSION = 6, PATCHLEVEL = 1, SUBLEVEL = 141
```

Copy all patches into the kernel directory and apply them in sequence:

```bash
forlinx@ubuntu:~$ cd work/OK3576-linux-source/kernel
forlinx@ubuntu:~/work/OK3576-linux-source/kernel$ git apply *.patch
```

#### 1.2.2 Real-Time Image Build

Before building, modify the SDK configuration file with RK_KERNEL_CFG_FRAGMENTS="rockchip_rt.config":

```bash
forlinx@ubuntu:~/work/OK3576-linux-source$ ./build.sh menuconfig
```

Build the real-time image:

```bash
forlinx@ubuntu:~/work/OK3576-linux-source$ ./build.sh
```

After the build is complete, flash the new `update.img` and restart the development board for the configuration to take effect.

#### 1.2.3 Verification

After flashing the image, run the following command to confirm that the RT patch is active:

```bash
$ uname -a
```

Example output:

```bash
Linux OK3576-UP5-buildroot 6.1.141-rt36 #5 SMP PREEMPT_RT Sun Sep 20 11:57:03 CST 2026 aarch64 GNU/Linux
```

If the output contains the `PREEMPT_RT` field, the real-time patch has been successfully applied.

## 2. Core Isolation

### 2.1 CPU Core Isolation Overview

Even with PREEMPT_RT, ordinary processes and kernel threads may compete with real-time tasks for CPU resources. CPU core isolation uses kernel boot parameters to reduce this interference by reserving selected cores for real-time workloads.

This is achieved through three parameters working together:

- `isolcpus=N`: Removes CPU N from the kernel scheduler's task queue, so ordinary processes are no longer assigned to run on that core.
- `nohz_full=N`: Disables the periodic timer interrupt (tick) on CPU N. The standard kernel generates a tick interrupt every 1 ms for scheduling timing, which periodically interrupts real-time tasks. Once disabled, the core is no longer disturbed by ticks.
- `rcu_nocbs=all`: Migrates the callback tasks of RCU (Read-Copy-Update, a kernel data synchronization mechanism) away from the isolated cores, preventing the kernel's background cleanup work from disturbing real-time tasks.

### 2.2 Configuration Procedure

#### 2.2.1 Kernel Boot Parameter Configuration

Open the DTS file:

```bash
forlinx@ubuntu:~/work/OK3576-linux-source$ vi kernel/arch/arm64/boot/dts/rockchip/OK3576-UP5-linux.dts
```

Add `isolcpus=7 nohz_full=7` to the `bootargs` of the `chosen` node to isolate core CPU7 from system task scheduling and use it as a real-time core.

```bash
  chosen: chosen {
-     bootargs = "fsck.mode=skip net.ifnames=0 earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=PARTUUID=614e0000-0000 rw rootwait"
+     bootargs = "fsck.mode=skip net.ifnames=0 earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=PARTUUID=614e0000-0000 isolcpus=7 nohz_full=7 rcu_nocbs=all rw rootwait"
  };
```

#### 2.2.2 Tick Timer Configuration

Open the rockchip_rt.config file:

```bash
forlinx@ubuntu:~/work/OK3576-linux-source/kernel$ vi
arch/arm64/config/configs/rockchip_rt.config
```

Change the CONFIG_HZ_PERIODIC configuration item to CONFIG_NO_HZ_FULL:

```bash
# CONFIG_MIGRATION is not set
CONFIG_CPU_FREQ_DEFAULT_GOV_PERFORMANCE=y
CONFIG_JUMP_LABEL=y
-CONFIG_HZ_PERIODIC=y
+CONFIG_NO_HZ_FULL=y
CONFIG_HZ_1000=y
CONFIG_PREEMPT_RT=y
```

#### 2.2.3 Build and Verification

Build the core isolation image:

```bash
forlinx@ubuntu:~/work/OK3576-linux-source$ ./build.sh kernel
```

After the build is complete, flash the new `boot.img` and restart the development board for the configuration to take effect.

**Boot Parameter Verification:**

```bash
cat /proc/cmdline
```

The output should contain `isolcpus=7 nohz_full=7`.

**CPU7 Isolation Verification:**

```bash
$ cat /sys/devices/system/cpu/isolated
```

An output of `7` indicates successful isolation.

## 3. Real-Time Performance Tests

The preceding sections describe system-level optimization using PREEMPT_RT and core isolation. This chapter evaluates the 3576-UP5 under three conditions: idle, full load, and full load with core isolation. Each test runs continuously for 12 hours.

**Performance Test Summary:**

The following table summarizes representative latency results. Detailed procedures and results appear later in this chapter. Actual results depend on system load and test parameters; adapt the configuration to the application.

| **Test Status** | **Maximum Latency (us)** | **Improvement Ratio** |
| :---: | :---: | :---: |
| RT patch (idle) | 4 | - |
| RT patch (full load) | 13 | - |
| RT patch + core isolation (full load) | 2 | 84.6% |

### 3.1 Test Environment

| **Item** | **Description** |
| :---: | :---: |
| Development board | RK3576-UP5 |
| Kernel version | kernel-6.1.141 |
| Real-time patch | PREEMPT_RT (patch-6.1.141) |
| Test tools | cyclictest (latency test), stress-ng (stress test) |
| Optimization techniques | Real-time patch + core isolation (CPU8), memory locking |
| Test scenarios | Idle state, full-load state |

### 3.2 Test Tools

#### 3.2.1 cyclictest

cyclictest measures Linux real-time scheduling latency by simulating periodic tasks. It reports minimum, average, and maximum latency and can generate a latency histogram.

Use the following command throughout this test:

```bash
cyclictest -m -Sp 99 -i 1000 -h 800 -D 12h -q > no_load_output
```

**Parameter Descriptions:**

| **Parameter** | **Description** |
| :---: | :---: |
| `-m` | Memory locking; locks currently and future allocated memory to prevent it from being swapped out to swap |
| -S | SMP mode: starts a test thread on each CPU core and automatically binds it to the corresponding core |
| `-p99` | Sets the thread scheduling priority to 99 (highest real-time priority) |
| `-i 1000` | Thread period interval of 1000 microseconds |
| `-h 800` | Maximum latency histogram value of 800 microseconds |
| -D 12h | Test duration of 12 hours |
| `-q` | Quiet mode; outputs only the summary result after the test ends |
| --help | More parameters can be viewed via help |

#### 3.2.2 stress-ng

stress-ng is used to simulate a full-load CPU scenario. Run the following command:

```bash
stress-ng --cpu 8 --io 8 --vm 8 --vm-bytes 1024M --timeout 45000s &
```

| **Parameter** | **Description** |
| :---: | :---: |
| --cpu 8 | Starts 8 CPU stress test processes |
| --io 8 | Starts 8 IO stress threads |
| --vm 8 | Starts 8 memory stress threads |
| --vm-bytes 1024M | All vm workers together allocate 1024MB |
| --timeout 45000s | Test duration of 45000 seconds ≈ 12.5 hours |

**Note:**

- **Restart the development board before each test to ensure a consistent environment.**

#### 3.2.3 taskset

taskset is a command-line tool under Linux used to **set or view the CPU affinity of a process**. In this experiment it is commonly used to set CPU affinity. Run the following command:

```bash
taskset -c 0-7
```

| **Parameter** | **Description** |
| :---: | :---: |
| `-c 0-7` | Sets the process CPU affinity to core0 through core7 |

#### 3.2.4 Test Result Interpretation

After the test ends, the log file (or terminal output) displays summary information in the following format:

```bash
# Min Latencies: 00005
# Avg Latencies: 00008
# Max Latencies: 00087
```

- **Min (minimum latency)**: The response time under ideal conditions, of limited reference value.
- **Avg (average latency)**: The average response time under typical load.
- **Max (maximum latency):** The worst observed latency. Compare this key metric with the application deadline.

The reported values are approximate. Maximum latency is the primary metric for evaluating real-time performance.

### 3.3 Test Procedure

#### 3.3.1 Real-Time Kernel Idle Test

This test establishes a performance baseline using the kernel with PREEMPT_RT applied.

**Command:**

```bash
# idle test
cyclictest -m -Sp99 -i1000 -h800 -D12h -q > no_load_output
```

**Result:**

```bash
root@OK3576-UP5-buildroot:~# cat no_load_output

# /dev/cpu_dma_latency set to 0us
# Histogram
# Histogram
000000 43050787 43059861        42866896        42645391        43192556        43188253        43188193        43193542
000001 147985   139209  332325  553179  006766  011066  011265  005414
000002 000637   000436  000316  000404  000550  000553  000361  000864
000003 000294   000311  000338  000777  000108  000107  000149  000155
000004 000202   000167  000113  000230  000007  000006  000008  000004
000005 000079   000012  000004  000007  000001  000000  000001  000000
000006 000015   000000  000002  000000  000000  000000  000002  000000
000007 000000   000000  000000  000001  000000  000000  000000  000000
000008 000000   000001  000000  000001  000000  000000  000001  000000
000009 000000   000000  000000  000001  000000  000000  000001  000000
000010 000001   000000  000000  000000  000000  000000  000000  000000
# Min Latencies: 00000 00000 00000 00000 00000 00000 00000 00000
# Avg Latencies: 00000 00000 00000 00000 00000 00000 00000 00000
# Max Latencies: 00010 00008 00006 00009 00005 00004 00009 00004
# Histogram Overflows: 00000 00000 00000 00000 00000 00000 00000 00000
# Histogram Overflow at cycle number:
# Thread 0:
# Thread 1:
# Thread 2:
# Thread 3:
# Thread 4:
# Thread 5:
# Thread 6:
# Thread 7:
```

#### 3.3.2 Real-Time Kernel Full-Load Test

**Command:**

```bash
# apply full load
stress-ng --cpu 8 --io 8 --vm 8 --vm-bytes 1024M --timeout 45000s &

# test under full load
cyclictest -m -Sp99 -i1000 -h800 -D12h -q > overload_output
```

**Result:**

```bash
root@OK3576-UP5-buildroot:~# cat overload_output
# /dev/cpu_dma_latency set to 0us
# Histogram
# Histogram
000000 096994   213468  506659  140963  333159  438927  040629  1156023
000001 9450260  12878558        14980342        12512617        19710587        17067650        4657189 14887201
000002 14094769 16513090        15663455        15229180        18315292        23201579        12038728        22309973
000003 16308414 10080973        11522039        13660292        4270579 2350842 15642026        4553822
000004 3085708  3133358 517233  1602480 406055  109271  8542510 235794
000005 156483   363770  007781  052668  098324  026574  1857611 041995
000006 007003   015985  000607  001665  039979  004401  297983  011839
000007 000350   000733  000455  000079  017162  000572  071302  002625
000008 000019   000057  000428  000001  005891  000064  031502  000469
000009 000000   000003  000425  000001  001696  000011  014209  000083
000010 000000   000000  000315  000000  000502  000004  004721  000015
000011 000000   000000  000167  000000  000237  000000  001147  000003
000012 000000   000000  000054  000000  000128  000002  000231  000001
000013 000000   000000  000012  000000  000087  000000  000054  000001
000014 000000   000000  000004  000000  000074  000000  000017  000000
000015 000000   000000  000000  000000  000058  000000  000003  000000
000016 000000   000000  000001  000000  000041  000000  000001  000000
000017 000000   000000  000000  000000  000032  000000  000003  000000
000018 000000   000000  000000  000000  000019  000000  000001  000000
000019 000000   000000  000000  000000  000016  000000  000000  000000
000020 000000   000000  000000  000000  000002  000000  000000  000000
000021 000000   000000  000000  000000  000002  000000  000000  000000
000022 000000   000000  000000  000000  000003  000000  000000  000000
# Min Latencies: 00000 00000 00000 00000 00000 00000 00000 00000
# Avg Latencies: 00002 00002 00001 00002 00001 00001 00002 00001
# Max Latencies: 00008 00009 00016 00009 00022 00012 00018 00013
# Histogram Overflows: 00000 00000 00000 00000 00000 00000 00000 00000
# Histogram Overflow at cycle number:
# Thread 0:
# Thread 1:
# Thread 2:
# Thread 3:
# Thread 4:
# Thread 5:
# Thread 6:
# Thread 7:
```

#### 3.3.3 Real-Time Kernel and Core Isolation Under Full Load

**Command:**

```bash
# core isolation full-load test
stress-ng --cpu 8 --io 8 --vm 8 --vm-bytes 1024M --timeout 45000s &
taskset -c 0-7 cyclictest -m -Sp99 -i1000 -h800 -D12h -q > iso_overload_output
```

**Result:**

```bash
root@OK3576-UP5-buildroot:~# cat iso_overload_output
# /dev/cpu_dma_latency set to 0us
# Histogram
# Histogram
000000 554606   623110  834037  437580  884763  736475  1146931 43038732
000001 16867475 15056452        16535959        10047815        22879059        7243003 24155640        161175
000002 17544080 14199377        14397854        13684063        18888869        17034976        17344977        000020
000003 7873301  12245531        10789601        13269889        449400  14560153        509558  000000
000004 351256   1035847 629257  4654735 068938  3229625 036520  000000
000005 008886   037928  012954  895193  021614  309194  005450  000000
000006 000333   001633  000289  169190  005353  051334  000701  000000
000007 000047   000092  000015  032296  001585  022526  000115  000000
000008 000009   000003  000001  006391  000303  009215  000020  000000
000009 000002   000000  000002  001733  000045  002682  000012  000000
000010 000002   000000  000002  000644  000017  000607  000005  000000
000011 000000   000000  000001  000261  000013  000117  000005  000000
000012 000001   000001  000000  000111  000006  000029  000004  000000
000013 000000   000000  000000  000046  000004  000011  000002  000000
000014 000002   000000  000000  000011  000000  000003  000000  000000
000015 000000   000000  000000  000006  000001  000002  000000  000000
000016 000000   000000  000000  000001  000000  000002  000000  000000
000017 000000   000000  000000  000004  000000  000000  000000  000000
000018 000000   000000  000000  000001  000000  000000  000000  000000
000019 000000   000000  000000  000001  000000  000000  000000  000000
000021 000000   000000  000000  000001  000000  000000  000000  000000
# Min Latencies: 00000 00000 00000 00000 00000 00000 00000 00000
# Avg Latencies: 00001 00001 00001 00002 00001 00002 00001 00000
# Max Latencies: 00014 00012 00011 00021 00015 00016 00013 00002
# Histogram Overflows: 00000 00000 00000 00000 00000 00000 00000 00000
# Histogram Overflow at cycle number:
# Thread 0:
# Thread 1:
# Thread 2:
# Thread 3:
# Thread 4:
# Thread 5:
# Thread 6:
# Thread 7:
```

### 3.4 Test Results

**Note:**

- **Power off and restart the development board between tests.**
- **The results are approximate and provided for reference. Adjust test parameters to suit the application.**
- **Improvement ratio: (X2-X1)/X2*100%.**

| **Test Data** | **Maximum Latency (us)** | **Count of Latency >1000us** | **Improvement Ratio** |
| :---: | :---: | :---: | :---: |
| Idle | 4 | 0 | - |
| Full load | 13 | 0 | - |
| Full load + core isolation | 2 | 0 | 84.6% |
