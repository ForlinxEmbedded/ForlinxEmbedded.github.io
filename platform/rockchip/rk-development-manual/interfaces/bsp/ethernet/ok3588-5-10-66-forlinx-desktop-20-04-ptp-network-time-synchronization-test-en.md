# OK3588 5.10.66 Forlinx Desktop 20.04 PTP Network Time Synchronization Test

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/05/2025 | V1.0 | Initial release |

DISCLAIMER
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.
All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or consequential damages incurred by users during their use for any reason.
General
PTP (**Precision Time Protocol**) time synchronization requires at least **two devices**:

1. **Master Clock,** responsible for sending accurate time information. In a network, it is generally the device with the most accurate time, such as a device connected to GPS.
2. **Slave Clock:** Receives time information from the master clock. Adjusts its own system time based on this information to stay synchronized with the master clock.

  
View Changelog

| **Date**    | **Manual Version**    | **Updates**    |
| --- | --- | --- |
| May 24, 2025    | V1.0    | Filing    |


#### Operating System: Ubuntu 20.04 r5
#### Platform Used: OK3588-C
<x id="1"/>Reference Documentation
#### [04_OK1028-C Platform Function Test](https://forlinx-book.yuque.com/okypkp/ok1028a/le402a9volnr6mfu#YRjwY)
[Verifying PTP Synchronization via PPS Signal_ts2phc-CSDN Blog](https://blog.csdn.net/yanceylu/article/details/121865231?ops_request_misc=%257B%2522request%255Fid%2522%253A%2522fc45ba9dee23c3f555090c34d9108e1f%2522%252C%2522scm%2522%253A%252220140713.130102334.pc%255Fall.%2522%257D&request_id=fc45ba9dee23c3f555090c34d9108e1f&biz_id=0&utm_medium=distribute.pc_search_result.none-task-blog-2~all~first_rank_ecpm_v1~rank_v31_ecpm-8-121865231-null-null.142^v102^pc_search_res
ult_base1&utm_term=ptp%20pps&spm=1018.2226.3001.4187)

Appendix:
[gmac0_ppsclk.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2025/patch/45535139/1748073562775-2840f9b5-b988-437e-bc94-635d1cb6cc35.patch)

[Rockchip_Developer_Guide_GMAC_PTP1588_CN.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2025/pdf/45535139/1748075298020-fd3fd173-e9fd-490c-94a1-b99b7fcfdef9.pdf)

:::info
##### This article primarily introduces the PTP testing of the Ethernet GMAC interface on the Rockchip platform, demonstrating how to implement the GMAC 1588 PTP time synchronization test on the OK3588 and how to configure the PPS signal.
:::

# 1. PTP time synchronization test
1. Directly connect two OK3588 eth0s with an Ethernet cable and set them to the same subnet.
2. The PTP time synchronization tool needs to be installed.

```shell
sudo apt-get update
sudo apt-get install linuxptp
```

3. Refer to the following or the RK official document "Rockchip_Developer_Guide_GMAC_PTP1588_CN.pdf" to perform the time synchronization test.

## 1.1 Run ptp4l in the background:
The master clock is set to PTP master, and Device A executes

```shell
ptp4l -i eth0 -m -H &
```

Set the clock to PTP slave, Device B executes

```shell
ptp4l -i eth0 -m -H –s  &
```

Successful time synchronization can be seen from the message.

```shell
root@ok3588:/# ptp4l[2066.763]: selected /dev/ptp0 as PTP clock
ptp4l[2066.764]: port 1: INITIALIZING to LISTENING on INIT_COMPLETE
ptp4l[2066.765]: port 0: INITIALIZING to LISTENING on INIT_COMPLETE
ptp4l[2067.092]: port 1: new foreign master 52d4e1.fffe.f99a31-1
ptp4l[2071.092]: selected best master clock 52d4e1.fffe.f99a31
ptp4l[2071.093]: port 1: LISTENING to UNCALIBRATED on RS_SLAVE
ptp4l[2073.342]: master offset   82105516 s0 freq   -6696 path delay     20425
ptp4l[2074.342]: master offset   82098816 s1 freq  -13394 path delay     20425
ptp4l[2075.343]: master offset       6700 s2 freq   -6694 path delay     20425
ptp4l[2075.343]: port 1: UNCALIBRATED to SLAVE on MASTER_CLOCK_SELECTED
ptp4l[2076.343]: master offset       6740 s2 freq   -4644 path delay     20425
ptp4l[2077.343]: master offset       5725 s2 freq   -3637 path delay     19380
ptp4l[2078.343]: master offset       2235 s2 freq   -5410 path delay     19790
ptp4l[2079.344]: master offset       1180 s2 freq   -5794 path delay     19585
ptp4l[2080.344]: master offset        505 s2 freq   -6115 path delay     19380
ptp4l[2081.344]: master offset        -55 s2 freq   -6524 path delay     19380
```

# 2 PPS Signal
## 2.1 Device Tree Configuration for the PPS Signal Pin
If the customer needs a PPS signal in addition to PTP time synchronization, a PPS signal pin needs to be multiplexed.

1. Check pin multiplexing. By consulting the "FET3588_Pin Multiplexing Reference Table," it can be determined that gpio2_c4 can be multiplexed as a PPS signal.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3588-5-10-66-forlinx-desktop-20-04-ptp-network-time-synchronization-test-en/1748073644580_41e7465e_3096_4c90_a00b_9b6c75f8c8ab.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3588-5-10-66-forlinx-desktop-20-04-ptp-network-time-synchronization-test-en/1759127924170_8a9b03a0_c1cb_4f7b_a1e1_2db717e84753.png)

2. Directly refer to gmac0_ppsclk.patch to configure the pps signal of gmac0. Both development boards need to have the pps signal configured. Use the command below to confirm that the development board's PPS pin multiplexing was successful.

```shell
root@ok3588:~# cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins | grep pps
pin 84 (gpio2-20): fe1b0000.ethernet (GPIO UNCLAIMED) function gmac0 group gmac0-ppsclk 
```

## 2.2 Test Results
After the reuse is completed, re-flash the image and perform the PTP time synchronization operation again.

By default, the GMAC is in fixed pulse-per-second output mode, indicating a 1-second interval.

The frequency of the PPS output can be changed by setting the PPSCTRL0 field in the **MAC_PPS_Control** register. Therefore, in this mode, the PPS pulse output signal can be tested as long as the iomux is properly configured.

The default value of PPSCTRL is 0000, the PPS output is 1 pulse per second, and the pulse width is one clk_ptp_ref cycle.

The oscilloscope waveform after time synchronization is shown in the figure below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3588-5-10-66-forlinx-desktop-20-04-ptp-network-time-synchronization-test-en/1748073872511_c59882b0_76d4_464a_9662_8712f091b7b5.png)


# 3. Set PPS Signal Format
Requirement: The customer feedback pulse (as shown in the figure above) cannot be captured, and a waveform in the form of a level flip is desired.

## 3.1 Solutions
### 3.1.1 View register configuration.
In User Documentation\Original Manufacturer Documentation\Rockchip RK3588 TRM V1.0-Part1-20220309.pdf, locate the GMAC_MAC_PPS_Control register.
It can be seen that the default value of this register is 0x00000000. Its offset address is 0x0B70.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3588-5-10-66-forlinx-desktop-20-04-ptp-network-time-synchronization-test-en/1748074080690_b2e490ad_eebd_49e6_818c_8759bbacd077.png)

Its base address is 0xFE1B0000,

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3588-5-10-66-forlinx-desktop-20-04-ptp-network-time-synchronization-test-en/1748074121384_13dc8521_132d_46fe_a723_aba2dd52ee7b.png)

:::color2
So the address of this register is 0xFE1B0B70.

:::

According to the register description, it can be seen that the [4] bit of the register defaults to 0, i.e., fixed mode (the pulse waveform shown in the figure above).

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3588-5-10-66-forlinx-desktop-20-04-ptp-network-time-synchronization-test-en/1748074122879_a70e33eb_d816_4fbe_8e0f_e08d54536c98.png)

The [3:0] bits default to 0000, which means one pulse is output per second.

If the [3:0] bits are changed to 0001, there will be **one rising edge + one falling edge** per second, i.e., **one complete high-low flip**.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3588-5-10-66-forlinx-desktop-20-04-ptp-network-time-synchronization-test-en/1748074178949_6c2948b2_81f6_4c33_ae63_0d44b4044fed.png)

### 3.1.2 Modifying Register Configuration
<x id="1"/>Reference Documentation
[Method for RK3588 to Operate Registers via IO Commands - CSDN Blog](https://blog.csdn.net/weixin_43245753/article/details/126879997?ops_request_misc=%257B%2522request%255Fid%2522%253A%252224cf492b3484d6fa7a3e16fc52551069%2522%252C%2522scm%2522%253A%252220140713.130102334..%2522%257D&request_id=24cf492b3484d6fa7a3e16fc52551069&biz_id=0&utm_medium=distribute.pc_search_result.none-task-blog-2~all~sobaiduend~default-1-126879997-null-null.142%5Ev102%5Epc_search_result_base3&utm_
term=3588%20%E5%AF%84%E5%AD%98%E5%99%A8&spm=1018.2226.3001.4187)

[RK3588 Pin Register Viewer (Ubuntu) - Powered by Discuz!](http://bbs.witech.com.cn/portal.php?mod=view&aid=1506)

#### Application Source Code Path:
sdk path/OK3588-linux-source/external/rktoolkit/io.c
Place the source code in the root directory and execute it.

```shell
gcc -o aa io.c
```

1. Compile the executable file aa. Through this executable file aa, read the value of the register and find that it is consistent with the trm manual.

```shell
root@ok3588:/# ./aa -4 -r 0xfe1b0b70
fe1b0b70: 00000000
```

2. Write to the register after executing the ptp4l time synchronization command

```shell
root@ok3588:/# ./aa -4 -w 0xfe1b0b70 0x00000001
```

3. Test results can be seen

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3588-5-10-66-forlinx-desktop-20-04-ptp-network-time-synchronization-test-en/1748074285240_727a14a3_4af5_4066_a52b_df7d70ce463b.png)
