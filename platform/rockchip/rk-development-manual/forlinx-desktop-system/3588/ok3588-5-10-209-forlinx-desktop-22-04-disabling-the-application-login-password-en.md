# OK3588 5.10.209 Forlinx Desktop 22.04 Disabling the Application Login Password

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/04/2026 | V1.0 | Initial release |


## Overview

Based on the OK3588 Ubuntu 22.04 R4 documentation package, this document disables the password prompt when opening applications (the Chromium browser).

## 1. Background

When launching an application (browser) from the graphical desktop, a password is requested. The customer wants to disable this prompt.

## 2. Analysis

This is generally not a password requirement of the browser itself; it is the **system keyring (Keyring)** prompting for a password. This is common on Ubuntu 22.04, especially when desktop auto-login is enabled.

## 3. Solution

To avoid the password prompt on OK3588, disable the keyring:

```text
sudo apt remove gnome-keyring
```text
Alternatively:

```text
mv /usr/bin/gnome-keyring-daemon /usr/bin/gnome-keyring-daemon.bak
```text
