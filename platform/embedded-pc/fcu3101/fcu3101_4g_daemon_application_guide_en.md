# 4G Daemon Application Guide

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.

Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms. 

The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## 1. 4G Daemon Overview

**Module level**

- Monitors registration status, attach status, and dial-up status. If an anomaly is detected, the daemon redials, resets, or restarts the module according to the configured policy.
- Monitors SIM card status. If no SIM card is detected, the daemon resets or restarts the module according to the reset policy so that it can detect the card again.

**Application level**

- Checks the current network status with ping. If a configured number of consecutive pings receive no reply, the daemon rechecks the module-level status. The check can be enabled or disabled; the ping interval, target address, and ping count are configurable, as is the action to take when ping fails.
- Periodically checks whether the received packet count is increasing. If it does not increase within the timeout, the daemon rechecks the module-level status. The timeout, packet-growth threshold, and action to take when no data is detected are configurable.

**Log storage** — Records normal and abnormal operation after startup, important AT command exchanges, changes in network registration status, changes in dial-up status, redials and their causes, restarts and their causes, and so on. Entries are timestamped in the format `[YYYY-MM-DD HH:MM:SS]`. Each log file is capped at 2 MB, with two files used in rotation.

**Information storage** — Reads the module serial number, SIM card serial number, detailed module information, operator information, access point, and so on, and writes them to a file.

Console output verbosity can be configured for debug mode.

Dual-SIM switching on a single module is supported.

If signal strength indicators are fitted:

| Indicator | Module fault | Low signal (unstable communication) | Medium signal (normal communication) | High signal (stable communication) |
| --- | --- | --- | --- | --- |
| LED 1 | Off | On | On | On |
| LED 2 | Off | Off | On | On |
| LED 3 | Off | Off | Off | On |

Supported platforms: A40I, T507, 6UL, 6ULL, 8MP, 6Q

Supported modules: EC20, Huawei ME909, EC200S, RG500U, EC200U

## 2. Running the Daemon

Process name: `mobilemgmt`

Usage: Download the 4G daemon executable that matches your platform and Linux version.

Copy the executable to any directory on the board, copy the `daemon_4g.conf` configuration file to `/etc/wiet/`, and then run the daemon without arguments.

+ All settings are made by editing `daemon_4g.conf`; parameter descriptions are included in the file.
+ Read the configuration file carefully before use. Platform-specific requirements are marked with **pay attention**.
+ The `killall` command must be supported; otherwise `udhcpc` cannot be terminated properly and memory leaks will occur.
+ The `/etc/wiet/` directory does not exist by default and must be created.
+ Modules that dial with AT commands require special settings because AT command formats and contents vary by vendor. All modules that have been adapted and tested ship with a `<module_model>_format.conf` file. All such `.conf` files must be placed in `/etc/wiet/`.

## 3. Generated Files

The 4G daemon generates eight files. The directory can be set in the configuration file. 
The file contents are described below:

| File | Description |
| --- | --- |
| `CSQ.txt` | Signal strength. Format: `RSSI : -80`. Range: -40 to -140, or 9 to 31. |
| `act.txt` | Access point. Format: `act : <access point>`. Access technologies include 2G: GSM / EDGE / GPRS; 3G: WCDMA / TD-SCDMA / HSDPA / HSUPA / UMTS / 1xEVDO; 4G: LTE. Operator format: `oper:<operator>`, where operator is CHINA MOBILE, CHINA UNICOM, CHINA TELECOM, or OTHER. |
| `cereg.txt` | Module registration status with the base station. Format: a value from 0 to 5. 0 = not registered; 1 = registered on the local network; 2 = not registered, but searching for a base station; 3 = registration denied; 4 = unknown; 5 = registered on a roaming network. |
| `cgatt.txt` | Attach status. Format: 0 or 1. 0 = not attached; 1 = attached. |
| `dail.txt` | Dial-up status. Format: 0 or 1. 0 = dial-up failed; 1 = dial-up succeeded. |
| `err_msg.txt` | Predicted network fault. Messages:<br/>`err:The module is not loaded properly` — module not loaded successfully<br/>`err:The module does not start up normally` — module did not power on normally<br/>`err:No sim card` — no SIM card<br/>`err:The signal intensity is weak,please confirm whether the antenna is inserted` — weak signal; check whether the antenna is connected<br/>`err:please confirm if the card is overdue or the sim card is locked` — check whether the SIM is out of credit or the IoT SIM is locked<br/>`err:please confirm if the APN,User name, password is correct.` — check the APN, user name, and password<br/>`err:cannot get IP` — failed to obtain an IP address<br/>`err:No data timeout` — no data received before timeout<br/>`err:ping no receipt` — no ping reply |
| `information.txt` | Module information. Example:<br/>`version : EC20CEHDLGR06A09M1G`<br/>`ICCID : 89860323743125729869`<br/>`IMSI : 460115765865933` |
| `wireless_log.txt` | History log stored in two rotating 2 MB files. Records normal operation, errors, resets, restarts, and all received AT commands. |
| `history_csq.txt` | Signal strength history over a retention period, stored in two rotating 512 KB files. |
