# OK3576 6.1.75 Buildroot FTP Login to the Development Board Issue

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |

## Problem Description
After the development board is configured with an IP address, an FTP client on the PC can connect to the board only anonymously, and cannot see the directories inside the board.

![FTP anonymous login](https://cdn.nlark.com/yuque/0/2024/png/45444988/1733815911714-168a17c0-8224-4d53-9991-73fa9706b56b.png)![Empty FTP directory](https://cdn.nlark.com/yuque/0/2024/png/45444988/1733815911807-3210833b-3894-4a6b-97ec-a0a813bcbf0a.png)

As shown above, after only the IP address is configured, FTP allows anonymous login only, and the directory is empty after login.

## Solution
1. Open the `/etc/vsftpd.conf` file and enable the two options that are disabled by default.

   ![vsftpd.conf options](https://cdn.nlark.com/yuque/0/2024/png/45444988/1733815911893-42921d79-c245-47b2-8a4b-869e638539c5.png)

2. Set a password for the `root` user: `passwd root`.

   ![Setting the root password](https://cdn.nlark.com/yuque/0/2024/png/45444988/1733815912063-363c42d4-2c7b-40c0-a81c-67952c6fee4c.png)

3. Reboot the development board.

4. Select normal login in the FTP client.

   ![Normal FTP login](https://cdn.nlark.com/yuque/0/2024/png/45444988/1733815912162-1a4d5aff-fb4e-43eb-89ae-9bf84096fab2.png)

5. The directories on the development board are now visible.

   ![Visible directories](https://cdn.nlark.com/yuque/0/2024/png/45444988/1733815912247-ac886778-efb0-4e70-8a6b-c438ab728b51.png)

6. Test file transfer.

   ![File transfer test](https://cdn.nlark.com/yuque/0/2024/png/45444988/1733815912348-ed15e0dc-eb40-452d-89e0-1b78dc58a4ba.png)
