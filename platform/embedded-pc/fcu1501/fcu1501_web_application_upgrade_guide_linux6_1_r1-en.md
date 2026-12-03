# Web Application Upgrade Guide_Linux 6.1.99

Document classification: □ Top secret □ Secret □ Internal information ■ Open                                                                                                              

## Copyright 

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.   
Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.  
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## 1. Introduction

This document explains how to upgrade the web application on FCU1501 Linux 6.1 R1 and enable 4G daemon protection so that the 4G connection can recover after a power-cycle reboot.

## 2. Upgrade Procedure

**Step 1: Check the Current Web Version**

Open the FCU1501 web configuration page:

```text
http://192.168.0.232:8081/
```

![Check the current web version](images_web_upgrade/01_current_web_version.png)

**Step 2: Upload and Extract the Web Package**

Upload `web.fcu1501.1.0.2.tar.gz` to `/userdata` on the FCU1501, then extract it:

```bash
cd /userdata
tar -xvf web.fcu1501.1.0.2.tar.gz
```

Extraction replaces the existing `web` directory under `/userdata`.

Change `/etc/wiet/daemon_4g.conf` as follows:

```text
log_path = /run/daemon_4g/
```

![Upload the web package](images_web_upgrade/02_upload_web_package.png)
![Extract the web package](images_web_upgrade/03_extract_web_package.png)
![Update daemon_4g.conf](images_web_upgrade/04_update_daemon_conf.png)

**Step 3: Reboot the FCU1501**

```bash
reboot
```

![Reboot the device](images_web_upgrade/05_reboot_command.png)

**Step 4: Confirm the Web Upgrade**

Log in to the web configuration page again and verify that the web version has changed:

```text
http://192.168.0.232:8081/
```

![Verify the upgraded web version](images_web_upgrade/06_upgraded_web_version.png)

**Step 5: Test 4G Reconnection**

1. Power off the device.
2. Insert the SIM card.
3. Connect the 4G antenna.
4. Power on the device.
5. Open the web configuration page and configure 4G networking.
6. Confirm that dial-up succeeds.

![Configure 4G networking](images_web_upgrade/07_configure_4g_network.png)
![Confirm successful dial-up](images_web_upgrade/08_dialup_success.png)

**Step 6: Verify Recovery after Power Cycling**

After dial-up succeeds, power-cycle the device. Then verify that dialing succeeds again through the web page or confirm that the `usb0` interface has obtained an IP address with `ifconfig`.

```bash
ifconfig usb0
```

![Verify 4G status after reboot](images_web_upgrade/09_4g_status_after_reboot.png)
![Verify the usb0 IP address](images_web_upgrade/10_usb0_ip_address.png)
