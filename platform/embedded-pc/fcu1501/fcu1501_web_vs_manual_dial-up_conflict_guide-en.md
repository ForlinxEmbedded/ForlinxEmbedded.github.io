# Web vs Manual Dial-up Conflict Guide

No additional prose is provided for this section in the source document.

## Ubuntu (Forlinx)

**1. Manual dial-up succeeds and provides an external IP address**

```bash
root@FCU1501:/web/shell# quectelCM &
[1] 476
root@FCU1501:/web/shell# [10-09_17:29:19:650] QConnectManager_Linux_V1.6.7
[10-09_17:29:19:655] Find /sys/bus/usb/devices/2-1.1 idVendor=0x2c7c idProduct=0x6002, bus=0x002, dev=0x006
[10-09_17:29:19:656] Auto find qmichannel = /dev/ttyUSB1
[10-09_17:29:19:656] Auto find usbnet_adapter = usb0
[10-09_17:29:19:657] Modem works in ECM_RNDIS_NCM mode
[10-09_17:29:21:678] atc_fd = 7
[10-09_17:29:22:704] AT> AT+CPIN?
[10-09_17:29:22:704] AT< +CPIN: READY
[10-09_17:29:22:725] AT> AT+CGACT?
[10-09_17:29:22:725] AT< +CGACT: 1,1
```

**2. Manual dial-up succeeds, but the web page does not refresh**

If manual dial-up succeeds but the web interface does not display the connection status, the manual dial-up process and the daemon may be competing for control of the modem.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_vs_manual_dial-up_conflict_guide-en/1795425875452_23acb609_3123_43d7_8f5f_23d70ed19923.png)

**3. Stop manual dial-up, then try dialing from the web page**

After terminating the manual dial-up process, the web dial-up operation may fail and display an error:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_vs_manual_dial-up_conflict_guide-en/1795425876187_3f7df12f_9bb0_4d08_9983_cfa8cfb0f9bb.png)

**4. The daemon cannot report status**

The error may indicate that the daemon cannot report status even though no log file is present in the expected directory.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_vs_manual_dial-up_conflict_guide-en/1795425875741_ab296809_baab_48a6_98ae_4e7d4e8f0e2d.png)

```bash
root@FCU1501:/# cd /
root@FCU1501:/# find / -name "err_msg.txt"
root@FCU1501:/# find / -name "*err_msg*"
```

## Wired Ethernet Routing Issue

When the FCU1501 is connected through ETH0 or ETH1 and is accessed by SSH, the route may be changed to the Ethernet LAN route. This can prevent a successful 4G dial-up from reaching the Internet because the route points traffic to the wrong gateway.

Use a test command to verify whether the PCIe interface contains an accelerator card:

```bash
rknn3_transfer_proxy devices
```

The command reports whether an RK182X-class accelerator card is available on the PCIe interface.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_vs_manual_dial-up_conflict_guide-en/1795425875596_a30743e4_cb26_4bc1_b9db_5bf58ee4e560.png)

Copy the RK182X software package from the `2-RK182X SDK` directory to the board, for example with FTP or SFTP. Create a dedicated working directory:

```bash
mkdir -p /home/rknn3_installer
```

Change the installer package permissions:

```bash
chmod +x rknn3_rk182x_m2_v1.1.0_installer_arm64.tgz
```

Run the installation as `root`:

```bash
cp rknn3_rk182x_m2_v1.1.0_installer_arm64.tgz /tmp/installer.tgz
cd /tmp
tar xzf installer.tgz
./install.sh
```

After installation, reboot the device:

```bash
reboot
```

After reboot, verify that the hardware and API versions report `1.1.0`. This enables subsequent deployment of supported large models.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_vs_manual_dial-up_conflict_guide-en/1795425875419_57b8b010_0fff_4b5c_9d7f_b8f25535cd63.png)
![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_vs_manual_dial-up_conflict_guide-en/1795425875725_01e5eb6f_7d4e_4fa8_bc63_2a7e610dceb2.png)
