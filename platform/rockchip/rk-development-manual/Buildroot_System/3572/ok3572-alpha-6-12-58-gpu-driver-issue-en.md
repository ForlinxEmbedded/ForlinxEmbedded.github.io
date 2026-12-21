# OK3572 Alpha 6.12.58 GPU Driver Issue

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/11/2026 | V1.0 | Initial release |

## Background

### Symptoms
- Symptom 1: On the OK3572 Buildroot system, only the Weston background image is displayed by default; the Forlinx desktop application does not appear.
- Symptom 2: The screen flickers while browsing pages in Google Chrome.

![Screen flicker in Chrome](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3572/ok3572-alpha-6-12-58-gpu-driver-issue-en/1795678011316_140e548a_0b56_466d_81ce_9d3f01507f71.png)

### Cause
In the OK3572 native SDK, the `libmali` library has a problem with concatenated EGL extension fields: two extensions are not loaded. Updating the `libmali` library resolves the issue.

### Solution
Extract the attachment package and copy it to `/usr/lib/` on the development board:

```text
cp libmali-valhall-g310-g29p1.so    /usr/lib/libmali.so.1.10.0
ln -sfn libmali.so.1.10.0 /usr/lib/libmali.so.1
sync
```

Reboot the development board and test.

### Attachment
[libmali-valhall-g310-g29p1.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45535139/1795678318539-5089cef0-1a28-49ab-99a5-7c317bd984cf.zip)
