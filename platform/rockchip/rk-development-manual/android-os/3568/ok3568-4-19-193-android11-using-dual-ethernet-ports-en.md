# OK3568 4.19.193 Android 11 Using Dual Ethernet Ports

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Scope

This guide applies mainly to the OKT3568-C platform running Android 11. Other platforms can also use it as a reference, but differences exist between platforms, so customers need to adapt the steps to their own use.

## Related Settings

Source code modification:

[ok3568_adapt_double_ethx.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/58711201/1777519063928-3ee8f05a-4ffb-45ea-a7e4-7765bb7b6c20.patch)

Method for setting `eth1` from the command line:

```plain
settings put global def_net_ethx_staticinfo "192.168.1.66,24,192.168.1.1,8.8.8.8,8.8.4.4"
```

The setting method in the APK is as follows:

```plain
import android.content.ContentResolver;
import android.provider.Settings;
ContentResolver contentResolver = this.getContentResolver();
//def_net_ethx_staticinfoStores the static IP information for eth1 in the format:ip、mask degrees、gateway、dns1、dns2
Settings.Global.putString(contentResolver, "def_net_ethx_staticinfo", "192.168.1.66,24,192.168.1.1,8.8.8.8,8.8.4.4");
```

The current system's IP configuration method can only save the Ethernet information of either `eth0` or `eth1` (for example, after `setIpConfig(eth1)` and then `setIpConfig(eth0)`, only the IP information of `eth0` is saved and that of `eth1` is overwritten).

The system generally saves IP settings in `/misc/ethernet/ipconfig.txt`, so we save the `eth0` information separately in `Ipconfig.txt` and store the `eth1` information in a system variable.

`eth0` is used for Internet access and `eth1` for LAN access.
