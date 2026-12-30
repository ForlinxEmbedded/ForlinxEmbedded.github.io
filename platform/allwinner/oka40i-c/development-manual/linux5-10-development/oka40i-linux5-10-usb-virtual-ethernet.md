# OKA40I USB Virtual Network Interface Application Note (Linux 5.10)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/09/2024 | V1.0 | Initial Version |

## Overview

This document introduces the USB virtual network interface on the OKA40i-C development board; users can refer to it for operation.

## Loading Kernel Drivers

Run `./build.sh menuconfig` in the `OKA40i-linux-sdk` directory to open the graphical configuration interface and check the relevant options in the screens below.

```text
Device Drivers ---> 
		[ * ] USB support ---> 
			<*> USB Gadget Support --->
				[ * ]  Ethernet Control Model (CDC ECM)
				[ * ]  RNDIS
```

​![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-usb-virtual-ethernet/1727236461178_1cc0a416_62c9_4579_b5d5_6e8e875aa4a7.png)

```text
Device Drivers ---> 
		[ * ] USB support --->
			<*> USB Gadget Support --->
				USB Gadget precomposed configurations --->
					<M> Ethernet Gadget (with CDC Ethernet support)
						[ * ] RNDIS support
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-usb-virtual-ethernet/1727236483246_aece66a0_1ce9_4d7d_b162_9fc9f9a361e8.png)

After modification, run `./build.sh saveconfig` to save the changes.

## Modifying the Driver

Apply the modifications according to the provided patch.

OKA40i-linux-sdk/kernel

```text
diff --git a/linux-5.10/drivers/usb/gadget/function/u_ether.c b/linux-5.10/drivers/usb/gadget/function/u_ether.c
old mode 100644
new mode 100755
index 64ef97ab9..45590e3ef
--- a/linux-5.10/drivers/usb/gadget/function/u_ether.c
+++ b/linux-5.10/drivers/usb/gadget/function/u_ether.c
@@ -218,7 +218,11 @@ rx_submit(struct eth_dev *dev, struct usb_request *req, gfp_t gfp_flags)
                size = max_t(size_t, size, dev->port_usb->fixed_out_len);
        spin_unlock_irqrestore(&dev->lock, flags);

-       skb = __netdev_alloc_skb(dev->net, size + NET_IP_ALIGN, gfp_flags);
+       #ifdef CONFIG_USB_SUNXI_UDC0
+               skb = netdev_alloc_skb_ip_align((struct net_device *)dev, size);
+       #else
+               skb = __netdev_alloc_skb((struct net_device *)dev, size + NET_IP_ALIGN, gfp_flags);
+       #endif
if (skb == NULL) {
DBG(dev, "no rx skb
");
goto enomem;
```

OKA40i-linux-sdk/bsp

```text
diff --git a/drivers/usb/sunxi_usb/udc/sunxi_udc.c b/drivers/usb/sunxi_usb/udc/sunxi_udc.c
old mode 100644
new mode 100755
index 4972dbb..1402213
--- a/drivers/usb/sunxi_usb/udc/sunxi_udc.c
+++ b/drivers/usb/sunxi_usb/udc/sunxi_udc.c
@@ -2620,6 +2620,7 @@ static int sunxi_udc_queue(struct usb_ep *_ep,
        struct sunxi_udc *dev = NULL;
        unsigned long flags = 0;
        u8 old_ep_index = 0;
+       int ret;

if (_ep == NULL || _req == NULL) {
DMSG_PANIC("ERR: invalid argment
");
@@ -2650,13 +2651,18 @@ static int sunxi_udc_queue(struct usb_ep *_ep,
return -EINVAL;
}

-       sunxi_udc_handle_unaligned_buf_start(ep, req);
+       //sunxi_udc_handle_unaligned_buf_start(ep, req);
spin_lock_irqsave(&ep->dev->lock, flags);
_req->status = -EINPROGRESS;
_req->actual = 0;

if (is_sunxi_udc_dma_capable(req, ep)) {
spin_unlock_irqrestore(&ep->dev->lock, flags);
+
+               ret = sunxi_udc_handle_unaligned_buf_start(ep, req);
+               if (ret)
+                      return ret;
+
sunxi_udc_map_dma_buffer(req, dev, ep);
spin_lock_irqsave(&ep->dev->lock, flags);
}
```

## Disabling ADB Service Auto-Start at Boot

There are currently two ways to disable ADB service auto-start at boot:

- Delete `/etc/init.d/S50adb_start` on the development board or rename it to `bak-S50adb_start`

- Delete `OKA40i-linux-sdk/out/a40i_h/OKA40i-C/buildroot/buildroot/target/etc/init.d/S50adb_start` in the source code or rename it to `bak-S50adb_start`, then compile to generate the image.

## Test Method

After making the changes above, perform a full build to generate the image.

Load the corresponding driver on the board with `insmod /lib/modules/5.10.149/g_ether.ko`; you can then see the corresponding USB NIC with `ifconfig`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-usb-virtual-ethernet/1727243162050_e80a3117_301b_4bf6_90de_a1679c343563.png)

At the same time, Windows recognizes it as a network module.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux5-10-development/oka40i-linux5-10-usb-virtual-ethernet/1727243194168_6d72ef9a_9ffe_4735_80b5_77ad2df0d8ae.png)
