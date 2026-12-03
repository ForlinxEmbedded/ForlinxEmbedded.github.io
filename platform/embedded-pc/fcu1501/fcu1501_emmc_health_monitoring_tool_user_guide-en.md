# EMMC Health Monitoring Tool User Guide

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.
Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

### Disclaimer

All content contained in this manual — including but not limited to text, images, programs, documents, test results, technical solutions, and support recommendations — is provided for customer reference during product development. Customers may choose to use, modify, or disregard any of this content according to their own needs. The company makes no express or implied warranty as to its completeness, accuracy, reliability, or suitability.

The company assumes no liability for any direct, indirect, incidental, or consequential losses (including but not limited to loss of profits, business interruption, or data loss) arising from the use of this manual or any information contained in it.

## 1. Introduction to Features of the eMMC Health Monitoring Tool

- Monitor the daily write volume of the eMMC from the customer. If it is assessed that the daily write volume is excessively high and continued use at this rate will prevent the eMMC from reaching its expected service life, the customer will be notified promptly.
- Monitor the service life of the eMMC, and notify the customer in a timely manner when the service life is exhausted.
- Monitor bad blocks of the eMMC, and notify the user immediately if the number of bad blocks increases.

## 2. Program Usage Instructions

| Item | Description |
|---|---|
| **Process name** | `mmcinfo` |
| **Usage** | `./mmcinfo device [options]...` |
| **Description** | Place the `manuid.conf` file in the board's `/etc` directory. If the file is missing or does not contain the manuid for the corresponding eMMC manufacturer, the program will report an error. |
| **Startup method** | Boot-time autostart script check; scheduled task (each platform deploys its own scheduling service, e.g., a daily check at 2:00 a.m.) |

**Options:** `device [-y] [-debug] [-v]`

| Parameter | Meaning | Description |
|---|---|---|
| `device` | Mount node | Note: this is not the partition name, but the eMMC disk name, e.g., `/dev/mmcblk0`, `/dev/mmcblk2` |
| `[-y]` | Expected service life | Expected service life (default: 5 years) |
| `[-debug]` | -debug mode | This option saves the information shown in blue below |
| `[-v]` | Version number | Print the tool's version number |

## 3. Generated File

Health information is stored at `/var/mmc_guard/health.info`.

| File name | Description |
|---|---|
| `health.info` | `// Forlinx copyright information //`<br>Capacity (unit: MB)<br>Average erase count: `[ x / 3000 ]` (current x, maximum 3000)<br>Maximum erase count: `[ x / 3000 ]` (current x, maximum 3000)<br>Minimum erase count: `[ x / 3000 ]` (current x, maximum 3000)<br>Host total write volume (unit: GB)<br>Host total read volume (unit: GB)<br>Running bad-block count (unit: blocks)<br>Rewrite count (unit: times)<br>Power-on count (unit: times)<br>Write amplification<br>Disk write capability (unit: GB)<br>Host write volume in the last check interval: `xxx GB`<br>Check statistics: `[host over-write count / total checks]`<br>**Note:** The fields shown in blue are displayed only in debug mode. |

## 4. Warning Messages

Warnings are printed in red on the debug console.

**Lifespan Exceeded**

**Warning:** The eMMC exceeds its expected lifespan. Replace the eMMC.

![eMMC lifespan warning](images_emmc_health/01_lifespan_warning.png)

**Excessive Write Volume**

**Warning:** Host write volume during the previous check period exceeded the configured threshold. Continued usage may prevent the eMMC from reaching its expected lifespan.

![Host write volume warning](images_emmc_health/02_write_volume_warning.png)

Bad-block Growth

**Warning:** The eMMC bad-block count has increased. Check the integrity of the file system.

## 5. Example

The following example uses an 8 GB Longsys eMMC. After running `mmcinfo`, `health.info` contains output similar to the following:

![Example health information](images_emmc_health/03_example_health_info.png)

## 6. Health Check

The two most important indicators are the average erase count and bad-block count:

```text
Average erase count : [ 186 / 3000 ]   The average erase count must not exceed 3000.
Bad block count     : 0                The bad-block count must remain at 0.
```
