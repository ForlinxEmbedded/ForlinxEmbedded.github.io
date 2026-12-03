# USB-to-uart Packetization Workaround_Linux6.1.99

Document classification: □ Top secret □ Secret □ Internal information ■ Open                                                                                                              

## Copyright 

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.   
Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.  
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## Overview

The extended FCU1501 board provides four USB-to-UART ports. When more than 64 bytes are transferred, received data may be split into multiple packets.

This document describes a driver-level workaround.

> Enabling this workaround introduces additional UART receive latency. Use it only if the added delay is acceptable.

## Revision History

| Date | Version | Changes |
|---|---|---|
| 16/10/2026 | V1.0 | Initial release |

## 1. Root Cause

The USB-to-UART interface has no UART receive idle hardware mechanism. USB URBs are submitted and reported to the TTY layer as soon as they arrive, so internal device-buffer boundaries can appear as separate reads.

The workaround changes the receive path so that data is reported after the line has been idle for a configurable period, emulating UART DMA receive timeout behavior.

## 2. Driver Modification

The following changes configure a coalescing window for CH343 receive URBs:

```diff
diff --git a/kernel/drivers/usb/serial/ch343.c b/kernel/drivers/usb/serial/ch343.c
@@ -690,21 +691,55 @@ static int ch343_submit_read_urbs(struct ch343 *ch343, gfp_t mem_flags)
+static unsigned int ch343_rx_coalesce_ms = 10;
+module_param_named(rx_coalesce_ms, ch343_rx_coalesce_ms, uint, 0644);
+MODULE_PARM_DESC(rx_coalesce_ms,
+       "milliseconds of line idle before received data is passed on (0 disables coalescing)");
+
+static void ch343_rx_timer(struct timer_list *t)
+{
+       struct ch343 *ch343 = from_timer(ch343, t, rx_timer);
+       tty_flip_buffer_push(&ch343->port);
+}

 static void ch343_process_read_urb(struct ch343 *ch343, struct urb *urb)
 {
-       if (!urb->actual_length)
+       unsigned int len = urb->actual_length;
+
+       if (!len)
                return;

-       ch343->iocount.rx += urb->actual_length;
+       ch343->iocount.rx += len;

 #if (LINUX_VERSION_CODE >= KERNEL_VERSION(3, 9, 0))
-       tty_insert_flip_string(&ch343->port, urb->transfer_buffer,
-                              urb->actual_length);
-       tty_flip_buffer_push(&ch343->port);
+       if (!ch343_rx_coalesce_ms) {
+               tty_insert_flip_string(&ch343->port, urb->transfer_buffer, len);
+               tty_flip_buffer_push(&ch343->port);
+               return;
+       }
+
+       if (tty_buffer_space_avail(&ch343->port) < len)
+               tty_flip_buffer_push(&ch343->port);
+
+       tty_insert_flip_string(&ch343->port, urb->transfer_buffer, len);
+       mod_timer(&ch343->rx_timer,
+                 jiffies + msecs_to_jiffies(ch343_rx_coalesce_ms));
 #else
...
@@ -2070,6 +2110,7 @@ static int ch343_probe(struct usb_interface *intf,
        tty_port_init(&ch343->port);
        ch343->port.ops = &ch343_port_ops;
+       timer_setup(&ch343->rx_timer, ch343_rx_timer, 0);
diff --git a/kernel/drivers/usb/serial/ch343.h b/kernel/drivers/usb/serial/ch343.h
@@ -196,6 +196,7 @@ struct ch343 {
        unsigned int susp_count;
+       struct timer_list rx_timer;
```

### 2.1 Coalesce by Receive Timeout

`ch343_process_read_urb()` no longer pushes every URB to the TTY layer immediately. Data remains in the TTY flip buffer, and the receive timer is rearmed for each new chunk. The data is delivered after the line remains idle for `ch343_rx_coalesce_ms`.

### 2.2 Runtime Parameter

The default coalescing window is 10 ms:

```bash
/sys/module/ch343/parameters/rx_coalesce_ms
```

- `0` disables coalescing and restores the original behavior.
- The parameter is writable with a permission of `0644`.

### 2.3 Preventing Data Loss

Before inserting data, the driver checks `tty_buffer_space_avail()`. If the flip buffer has insufficient space, it flushes the buffered data before inserting the next URB.

### 2.4 Timer Cleanup

Timer cleanup is performed during:

- Port shutdown
- USB device disconnect
- URB traffic shutdown

## 3. Validation

The receive window must be longer than the interval between packet fragments. The fragment interval depends on the baud rate and the internal USB-UART buffer.

| Fragment interval | Recommended window |
|---|---|
| Approximately 5.5 ms at 115200 baud (64-byte buffer) | 10 ms |
| Approximately 66 ms at 9600 baud | Approximately 80 ms |

Test the workaround with the following commands:

```bash
echo 50 > /sys/module/ch343/parameters/rx_coalesce_ms
echo 0  > /sys/module/ch343/parameters/rx_coalesce_ms
```

Test with a receive packet larger than 64 bytes:

1. Set the window to 50–100 ms.
2. Confirm that the application receives the full packet as a single read.
3. Reduce the window until the packet is still coalesced without unacceptable latency.
