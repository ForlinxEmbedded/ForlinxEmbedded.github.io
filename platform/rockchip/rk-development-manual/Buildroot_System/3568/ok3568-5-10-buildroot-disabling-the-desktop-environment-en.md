# OK3568 5.10 Buildroot Disabling the Desktop Environment

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Overview
This document describes how to remove an unused desktop environment and its applications from a Linux or Ubuntu system on the development board.

## 2. Linux System
Delete the following file, save the change, and reboot to remove the desktop environment:

![S99matrix-browser location](https://cdn.nlark.com/yuque/0/2025/png/58711201/1759218469484-08a0fc0d-7b63-456d-b3f1-8b71a5c69e48.png)

```text
rm S99matrix-browser
```

![Removed startup script](https://cdn.nlark.com/yuque/0/2025/png/58711201/1759218466446-c0da8fa0-e35d-40b6-8b29-26418d47fd1d.png)

After rebooting, the system will no longer enter the desktop environment and will remain on the boot logo screen.

![Boot logo screen](https://cdn.nlark.com/yuque/0/2025/png/58711201/1759218349242-2545bd29-dfa0-43c9-a79d-aeff45b22730.png)

## 3. Ubuntu System
The display manager can be controlled with the following commands.

Check the current status:

```text
sudo systemctl status display-manager.service
```

![Display manager status](https://cdn.nlark.com/yuque/0/2025/png/58711201/1759218461982-7bff7f6a-d524-4bf6-8a51-595bec5e0ee8.png)

Stop the running display manager service:

```text
sudo systemctl stop display-manager.service
```

![Display manager stopped](https://cdn.nlark.com/yuque/0/2025/png/58711201/1759218356052-2fb3289c-0687-4d1e-ae77-fd233c3dbf7e.png)

The desktop environment will close immediately. To prevent it from starting at every boot, disable its autostart service:

```text
sudo systemctl disable lightdm.service
```

![Disabled autostart](https://cdn.nlark.com/yuque/0/2025/png/58711201/1759218456876-cbbc9477-4633-4efb-868b-f94c81bfa110.png)

Run `sync` to save the changes and then reboot. The graphical interface will no longer start.

![Graphical interface disabled](https://cdn.nlark.com/yuque/0/2025/png/58711201/1759218361885-b7566470-a51d-472b-8e08-a3d12f2efe22.png)
