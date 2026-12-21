# OK3562 5.10.198 Buildroot Automatic Watchdog Feeding and Application Takeover

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/10/2025 | V1.0 | Initial release |

## Modification Method

This implements automatic watchdog feeding at the low level on the OK3562 platform: the system feeds the watchdog automatically after boot, and stops feeding once an application takes over.

Modify `kernel-5.10/drivers/watchdog/watchdog_dev.c`:

```text
	/* If the watchdog was not stopped, send a keepalive ping */
	if (err < 0) {
		pr_crit("watchdog%d: watchdog did not stop!\n", wdd->id);
		watchdog_ping(wdd);
	}

+	/*
+	 * Userspace released the device without magic-close ('V'): the keeper
+	 * is gone or dead. Stop the kernel from taking over the feeding so
+	 * the hardware countdown keeps running unless another userspace
+	 * opens the device in time.
+	 */
+	clear_bit(WDOG_ACTIVE, &wdd->status);
+	clear_bit(WDOG_HW_RUNNING, &wdd->status);

	watchdog_update_worker(wdd);
```

Purpose of the change: after an application closes the device (without writing the magic character `V`), the kernel no longer takes over feeding and hands control back to the hardware countdown. This allows the watchdog to reset the system if the application crashes or exits.

Modify `kernel-5.10/drivers/watchdog/dw_wdt.c`:

```text
	} else {
		wdd->timeout = DW_WDT_DEFAULT_SECONDS;
		watchdog_init_timeout(wdd, 0, dev);
+		/* Auto-start watchdog at boot: kernel pings it until userspace
+		 * opens /dev/watchdog and takes over feeding. */
+		dw_wdt_start(wdd);                      /* Start the watchdog automatically at boot */
+		set_bit(WDOG_HW_RUNNING, &wdd->status); /* Mark the hardware as running; the kernel starts feeding */
	}
```

Purpose of the change: start the watchdog automatically at boot so the kernel takes over feeding. Patches: [0002-watchdog-dev-no-takeover-after-release.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/58711201/1794200567245-d5aa9b26-574c-4783-ab7a-0a9916f651c1.patch) and [0001-dw_wdt-autostart.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/58711201/1794200567253-4e04e4f6-f60f-4b5b-963a-d8fa1978ed7b.patch).

Application-level modification:

```text
#include <fcntl.h>
#include <sys/ioctl.h>
#include <linux/watchdog.h>
#include <unistd.h>

int wdt_fd = open("/dev/watchdog", O_WRONLY);   /* After open, the system stops feeding and hands the watchdog to the application */
ioctl(wdt_fd, WDIOC_KEEPALIVE, 0);              /* Feed the watchdog */
```
