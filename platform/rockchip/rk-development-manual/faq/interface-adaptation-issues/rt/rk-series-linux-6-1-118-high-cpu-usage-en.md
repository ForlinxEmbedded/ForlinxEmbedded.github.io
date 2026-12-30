# RK Series Linux 6.1.118 High CPU Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/12/2026 | V1.0 | Initial release |

## Overview

This article describes abnormally high CPU usage on RK series platforms running Linux 6.1.118 with the PREEMPT_RT real-time kernel, along with its cause and solutions.

## 1. Symptom

When a customer's application runs several high-priority tasks, CPU usage on the cores executing those tasks approaches 100%, and the kernel-mode share of the load is much higher than the user-mode share. As a result, the application logic cannot keep up, and the system throws a performance-limit exception after only a dozen minutes or so of operation.

## 2. Cause

The issue is related to Rockchip's vendor-specific real-time optimization layered on top of PREEMPT_RT (not the upstream standard PREEMPT_RT implementation). The relevant logic is shown below.

For high-priority RT tasks (`task->prio <= 50`), the final segment of `nanosleep` does not rely on an hrtimer wake-up; instead, the CPU spins in a tight loop until the target time arrives. This significantly improves real-time performance by eliminating the tens of microseconds of jitter caused by hrtimer wake-ups; tests on Linux 6.1.118 using `cyclictest` under load show good results. However, the CPU stays at 100% during the spin. If there are many high-priority tasks that all match the default threshold (`prio <= 50`), each spin of up to 50 µs can drive overall CPU usage very high.

```shell
#ifdef CONFIG_PREEMPT_RT
static int hrtimer_latency_ns = 50000;        /* spin window: 50 us */
static int hrtimer_latency_valid_prio = 50;   /* match threshold: kernel prio <= 50 */
static unsigned int bad_latency;
static unsigned int max_latency;
module_param(hrtimer_latency_ns, int, 0644);
module_param(hrtimer_latency_valid_prio, int, 0644);
#endif

static int __sched do_nanosleep(struct hrtimer_sleeper *t, enum hrtimer_mode mode)
{
#ifdef CONFIG_PREEMPT_RT
    if (hrtimer_latency_ns
        && (current->prio <= hrtimer_latency_valid_prio)
        && (current->hrtimer_softexpires == 0)) {

        softexpires = hrtimer_get_softexpires(&t->timer);
        ...
        delta = current->hrtimer_softexpires - now;
        if (delta <= hrtimer_latency_ns) {
            /* Less than 50 us until expiry: spin on the CPU */
            while (t->timer.base->get_time() < current->hrtimer_softexpires)
                ;
            return 0;
        }
        /* Further from expiry: let hrtimer wake 50 us early, then spin */
        softexpires -= hrtimer_latency_ns;
        hrtimer_set_expires_range_ns(&t->timer, softexpires, 0);
    }
#endif
    ...
}
```

## 3. Solutions

### 3.1 Remove the Vendor Optimization

Delete the entire optimization block wrapped in `#ifdef CONFIG_PREEMPT_RT` from `do_nanosleep()` in the Rockchip real-time patch described above, so that the vendor optimization is not used.

### 3.2 Selectively Tune the Optimization

Rockchip exposes runtime interfaces for this optimization. The table below lists the corresponding parameters and their meanings.

| Parameter | Description | Default |
| --- | --- | --- |
| `hrtimer_latency_ns` | Spin window size in nanoseconds. Set to `0` to completely disable spinning. | 50000 (50 us) |
| `hrtimer_latency_valid_prio` | Priority threshold. Only threads with `task->prio <= this value` enter the spin path. | 50 |
| `bad_latency` | Statistic: maximum expiry delay still observed after spinning. | 0 |
| `max_latency` | Statistic: maximum expiry overrun before spinning starts. | 0 |

The corresponding sysfs parameter paths are:

```shell
/sys/module/hrtimer/parameters/hrtimer_latency_ns
/sys/module/hrtimer/parameters/hrtimer_latency_valid_prio
/sys/module/hrtimer/parameters/bad_latency
/sys/module/hrtimer/parameters/max_latency
```

For example, run `echo 0 > /sys/module/hrtimer/parameters/hrtimer_latency_ns` to completely disable the spin path while leaving the code unchanged. You can also adjust the priority threshold and the spin window to reduce how often the path is hit: change `hrtimer_latency_valid_prio` to adjust the first-level priority match probability, and change `hrtimer_latency_ns` to adjust the second-level time-window match probability and shorten the spin duration.
