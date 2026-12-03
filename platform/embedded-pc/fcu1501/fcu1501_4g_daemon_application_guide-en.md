

# 4G Daemon Application Guide

Document classification: □ Top secret □ Secret □ Internal information ■ Open                                                                                                              

## Copyright 

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.   
Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.  
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## 1. Overview

**Module-level Monitoring:**

- Monitor registration, attachment, and dial-up status, redial, reset, or restart the module according to the configured recovery policy after an abnormal state.
- Monitor the SIM card status. If the SIM card is not detected, reset or restart the module according to the configured policy so that it can detect the card again.

**Application-level Monitoring:**

- Use ping tests to monitor the current network status.
- After a configurable number of consecutive ping failures, recheck the module status.
- Configure the ping interval, destination address, and retry count.
- Configure the recovery action for a ping failure.
- Periodically monitor changes in received packet counts.
- If no traffic growth is detected within a configurable timeout period, recheck the module status.
- Configure the traffic-growth threshold and the recovery action after a no-data timeout.

**Logging and information storage**

The daemon logs normal and abnormal runtime events, including startup and shutdown information, important AT commands, network registration changes, dial-up status changes, redial operations and causes, and restart operations and causes. Entries include timestamps in `YYYY-MM-DD HH:MM:SS` format.

- Each log file is limited to 2 MB.
- Two log files are used in rotation.
- The daemon reads and stores the module serial number, SIM ICCID, module details, carrier information, and APN.
- Debug-mode printing can be enabled.
- Dual-SIM switching is supported for a single module.

**Signal indicator behavior**

| Indicator | Module abnormal | Weak signal (unstable) | Medium signal (normal) | Strong signal (stable) |
|---|---:|---:|---:|---:|
| LED 1 | Off | On | On | On |
| LED 2 | Off | Off | On | On |
| LED 3 | Off | Off | Off | On |

**Supported platforms:** A40I, T507, 6UL, 6ULL, 8MP, 6Q  
**Supported modules:** EC20, Huawei ME909, EC200S, RG500U, EC200U

## 2. Program Usage

**Process name:** `mobilemgmt`

1. Download the 4G daemon executable that matches the platform and Linux version.
2. Copy the executable to a directory on the board.
3. Copy `daemon_4g.conf` to `/etc/wiet/`.
4. Run the daemon without command-line parameters:

```bash
./mobilemgmt
```

> All settings are configured in `daemon_4g.conf`. The file contains parameter descriptions.  
> Review the configuration file before use. Platform-specific settings are marked with `pay attention`.  
> The `killall` command must be supported; otherwise, `udhcpc` processes may not be terminated correctly and memory leaks may occur.  
> `/etc/wiet` does not exist by default. Create it before deployment.  
> Modules that dial using AT commands may require model-specific settings because the AT command format varies between vendors. Copy the applicable `module_model_format.conf` file to `/etc/wiet/`.

## 3. Generated Files

The 4G daemon can generate eight files. Their storage location is configurable in `daemon_4g.conf`.

| File | Description |
|---|---|
| `CSQ.txt` | Signal strength in formats such as `RSSI : -80`; valid ranges are approximately `-40` to `-140` or `9` to `31`. |
| `act.txt` | Access network and carrier information. The APN/network type may include GSM, EDGE, GPRS, WCDMA, TD-SCDMA, HSDPA, HSUPA, UMTS, 1XEVDO, or LTE. Carrier values include CHINA MOBILE, CHINA UNICOM, CHINA TELECOM, and OTHER. |
| `cereg.txt` | Network registration status: `0` not registered; `1` registered on a local network; `2` not registered while searching; `3` registration denied; `4` unknown; `5` registered for roaming. |
| `cgatt.txt` | Packet-domain attachment status: `0` unattached; `1` attached. |
| `dail.txt` | Dial-up status: `0` dial-up failed; `1` dial-up succeeded. |
| `err_msg.txt` | Preliminary network fault diagnosis, such as module loading failure, startup failure, missing SIM card, weak signal, overdue or locked SIM card, incorrect APN credentials, no IP address, data timeout, or ping timeout. |
| `information.txt` | Module information, including firmware version, ICCID, and IMSI. |
| `wireless_log.txt` | Rotating 2 MB log file containing normal operations, errors, resets, restarts, and received AT commands. |
| `history_csq.txt` | Recent signal-strength history. Two 512 KB files are used in rotation. |
