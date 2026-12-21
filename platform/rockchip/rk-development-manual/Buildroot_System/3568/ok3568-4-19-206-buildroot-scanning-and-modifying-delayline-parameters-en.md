# OK3568 4.19.206 Buildroot Scanning and Modifying Delayline Parameters

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Delayline Parameter Scanning and Modification

**Note: If a self-made carrier board is used and designed based on the schematic diagram provided by us (with only differences in hardware routing), when issues such as network port connectivity failure or frequent packet loss occur, you can try scanning and adjusting the relevant parameters to troubleshoot the problem.**

**Specific Steps:**

1. Node Confirmation

Taking RK3568 as an example, you can see the following nodes under the directory /sys/devices/platform/fe300000.ethernet:

2. Usage Instructions

Please note that if you are using an RTL8211E phy, you need to unplug the network cable before testing.

3. Scanning the Delayline Window

Scan for a window using the phy_lb_scan node, and you will obtain an intermediate coordinate. This scan should be performed using a gigabit speed of 1000.

echo 1000 > phy_lb_scan

Two parameters, tx_delay and rx_delay, will be outputted at the end.

4. Testing the Scanned Intermediate Values

Configure the scanned values to the rgmii_delayline node using commands, and then test whether TX/RX data transmission is normal under this configuration.

Conduct the test through the phy_lb node, and at least this test must pass.

echo (tx delayline) (rx delayline) > rgmii_delayline

cat rgmii_delayline

echo 1000 > phy_lb

After test pass, fill delayline into dts respectively: tx_delay = \<0x2e>; rx_delay = \<0x0f>; reburn the firmware, and then continue to test the ping or iperf performance test. In general, this step is enough.

<font style="color:#981A1A;">\&</font><font style="color:#000000;">gmac { </font>

<font style="color:#000000;">assigned</font><font style="color:#981A1A;">-</font><font style="color:#000000;">clocks </font><font style="color:#981A1A;">\= \<\&</font><font style="color:#000000;">cru SCLK_RMII_SRC</font><font style="color:#981A1A;">></font><font style="color:#000000;">; </font>

<font style="color:#000000;">assigned</font><font style="color:#981A1A;">-</font><font style="color:#000000;">clock</font><font style="color:#981A1A;">-</font><font style="color:#000000;">parents </font><font style="color:#981A1A;">\= \<\&</font><font style="color:#000000;">clkin_gmac</font><font style="color:#981A1A;">></font><font style="color:#000000;">; </font>

<font style="color:#000000;">clock_in_out </font><font style="color:#981A1A;">\= </font><font style="color:#AA1111;">"input"</font><font style="color:#000000;">; </font>

<font style="color:#000000;">phy</font><font style="color:#981A1A;">-</font><font style="color:#000000;">supply </font><font style="color:#981A1A;">\= \<\&</font><font style="color:#000000;">vcc_lan</font><font style="color:#981A1A;">></font><font style="color:#000000;">; </font>

<font style="color:#000000;">phy</font><font style="color:#981A1A;">-</font><font style="color:#000000;">mode </font><font style="color:#981A1A;">\= </font><font style="color:#AA1111;">"rgmii"</font><font style="color:#000000;">; </font>

<font style="color:#000000;">pinctrl</font><font style="color:#981A1A;">-</font><font style="color:#000000;">names </font><font style="color:#981A1A;">\= </font><font style="color:#AA1111;">"default"</font><font style="color:#000000;">; </font>

<font style="color:#000000;">pinctrl</font><font style="color:#981A1A;">-</font><font style="color:#116644;">0 </font><font style="color:#981A1A;">\= \<\&</font><font style="color:#000000;">rgmii_pins</font><font style="color:#981A1A;">></font><font style="color:#000000;">; </font>

<font style="color:#000000;">snps,reset</font><font style="color:#981A1A;">-</font><font style="color:#000000;">gpio </font><font style="color:#981A1A;">\= \<\&</font><font style="color:#000000;">gpio3 RK_PB7 GPIO_ACTIVE_LOW</font><font style="color:#981A1A;">></font><font style="color:#000000;">; </font>

<font style="color:#000000;">snps,reset</font><font style="color:#981A1A;">-</font><font style="color:#000000;">active</font><font style="color:#981A1A;">-</font><font style="color:#000000;">low; </font>

<font style="color:#000000;">snps,reset</font><font style="color:#981A1A;">-</font><font style="color:#000000;">delays</font><font style="color:#981A1A;">-</font><font style="color:#000000;">us </font><font style="color:#981A1A;">\= \<</font><font style="color:#116644;">0 10000 50000</font><font style="color:#981A1A;">></font><font style="color:#000000;">; </font>

<font style="color:#000000;">tx_delay </font><font style="color:#981A1A;">\= \<</font><font style="color:#116644;">0x2e</font><font style="color:#981A1A;">></font><font style="color:#000000;">; </font>

<font style="color:#000000;">rx_delay </font><font style="color:#981A1A;">\= \<</font><font style="color:#116644;">0x0f</font><font style="color:#981A1A;">></font><font style="color:#000000;">; </font>

<font style="color:#000000;">status </font><font style="color:#981A1A;">\= </font><font style="color:#AA1111;">"okay"</font><font style="color:#000000;">; </font>

<font style="color:#000000;">}; </font>
