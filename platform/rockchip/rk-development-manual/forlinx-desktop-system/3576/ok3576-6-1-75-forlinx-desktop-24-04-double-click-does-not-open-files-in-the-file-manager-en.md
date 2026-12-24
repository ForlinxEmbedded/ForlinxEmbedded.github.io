# OK3576 6.1.75 Forlinx Desktop 24.04 Double-Click Does Not Open Files in the File Manager

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/09/2025 | V1.0 | Initial release |


## Overview

This document provides a solution for the issue where double-clicking a mouse does not open files in the file manager.

## 1. Issue

Customers found that double-clicking files in the file manager does not open them; they can only select or drag files with a single click. They want single-click opening, as on Android.

## 2. Patch

File path: `/etc/xdg/xfce4/xfconf/xfce-perchannel-xml/thunar.xml`

```text
<?xml version="1.0" encoding="UTF-8"?>

<channel name="thunar" version="1.0">
  <property name="last-view" type="string" value="ThunarIconView"/>
  <property name="last-icon-view-zoom-level" type="string" value="THUNAR_ZOOM_LEVEL_100_PERCENT"/>
  <property name="misc-single-click" type="bool" value="true"/>
</channel>
```text
The file under `/etc` provides the default configuration. If no default configuration exists, a temporary configuration file is generated under `/root/.config/`. Reboot the system for the change to take effect.
