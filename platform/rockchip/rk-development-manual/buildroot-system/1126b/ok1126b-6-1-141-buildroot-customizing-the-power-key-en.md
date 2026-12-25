# OK1126B 6.1.141 Buildroot Customizing the Power Key

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Overview

This article describes how to customize the OK1126B power key, for example by extending the long-press soft-shutdown timeout or disabling the suspend function.

## 1. Default Power Key Behavior

| Action | Behavior |
| --- | --- |
| Short press (released within 3 seconds) | Suspend; press the power key again to wake |
| Long press (held for >= 3 seconds) | Soft shutdown |
| Hold continuously (>= 3 seconds without releasing) | After soft shutdown, the key keeps power asserted, so the board powers back on immediately after shutdown completes |

## 2. Customizing the Power Key

### 2.1 Adjusting the Long-Press Shutdown Timeout

Modify the overlay source file `device/rockchip/common/overlays/rootfs/input-event-daemon/usr/bin/power-key.sh` in the SDK and change the long-press threshold from 3 seconds to 5 seconds:

```plain
# Before (power-key.sh:5)
LONG_PRESS_TIMEOUT=3 # s

# After
LONG_PRESS_TIMEOUT=5 # s
```

Full contents of the file:

```shell
#!/bin/sh

EVENT=${1:-short-press}

LONG_PRESS_TIMEOUT=5 # s
DEBOUNCE=2 # s
```

You can also edit the same line directly in `/usr/bin/power-key.sh` on the board.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-customizing-the-power-key-en/e15_08_img016.png)

### 2.2 Disabling Short-Press Suspend (Long-Press Shutdown Only)

Modify `device/rockchip/common/overlays/rootfs/input-event-daemon/usr/bin/power-key.sh` so that a short press returns immediately without suspending.

Original `short_press()` function:

```shell
short_press()
{
	log "Power key short press..."

	if ! check_suspend_state; then
		log "Do nothing!"
		return 0
	fi

	if which systemctl >/dev/null; then
		SUSPEND_CMD="systemctl suspend"
	elif which pm-suspend >/dev/null; then
		SUSPEND_CMD="pm-suspend"
	else
		SUSPEND_CMD="echo -n mem > /sys/power/state"
	fi

	log "Prepare to suspend..."
	touch /sys/power/state
	sh -c "$SUSPEND_CMD"
	touch /sys/power/state
}
```

Modified `short_press()` function:

```shell
short_press()
{
	log "Power key short press (suspend disabled)."
	return 0
}
```

The `short_press()` function in `/usr/bin/power-key.sh` on the board:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-customizing-the-power-key-en/e15_08_img017.png)

After the change, a short press of the power key does nothing, while a long press of >= 3 seconds still triggers soft shutdown.
