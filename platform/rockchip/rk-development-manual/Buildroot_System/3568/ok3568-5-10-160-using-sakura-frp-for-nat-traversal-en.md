# OK3568 5.10.160 Using Sakura Frp for NAT Traversal

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial release |

## 1. Overview
This document describes how to use Sakura Frp for NAT traversal on the OK3568-C platform running Linux 5.10.160. The reference material version is `OK3568-C&OK3568J-C&OK3568J-C21_Linux5.10.160_User Manual_R4`. Other platforms can use this guide as a reference, but differences between platforms require corresponding changes.

NAT traversal exposes the board's IP address to the public network so that devices on the external network can access the board, for example through SSH. For background information, see [https://doc.natfrp.com/basics.html](https://doc.natfrp.com/basics.html).

> Exposing an IP address to the public network carries security risks. Take appropriate precautions.

![NAT traversal overview](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788511320465-a592499b-60c7-4e4c-9731-15446b84d18a.png)

## 2. Configuration
1. Go to the [Sakura Frp website](https://www.natfrp.com/user/), register an account, and complete real-name authentication to obtain two free tunnels.

   ![Registration](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505710249-bb540e5e-9980-4b64-84d3-191d4abedad4.png)

2. Create and start a tunnel.

   ![Start a tunnel](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505710354-81054787-b415-45aa-a435-bb3604646c25.png)

3. Select a server close to your location and the board. This example uses the Tianjin server.

   ![Select a server](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505710436-6cb43a97-e389-4804-a7d1-fde3fec8134f.png)

4. Configure the tunnel as needed. This example uses SSH and selects `22 SSH/SFTP`.

   ![Tunnel configuration](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505710514-79889ad1-d317-4762-8622-ab2c41594e89.png)

5. Save the configuration file.

   ![Saved configuration](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505710593-e03a727d-d123-462f-b958-f54be7c24726.png)
   ![Configuration details](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505710668-c253add2-4301-4fdf-af8e-acb841dc516d.png)

6. Download the client. A pre-downloaded copy is included in the attachment.

   ![Download the client](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505710765-652b27cf-8410-44f9-ae16-91c0586edd0d.png)
   ![Client files](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505710841-1079d2dd-af09-4c99-8f63-e77d62d97c83.png)
   ![Client selection](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505710917-7782aff4-b51e-421a-bde4-3d8a35408324.png)

7. Copy these files to the Linux 5.10.160 filesystem on the board and grant execute permission.

   ![Copy files to the board](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505710994-6f5539b5-2b50-40d2-b105-96844949dde0.png)

8. Configure network access on the board:

   ```bash
   cat > /etc/nsswitch.conf <<'EOF'
   hosts: files dns
   networks: files
   EOF

   cat > /etc/resolv.conf <<'EOF'
   nameserver 114.114.114.114
   nameserver 223.5.5.5
   options timeout:2 attempts:3
   EOF

   echo "60.26.220.79 frp-act.com" >> /etc/hosts
   ```

9. Start the tunnel with the saved configuration file:

   ```text
   /root/frpc -f <your-configuration-token>
   ```

   ![Tunnel started](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505711108-7bb04ef0-b38a-44ec-813d-2f8b5f915a75.png)

   Record the generated IP address.

   > If the board can access the external network but reports a network connection error, try a server in another region.

## 3. Verification
On a device with Internet access, use SSH to log in to the IP address and port displayed after running `/root/frpc -f <token>`.

![SSH login](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505711213-5ba805b1-7238-4b57-bcbc-83cf6070038e.png)

Other local network operations, such as throughput testing, can also be attempted; only the port needs to be changed. Note that the measured speed is limited by the Sakura Frp server and does not reflect the real maximum rate.

![Throughput test 1](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505711383-3568559d-adf0-4576-acb4-3c85121d49f9.png)
![Throughput test 2](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505711521-e16cdf2a-df93-4c53-a19f-3f8ad33b5313.png)
![Throughput test 3](https://cdn.nlark.com/yuque/0/2026/png/49293577/1788505711602-7a9af177-dbf8-4aaa-818f-864d948fcf01.png)
