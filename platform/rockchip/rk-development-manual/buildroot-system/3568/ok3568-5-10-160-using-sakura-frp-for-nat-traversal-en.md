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

![NAT traversal overview](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788511320465_a592499b_60c7_4e4c_9731_15446b84d18a.png)

## 2. Configuration
1. Go to the [Sakura Frp website](https://www.natfrp.com/user/), register an account, and complete real-name authentication to obtain two free tunnels.

   ![Registration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505710249_bb540e5e_9980_4b64_84d3_191d4abedad4.png)

2. Create and start a tunnel.

   ![Start a tunnel](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505710354_81054787_b415_45aa_a435_bb3604646c25.png)

3. Select a server close to your location and the board. This example uses the Tianjin server.

   ![Select a server](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505710436_6cb43a97_e389_4804_a7d1_fde3fec8134f.png)

4. Configure the tunnel as needed. This example uses SSH and selects `22 SSH/SFTP`.

   ![Tunnel configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505710514_79889ad1_d317_4762_8622_ab2c41594e89.png)

5. Save the configuration file.

   ![Saved configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505710593_e03a727d_d123_462f_b958_f54be7c24726.png)
   ![Configuration details](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505710668_c253add2_4301_4fdf_af8e_acb841dc516d.png)

6. Download the client. A pre-downloaded copy is included in the attachment.

   ![Download the client](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505710765_652b27cf_8410_44f9_ae16_91c0586edd0d.png)
   ![Client files](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505710841_1079d2dd_af09_4c99_8f63_e77d62d97c83.png)
   ![Client selection](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505710917_7782aff4_b51e_421a_bde4_3d8a35408324.png)

7. Copy these files to the Linux 5.10.160 filesystem on the board and grant execute permission.

   ![Copy files to the board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505710994_6f5539b5_2b50_40d2_b105_96844949dde0.png)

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

   ![Tunnel started](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505711108_7bb04ef0_b38a_44ec_813d_2f8b5f915a75.png)

   Record the generated IP address.

   > If the board can access the external network but reports a network connection error, try a server in another region.

## 3. Verification
On a device with Internet access, use SSH to log in to the IP address and port displayed after running `/root/frpc -f <token>`.

![SSH login](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505711213_5ba805b1_7238_4b57_bcbc_83cf6070038e.png)

Other local network operations, such as throughput testing, can also be attempted; only the port needs to be changed. Note that the measured speed is limited by the Sakura Frp server and does not reflect the real maximum rate.

![Throughput test 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505711383_3568559d_adf0_4576_acb4_3c85121d49f9.png)
![Throughput test 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505711521_e16cdf2a_df93_4c53_a19f_3f8ad33b5313.png)
![Throughput test 3](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-using-sakura-frp-for-nat-traversal-en/1788505711602_7a9af177_dbf8_4aaa_818f_864d948fcf01.png)
