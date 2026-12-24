# Initial Troubleshooting for Ethernet Issues on the RK Platform (Interface Adaptation)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/10/2024 | V1.0 | Initial release |


## Overview

This document collects common issues encountered when debugging a network PHY, for reference in customer projects.

The normal startup flow for a GMAC PHY interface is summarized below. Follow these checks step by step to isolate an issue:

1. The boot log shows GMAC-related errors → see Sections 1 and 2.
2. `ifconfig` does not list the corresponding `ethx` interface → see Sections 1 and 2.
3. Connecting or disconnecting the Ethernet cable prints a message similar to `link is up/down` on the serial console → if no such message appears, see Section 4.
4. Once the above checks pass:
   - **a.** Set a static IP. If connected directly to a PC, disable all PC firewalls, set a static IP, and ping an IP in the same subnet to verify functionality.
   - **b.** Connect to a router so that the IP is obtained automatically, then ping `baidu.com` to verify functionality. If neither test succeeds, see Section 3.
5. If all of the above work but packets are lost or the `iperf` result is unacceptable, see Section 4.
6. **If you are debugging a switch (RTL836x)** and all earlier sections pass, see Section 8.

## 1. Ethernet Initialization Fails

The boot log prints `No PHY found` or `Cannot attach to PHY`.

1. Check whether the MDC/MDIO IOMUX register values are correct.
2. Check whether the PHY power supply is normal.
3. Check whether the Reset IO is configured correctly. Use an oscilloscope to verify that the reset pin is asserted after power-on. The reset IO must be connected to the SoC's 3.3 V IO domain.
4. Check whether the Reset IO timing meets the PHY datasheet requirements; timing requirements differ between PHYs.
5. Check the MDIO/MDC waveforms. The MDC clock frequency must be below 2.5 MHz.

If the log contains a message similar to:

```text
MDIO device at address 1 is missing.
```text
this indicates a mismatch between the PHY hardware address and the software configuration. Change the address to the general broadcast address `0`. Another cause is that the PHY RESET pin requires 3.3 V; configuring it as 1.8 V also triggers this error. Typical device tree configuration:

```text
&mdio0 {
  rgmii_phy0: phy@0 {
    compatible = "ethernet-phy-ieee802.3-c22";
    // Set the broadcast address to 0x0
    reg = <0x0>;
  };
};
```text
## 2. DMA Initialization Failed (Clock Error)

```text
rk_gmac-dwmac fe1c0000.ethernet: Failed to reset the dma
rk_gmac-dwmac fe1c0000.ethernet eth0: stmmac_hw_setup: DMA engine initialization failed
rk_gmac-dwmac fe1c0000.ethernet eth0: stmmac_open: Hw setup failed
```text
On the hardware side, first measure whether the clock pin has a clock signal and whether its frequency and amplitude are normal. Check the following in particular:

### 2.1 Incorrect IOMUX

Check whether the clock pin IO multiplexing is correct:

```text
find / -name pinmux-pins
cat pinmux-pins
```text
### 2.2 Clock Direction or Configuration Does Not Match the Hardware

Adjust the device tree according to [Rockchip_Developer_Guide_Linux_GMAC_Mode_Configuration_CN.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2024/pdf/45447432/1730362029590-84daed75-be6a-4b7b-8b58-be4367137fa3.pdf).

### 2.3 Check the Clock Tree and CRU Registers

Verify the clock frequency and whether the clock is enabled:

![Clock tree and CRU register inspection](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/initial-troubleshooting-for-ethernet-issues-on-the-rk-platform-en/1756540899018_ca1ab128_7cc4_4a00_b8b3_5cdb4cef07a5.png)

For example, for RGMII, first verify the 25 MHz clock, then check whether both TXCLK and RXCLK are 125 MHz. If only TXCLK is present, check whether the PHY is operating normally.

```text
busybox find / -name clk_summary
cat clk_summary
```text
### 2.4 Clock Direction for a 100 Mbps PHY

If the hardware configures the PHY clock as `input`, the GMAC clock in the SoC device tree must be configured as `output` (recommended), and vice versa.

![PHY clock direction configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/initial-troubleshooting-for-ethernet-issues-on-the-rk-platform-en/1730356504138_e6b67513_887e_47ca_922b_5cf6314a00a8.png)

### 2.5 Networking Works After a Cold Power-On but Fails After `reboot`

The PHY reset pin is affected by a hardware pull-up or a 1.8 V / 3.3 V level mismatch.

## 3. Network Is Not Reachable

This section covers the case where **`ifconfig ethx up` succeeds but the network still cannot be pinged**. There are many possible causes; follow the steps below to find which link in the chain is failing. Even if the PHY schematic is identical to a working board, perform these tests, **because the behavior depends on PCB routing and generally cannot be diagnosed from software alone.**

### 3.1 Using a Gigabit PHY

#### 3.1.1 Check for Ferrite Beads and Resistors

Inspect the schematic and **confirm whether TXCLK and RXCLK have ferrite beads in series. If the product must pass EMI testing, the hardware reserves space for ferrite beads.** If beads have already been populated, ask the hardware team to remove them and check whether 100 Mbps works.

**The same applies to TX/RX delay resistors: remove them first so that software can tune the delay. Some PHYs do not even support TX delay; forcing a resistor onto such a design will naturally prevent even 100 Mbps from working.**

First confirm that 100 Mbps works. If 100 Mbps fails as well, check IO multiplexing, power domains, and the PHY peripheral hardware. To force 100 Mbps:

```text
ethtool -s eth0 autoneg off speed 100 duplex full
```text
Or add the following to the GMAC node in the device tree:

```text
max-speed = <100>;
```text
Use the `iperf3` test described in Section 5. If that still fails, continue debugging the delay settings.

#### 3.1.2 100 Mbps Works but Gigabit Does Not

**TX/RX delay issue: run the loopback scan as described below.**

```text
# Configure an IP before running the loopback scan, otherwise the kernel may crash
ifconfig eth0 172.20.2.105; route add default gw 172.20.2.254 dev eth0
echo 1000 > /sys/devices/platform/fe2a0000.ethernet/phy_lb_scan
```text
If the loopback scan finds nothing, switch to the 5.10 kernel and scan again. If the 5.10 kernel also finds nothing, you must validate by modifying the hardware and reflashing. On the 4.19 kernel, even with the same PHY and SoM, changing the carrier board can cause the scan to find nothing. **If the PHY is an RTL8211, unplug the Ethernet cable before running the loopback scan.**

**Worst case: some special PHYs or switches cannot automatically scan the loopback, so the delay must be tuned manually.**

```text
# Try all of the following delay value pairs; they are usually not difficult to tune
tx_delay rx_delay
0x0         0x10
0x0         0x20
0x10        0x0
0x10        0x10
0x10        0x20
0x20        0x0
0x20        0x10
0x20        0x20
0x25        0x25

# If none of the above works, fine-tune manually as follows
# Typical range: 0x0-0x60. Start with steps of 5 or 10, then refine in steps of 2
# RK356x: io -4 0xfdc60380, bit[15:8]: rx delayline, bit[7:0]: tx delayline
# Read register:  io -4 0x<register_address>
# Write register: io -4 0x<register_address> 0x<value> // the upper 16 bits enable the lower 16 bits, e.g.
# io -4 0x<register_address> 0xffff<Value>
# The upper line corresponds to TX delay and the lower line to RX delay, independently
# When tuning delay values manually, shorten the uplink/downlink iperf test duration (e.g. 5 s) for faster iteration
```text
If RXDLY is hard-wired high, `rx_delay` is determined by hardware. Change `phy-mode` in the device tree to `"rgmii-rxid"` and comment out `rx_delay`:

![RXDLY hardware pull-up and rgmii-rxid mode](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/initial-troubleshooting-for-ethernet-issues-on-the-rk-platform-en/1730356504219_480ceb46_7625_4052_b033_c09c7db72b8f.png)

```text
&gmac0 {
    phy-mode = "rgmii-rxid";
    clock_in_out = "output";

    snps,reset-gpio = <&gpio3 RK_PA4 GPIO_ACTIVE_LOW>;
    snps,reset-active-low;
    /* Reset time is 20ms, 100ms for rtl8211f */
    snps,reset-delays-us = <0 20000 100000>;

    assigned-clocks = <&cru SCLK_GMAC0_RX_TX>, <&cru SCLK_GMAC0>, <&cru CLK_MAC0_OUT>;
    assigned-clock-parents = <&cru SCLK_GMAC0_RGMII_SPEED>;
    assigned-clock-rates = <0>, <125000000>, <25000000>;

    pinctrl-names = "default";
    pinctrl-0 = <&gmac0_miim
             &gmac0_tx_bus2
             &gmac0_rx_bus2
             &gmac0_rgmii_clk
             &gmac0_rgmii_bus
             &eth0_pins>;

    tx_delay = <0x24>;
/*  rx_delay = <0x00>; */

    phy-handle = <&rgmii_phy0>;
    status = "okay";
};
```text
#### 3.1.3 Android Version

If the system has dual Ethernet interfaces and runs Android, the issue may be related to dual-Ethernet coexistence. Send the corresponding log and your requirements to your Forlinx FAE.

#### 3.1.4 Even 100 Mbps Fails

1. Check whether the 25 MHz and 50 MHz clocks are output normally and whether their amplitude is correct.
2. Check whether IOMUX and power domain settings are correct.
3. Typically, if the hardware PHY is configured as `input`, the SoC GMAC should be configured as `output`, and vice versa.

## 4. Auto-Negotiation Fails or No Link Is Established

1. Check IO multiplexing. Compare every GMAC pin against the pins selected in the hardware design.

```text
find / -name pinmux-pins
cat pinmux-pins
```text
2. Read the `phy_registers` repeatedly to see whether the values are valid. If the read returns all `0xffff` or all `0`, there may be a hardware signal problem. Use an oscilloscope to inspect the waveform.

```text
find / -name phy registers
```text
Once you have the path, enter a loop-read command on the serial console to test the MDIO/MDC waveforms:

```text
while true
do
cat /sys/devices/platform/fe300000.ethernet/mdio bus/stmmac-0/stmmac-0:01/phy registers
done
```text
If all registers read as `0`, increase the delay in `snps,reset-delays-us`. The PHY internal state machine may not be ready when MDIO access begins, causing register reads and writes to fail:

```text
snps,reset-delays-us = <0 20000 300000>;
```text
3. Check whether the PHY registers can still be read when the fault occurs (with and without the cable connected). If they can be read, plug and unplug the cable and check whether the auto-negotiation flag (register 1, bit 5) and the link status bit (bit 2) change:

```text
busybox find / -name phy_registers
cat phy_registers
```text
4. If the PHY ID in the registers is correct, MDIO communication is working. The remaining problem is that auto-negotiation has not completed. Auto-negotiation is performed between the PHY and the peer device; the SoC only reads the negotiation status. Check whether the PHY itself is working properly: power, reset, crystal, and whether the MDI pair to the RJ45 is reversed (+/- swapped). Measure the MDI signal with an oscilloscope both with and without the cable connected and compare against a working board; a healthy PHY emits link pulses.

5. If link speed is being reduced by the PHY, check MDI-related signal issues such as capacitors on the PHY MDI lines, ESD junction capacitance, or an overly long cable.

6. If `ethtool` reports `Link detected: no` and `phy_registers` shows register `0x00` as `0`, check `cat /proc/interrupts` for an interrupt storm. In the example below, IRQ 149 has already fired more than 100,000 times:

```text
root@ok3588:~# cat /proc/interrupts | grep rtl
149:     100001          0          0          0          0          0          0          0  rockchip_gpio_irq  10 Level     rtl8365mb
161:          1          0          0          0          0          0          0          0  rockchip_gpio_irq  13 Level     rtl8365mb
```text
This indicates that the interrupt polarity is reversed, causing abnormal PHY initialization:

```text
@@ -707,7 +707,7 @@ switch0: switch0@29 {
                        switch_intc0: interrupt-controller {
                                /* GPIO 15 provides the interrupt */
                                interrupt-parent = <&gpio0>;
-                               interrupts = <RK_PB3 IRQ_TYPE_LEVEL_HIGH>;
+                               interrupts = <RK_PB2 IRQ_TYPE_LEVEL_LOW>;
                                interrupt-controller;
                                #address-cells = <0>;
                                #interrupt-cells = <1>;
@@ -803,7 +803,7 @@ switch1: switch1@29 {
                        switch_intc1: interrupt-controller {
                                /* GPIO 15 provides the interrupt */
                                interrupt-parent = <&gpio1>;
-                               interrupts = <RK_PB5 IRQ_TYPE_LEVEL_HIGH>;
+                               interrupts = <RK_PB5 IRQ_TYPE_LEVEL_LOW>;
```text
## 5. Packet Loss or Insufficient Throughput

Reference throughput: 100 Mbps → 90 Mbps or higher; 1000 Mbps → 900 Mbps or higher.

### 5.1 Direct Connection Between PC and Development Board Ethernet Ports

`iperf3` commands:

```text
# On the PC (IP: 192.20.2.5), disable all firewalls
iperf3 -s
# On the ARM board, uplink test
iperf3 -c 192.20.2.5
# On the ARM board, downlink test
iperf3 -c 192.20.2.5 -R
```text
### 5.2 PC and Development Board Connected to the Same LAN

```text
# On the PC (IP: 192.20.2.5), disable all firewalls, gateway 192.20.2.254
iperf3 -s
# On the ARM board, uplink test
ifconfig eth0 192.20.2.105; route add default gw 192.20.2.254 dev eth0
echo "nameserver 114.114.114.114" > /etc/resolv.conf
iperf3 -c 192.20.2.5
# On the ARM board, downlink test
iperf3 -c 192.20.2.5 -R
```text
**Do not use a USB-to-Ethernet adapter during testing, as it may limit bandwidth. The typical issue is that throughput plateaus at a fixed rate and never reaches 1 Gbps.**

If uplink or downlink throughput is below the reference, try the following:

#### 5.2.1 Gigabit Throughput Below Target

Run the loopback scan and update the latest `tx_delay`/`rx_delay` values in the device tree, then retest. Pay attention to the PHY's TX/RX delay configuration:

For RK3588, the SoC MAC RX delay is disabled by default, represented by `rgmii-rxid` mode in the device tree. In this case, the PHY hardware must enable RX-DELAY and disable TX-DELAY.

On most other platforms, the PHY TX/RX delays are disabled and controlled by the SoC, represented by `rgmii` mode in the device tree.

See `Rockchip_Developer_Guide_Linux_GMAC_Mode_Configuration_CN.pdf` for details.

#### 5.2.2 Even 100 Mbps Throughput Is Below Target

Update the code to the latest version or validate with the native Rockchip SDK, and send the schematic to your FAE to check routing, signals, and power-domain matching.

### 5.3 Additional Optimization: Lock CPU Frequency and Move Interrupts

#### 5.3.1 Lock the Performance Governor

```text
echo performance > /sys/devices/platform/dmc/devfreq/dmc/governor
echo performance > /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
```text
#### 5.3.2 Bind the Ethernet Interrupt to Another CPU Core

Find the interrupt for `ethx` and move it from the default CPU0 to another core. On big.LITTLE SoCs such as RK3588, moving it to a big core gives better results. For example, to move the `eth0` interrupt 234 to CPU3 (hex mask: CPU0 = 01, CPU1 = 02, CPU2 = 04, CPU3 = 08, CPU4 = 10, CPU5 = 20, CPU6 = 40, CPU7 = 80):

```text
echo 8 > /proc/irq/234/smp_affinity
# Check the interrupt number; after changing affinity, cat /proc/interrupts to confirm the count moves
cat /proc/interrupts
```text
#### 5.3.3 Distribute RX/TX Queues Across Multiple CPU Cores

```text
echo f > /sys/class/net/eth0/queues/rx-0/rps_cpus
echo f > /sys/class/net/eth0/queues/tx-0/xps_cpus
```text
#### 5.3.4 Increase Protocol Buffers for Low UDP Throughput

```text
echo 1048576 > /proc/sys/net/core/wmem_max
echo 1048576 > /proc/sys/net/core/rmem_max
echo "4096 1048576 1048576" > /proc/sys/net/ipv4/tcp_rmem
echo "4096 1048576 1048576" > /proc/sys/net/ipv4/tcp_wmem
echo 4193104 > /proc/sys/net/ipv4/tcp_limit_output_bytes
echo 1048576 > /proc/sys/net/ipv4/udp_rmem_min
echo 1048576 > /proc/sys/net/ipv4/udp_wmem_min
sysctl -w net.core.rmem_max=2048000
sysctl -w net.core.wmem_max=2048000
sysctl -w net.core.rmem_default=2048000
sysctl -w net.core.wmem_default=2048000
```text
#### 5.3.5 Disable Hardware Checksum When TCP TX Fails but UDP Works

```text
# Disable hardware checksum offload
ethtool --offload eth0 rx off tx off
# Check hardware offload status
ethtool --show-offload eth0
```text
## 6. Serial Console Continuously Prints Link Up / Link Down

Repeated `Link up`/`Link down` messages usually mean the PHY is receiving invalid data. One way to isolate software interference is to disconnect MDC/MDIO from the SoC and connect it directly to a PC, then check whether the PC sees the same issue. If not, focus on the hardware. First check whether TXN/P and RXN/P carry a valid link waveform.

1. In EEE mode → apply the EEE patch for the corresponding PHY model.
2. An incorrect clock supplied to the PHY also causes this issue → configure `output` mode so the SoC outputs the clock.
3. Check for a poor connection; try a different Ethernet cable (a bad RJ45 crimp).
4. Read `phy_registers` in a loop to check whether the reads are valid. Values such as `0xffff` indicate a hardware signal issue.

```text
find / -name phy registers
# Compare registers when the fault occurs (with/without cable, or during down/up)
cat phy_registers
# If readable, plug and unplug the cable and check whether the auto-negotiation flag
# (register 1, bit 5) and the link status bit (bit 2) change
```text
Once you have the path, run a loop-read command to test the MDIO/MDC waveforms:

```text
while true
do
cat /sys/devices/platform/fe300000.ethernet/mdio bus/stmmac-0/stmmac-0:01/phy registers
done
```text
## 7. No Data Transfer

### 7.1 TX

#### 7.1.1 Common TX Packet Loss

Run `ifconfig -a` and check whether `TX packets` for `eth0` keeps increasing. If it stays at 0, the cable may not have linked. The `carrier` field indicates link status: `1` means link up, `0` means link down.

```text
console:/ # cat /sys/devices/platform/ff550000.ethernet/net/eth0/carrier
1
```text
```text
eth0      Link encap:Ethernet  HWaddr 16:21:8d:d9:67:0b  Driver rk_gmac-dwmac
          inet6 addr: fe80::c43d:3e5d:533:b7ea/64 Scope: Link
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:19 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:0 TX bytes:2848
          Interrupt:45
```text
If `TX packets` keeps increasing, the GMAC is transmitting data.

Connect the board and a PC to the same LAN, ping the PC from the board, and capture packets on the PC with a tool such as Wireshark. If packets from the board are captured, the TX path is working. If not, determine where along the TX chain the failure occurs by measuring the GMAC TX Clock and TX Data waveforms to isolate whether the MAC or the PHY is at fault. For the MAC, check:

**1. TX Clock / TX Data IOMUX**

**2. Whether the TXC clock is correct**

**3. Whether the Tx Delayline is configured correctly in RGMII mode**

On the PHY side, check the PHY TXN/P signals to confirm whether the PHY is emitting data. Configuration differs between PHY models; consult the corresponding datasheet.

#### 7.1.2 TX queue0 Timeout

This usually means the TX path cannot transmit because the controller is abnormal. Possible causes:

**1. Clock problem — check the clock configuration (see Section 2).**

**2. PHY timing problem — an incorrect PHY reset timing results in an incorrect clock from the PHY.**

**3. PHY hardware problem — collision detection prevents data from being sent.**

**4. Logic voltage is too low.**

### 7.2 RX

Once the above checks rule out a TX problem, focus on RX. Connect the Ethernet cable and check with `ifconfig -a` whether `RX packets` for `eth0` keeps increasing. If it stays at 0, the GMAC is not receiving data:

```text
eth0      Link encap:Ethernet  HWaddr 16:21:8d:d9:67:0b  Driver rk_gmac-dwmac
          inet6 addr: fe80::c43d:3e5d:533:b7ea/64 Scope: Link
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:341 errors:0 dropped:0 overruns:0 frame:0
          TX packets:26 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:48928 TX bytes:3741
          Interrupt:355
```text
Similarly, check the PHY RXN/P signals and the GMAC RX Clock / RX Data waveforms to isolate whether the MAC or the PHY is at fault. For the MAC, check:

**1. RX Clock / RX Data IOMUX**

**2. Whether the RXC clock is correct**

**3. Whether the RGMII Tx Delayline is configured correctly**

**4. Whether the RGMII Rx Delayline is configured correctly**

If `TX packets` keeps increasing but Ethernet still does not communicate, possible causes are:

**1. In RMII mode, the MAC and PHY reference clocks are not the same clock.**

**2. The PHY mode is configured incorrectly (for example, hardware is set to MII mode).**

## 8. Switch-Related Issues

For an RTL836x switch, apply the FTP patch.

Note that a switch uses a MAC-to-MAC connection rather than the usual MAC-to-PHY connection. This applies when two APs are connected via MAC, or when an AP MAC connects to a switch MAC. Connecting two APs via MAC saves the cost of two PHYs. Two connection modes are supported: RMII and RGMII.

RMII direct connection (`RX_ERR` must be tied to GND):

```text
MAC0     --RMII--   MAC1
TXD[1:0] --------   RXD[1:0]
TX_EN    --------   RX_DV
REF_CLK  --------   REF_CLK
RXD[1:0] --------   TXD[1:0]
RX_DV    --------   TX_EN
RX_ERR   --------   GND
GND      --------   RX_ERR
```text
RGMII direct connection:

```text
MAC0     --RGMII--  MAC1
TXD[3:0] ---------  RXD[3:0]
TX_EN    ---------  RX_DV
TX_CLK   ---------  RX_CLK
RXD[3:0] ---------  TXD[3:0]
RX_DV    ---------  TX_EN
RX_CLK   ---------  TX_CLK
```text
### 8.1 Hardware Precautions

1) Taking the 8367RB-CG as an example, **the only bus mode supported on the RK platform is RGMII; MII has no interface support.** The SoC MAC connects to the switch MAC over RGMII, so the signals must be cross-connected: switch `RGMII_TXD[3:0]` → SoC `MAC_RXD[3:0]`, switch `RGMII_RXD[3:0]` → SoC `MAC_TXD[3:0]`; TXC → RXC and TX_CTL → RX_CTL.

2) Once the hardware is wired correctly, no software action is needed. Connect an Ethernet port to a PC and plug/unplug the cable; normally the PC reports "Network connected" and "Network disconnected." If not, first check the state of the switch configuration strapping pins and the wiring.

3) The driver fixes the PHY ID at 29, so set the switch hardware address ID to 29 and pull MDIO high:

```text
/* define the PHY ID currently used */
#define MDC_MDIO_PHY_ID    29  /* PHY ID 0 or 29 */
```text
### 8.2 Troubleshooting Steps

1. Connect the two Ethernet ports of the switch to two PCs, set static IPs in the same subnet on both PCs, and ping between them. If the ping fails, the switch itself is not working properly:
   - **a.** Check the switch power supply, crystal, reset, and hardware pull-up/pull-down configuration.
   - **b.** Failure to ping between the switch's external ports is unrelated to the SoC RGMII interface.

2. If Step 1 passes, check the SoC serial console log for errors. If `No PHY found` or a DMA clock error is reported, see Sections 1 and 2.

   RTL8367RB and RTL8367S share the same driver package; the difference is that the 8367RB uses `EXT_PORT1` as RGMII while the 8367S uses `EXPORT0` as RGMII. Adjust the following line in the code according to the model:

   ```c
   ret = rtk_port_macForceLinkExt_set(EXT_PORT0, MODE_EXT_RGMII, &abi);
   ```

3. If all of the above are fine but the feature still does not work, first verify 100 Mbps operation. In the latest FTP patch, `realtek.c` configures the switch at a fixed 1000 Mbps by default. To test 100 Mbps, replace `SPEED_1000` with `SPEED_100`:

```text
- phydev->speed = SPEED_1000;
+ phydev->speed = SPEED_100;
```text
4. If 100 Mbps works but Gigabit does not, manually tune the delay values.

   The RGMII interface requires a Delayline. The usual approach is to have the PHY scan the window, but in MAC-to-MAC mode there is no PHY, so measure the TX Delayline with an oscilloscope. Disable the RX Delayline on both MACs and adjust the TX Delayline until the delay is between 1.5 ns and 2 ns.

   ![RGMII Delayline measurement](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/initial-troubleshooting-for-ethernet-issues-on-the-rk-platform-en/1756540785911_600c74c0_c630_4cd9_964a_04a0458e4f91.png)

   Since the switch cannot automatically scan the loopback, try the following delay value pairs; they are usually not difficult to tune:

   | tx_delay | rx_delay |
   | --- | --- |
   | 0x0 | 0x10 |
   | 0x0 | 0x20 |
   | 0x10 | 0x0 |
   | 0x10 | 0x10 |
   | 0x10 | 0x20 |
   | 0x20 | 0x0 |
   | 0x20 | 0x10 |
   | 0x20 | 0x20 |
   | 0x25 | 0x25 |

   If none of the above works, fine-tune manually as follows:

   - Typical range: `0x0`-`0x60`. Start with steps of 5 or 10, then refine in steps of 2.
   - RK356x: `io -4 0xfdc60380`, `bit[15:8]`: rx delayline, `bit[7:0]`: tx delayline.
   - Read register: `io -4 0x<register_address>`
   - Write register: `io -4 0x<register_address> 0x<value>` (the upper 16 bits enable the lower 16 bits, e.g. `io -4 0x<register_address> 0xffff<Value>`).
   - The upper line corresponds to TX delay and the lower line to RX delay, independently.
   - When tuning manually, shorten the uplink/downlink `iperf` test duration (e.g. 5 s) for faster iteration.

### 8.3 Reference Kernel Configuration for the 8367 (Based on OK3576)

#### 8.3.1 Device Tree

```text
//rtl8367
&gmac0 {
        /* Use rgmii-rxid mode to disable rx delay inside Soc */
        phy-mode = "rgmii-txid";
        clock_in_out = "output";

        snps,reset-gpio = <&gpio4 RK_PB2 GPIO_ACTIVE_LOW>;
        snps,reset-active-low;
        /* Reset time is 20ms, 100ms for rtl8211f */
        snps,reset-delays-us = <0 20000 100000>;

        pinctrl-names = "default";
        pinctrl-0 = <&eth0m0_miim
                     &eth0m0_tx_bus2
                     &eth0m0_rx_bus2
                     &eth0m0_rgmii_clk
                     &eth0m0_rgmii_bus>;

        tx_delay = <0x47>;
        /* rx_delay = <0x3f>; */

        // phy-handle = <&switch0>;
        status = "okay";

        fixed-link {
            speed = <1000>;
            full-duplex;
            pause;
        };
};

&mdio0 {
    switch0: switch0@29 {
        compatible = "realtek,rtl8365mb";
        #address-cells = <1>;
        #size-cells = <0>;
        reg = <29 0>;
        dsa,member = <1 0>;
        reset = <&gpio4 RK_PB2 GPIO_ACTIVE_LOW>;
        clocks = <&cru REFCLKO25M_GMAC0_OUT>;

        switch_intc: interrupt-controller {
            /* GPIO 15 provides the interrupt */
            interrupt-parent = <&gpio0>;
            interrupts = <RK_PA2 IRQ_TYPE_LEVEL_LOW>;
            interrupt-controller;
            #address-cells = <0>;
            #interrupt-cells = <1>;
        };

        ports {
            #address-cells = <1>;
            #size-cells = <0>;
            port@0 {
                reg = <0>;
                label = "lan0";
                local-mac-address = [00 11 22 33 44 15];
                phy-handle = <&phy0>;
            };
            port@1 {
                reg = <1>;
                label = "lan1";
                local-mac-address = [00 11 22 33 44 25];
                phy-handle = <&phy1>;
            };
            port@2 {
                reg = <2>;
                label = "lan2";
                local-mac-address = [00 11 22 33 44 35];
                phy-handle = <&phy2>;
            };
            port@3 {
                reg = <3>;
                label = "lan3";
                local-mac-address = [00 11 22 33 44 45];
                phy-handle = <&phy3>;
            };
            port@4 {
                reg = <4>;
                label = "lan4";
                phy-handle = <&phy4>;
                local-mac-address = [00 11 22 33 44 55];
            };
            rtl8367rb_cpu_port: port@6 {
                reg = <6>;
                label = "cpu";
                ethernet = <&gmac0>;
                dsa-tag-protocol = "rtl8_4t";
                interrupt-parent = <&switch_intc>;
                local-mac-address = [00 11 22 33 44 65];
                phy-mode = "rgmii";
                tx-internal-delay-ps = <2000>;
                rx-internal-delay-ps = <2100>;
                fixed-link {
                    speed = <1000>;
                    full-duplex;
                    pause;
                };
            };
        };

        mdio {
            compatible = "realtek,smi-mdio";
            #address-cells = <1>;
            #size-cells = <0>;
            phy0: phy@0 {
                interrupt-parent = <&switch_intc>;
                reg = <0>;
            };
            phy1: phy@1 {
                interrupt-parent = <&switch_intc>;
                reg = <1>;
            };
            phy2: phy@2 {
                interrupt-parent = <&switch_intc>;
                reg = <2>;
            };
            phy3: phy@3 {
                interrupt-parent = <&switch_intc>;
                reg = <3>;
            };
            phy4: phy@4 {
                interrupt-parent = <&switch_intc>;
                reg = <4>;
            };
        };
    };
};
```text
Note that the EXT_PORT diagrams differ between RTL8367RB and RTL8367S:

![RTL8367RB EXT_PORT diagram](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/initial-troubleshooting-for-ethernet-issues-on-the-rk-platform-en/1761901729210_96f63257_5869_467e_a85b_95a0e7e271ee.png)

![RTL8367S EXT_PORT diagram](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/initial-troubleshooting-for-ethernet-issues-on-the-rk-platform-en/1761901737162_39b194e2_df82_4961_b0ad_d2cff82025bc.png)

As shown, port 0 of the 8367 is SGMII and port 1 is RGMII. Therefore, if the CPU exchanges network data over RGMII, the software must be corrected accordingly; otherwise `DMA Initialization Failed` is reported. The reason is simple: RXCLK has no waveform, so RGMII communication fails because the switch is not in a normal operating state.

Correction:

```text
...
                label = "lan4";
                phy-handle = <&phy4>;
                local-mac-address = [00 11 22 33 44 55];
            };
//rtl8367rb_cpu_port: port@6 -> rtl8367rb_cpu_port: port@7
            rtl8367rb_cpu_port: port@7 {
                reg = <6>;
                label = "cpu";
                ethernet = <&gmac0>;
                dsa-tag-protocol = "rtl8_4t";
...
```text
#### 8.3.2 defconfig

Kernel 6.1 includes the required driver:

```text
CONFIG_NET_DSA=y
CONFIG_NET_DSA_REALTEK_RTL8365MB
CONFIG_NET_DSA_REALTEK_MDIO=y
CONFIG_NET_SWITCHDEV=y
CONFIG_NET_DEVLINK=y
NET_DSA_TAG_RTL8_4=y
NET_DSA_TAG_RTL4_A=y
CONFIG_NET_DSA_REALTEK_SMI=y
```text
#### 8.3.3 Hardware Schematic

![8367 hardware schematic](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/initial-troubleshooting-for-ethernet-issues-on-the-rk-platform-en/1785286041925_2c952d81_0d65_43dc_b907_13a18f37f323.png)

#### 8.3.4 Example Output

```text
root@ok3576-ubuntu24:/# ifconfig
eth0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1508
        inet6 fe80::6044:b749:d721:eb8c  prefixlen 64  scopeid 0x20<link>
        ether 4a:4d:c4:84:49:8d  txqueuelen 1000  (Ethernet)
        RX packets 97  bytes 42244 (42.2 KB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 39  bytes 6814 (6.8 KB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
        device interrupt 66

eth1: flags=4099<UP,BROADCAST,MULTICAST>  mtu 1500
        ether 9a:a9:8f:b5:4d:59  txqueuelen 1000  (Ethernet)
        RX packets 0  bytes 0 (0.0 B)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 0  bytes 0 (0.0 B)
        TX errors 0  dropped 0  overruns 0  carrier 0  collisions 0
        device interrupt 68

lan0: flags=4099<UP,BROADCAST,MULTICAST>  mtu 1500
        ether 00:11:22:33:44:15  txqueuelen 1000  (Ethernet)
        RX packets 0  bytes 0 (0.0 B)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 0  bytes 0 (0.0 B)
        TX errors 0  dropped 0  overruns 0  carrier 0  collisions 0

lan1: flags=4099<UP,BROADCAST,MULTICAST>  mtu 1500
        ether 00:11:22:33:44:25  txqueuelen 1000  (Ethernet)
        RX packets 0  bytes 0 (0.0 B)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 0  bytes 0 (0.0 B)
        TX errors 0  dropped 0  overruns 0  carrier 0  collisions 0

lan2: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        ether 00:11:22:33:44:35  txqueuelen 1000  (Ethernet)
        RX packets 97  bytes 41468 (41.4 KB)
        RX errors 0  dropped 4  overruns 0  frame 0
        TX packets 0  bytes 0 (0.0 B)
        TX errors 0  dropped 0  overruns 0  carrier 0  collisions 0

lan3: flags=4099<UP,BROADCAST,MULTICAST>  mtu 1500
        ether 00:11:22:33:44:45  txqueuelen 1000  (Ethernet)
        RX packets 0  bytes 0 (0.0 B)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 0  bytes 0 (0.0 B)
        TX errors 0  dropped 0  overruns 0  carrier 0  collisions 0

lan4: flags=4099<UP,BROADCAST,MULTICAST>  mtu 1500
        ether 00:11:22:33:44:55  txqueuelen 1000  (Ethernet)
        RX packets 0  bytes 0 (0.0 B)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 0  bytes 0 (0.0 B)
        TX errors 0  dropped 0  overruns 0  carrier 0  collisions 0
```text
#### 8.3.5 Common Customer Issues

**1) Tag protocol support**

The DSA framework requires a specific tag protocol to handle packet forwarding. RTL8367 typically uses `DSA_TAG_PROTO_RTL4_A` or `DSA_TAG_PROTO_RTL8_4`. Check the kernel configuration:

```text
# Confirm kernel support for the RTL tag protocol
grep -E "CONFIG_NET_DSA_TAG_RTL4_A|CONFIG_NET_DSA_TAG_RTL8_4" .config
```text
If support is missing, apply a patch or upgrade the kernel. The resulting error is:

```text
[    4.567890] rtl8367: unable to find matching tag protocol
```text
**2) `phy_registers` reads all zeros after 50 cold boots**

```text
cat /sys/devices/platform/fe1b0000.ethernet/mdio_bus/stmmac-0/stmmac-0:1d/mdio_bus/dsa-1.0/dsa-1.0:00/phy_registers
```text
The MDIO/MDC waveforms were measured and are normal. The issue is that the 100 ms reset delay currently set in the device tree is not long enough for cold-start scenarios (slow power rise, slow crystal startup). MDIO access begins before the 8367 internal state machine is ready, causing register reads and writes to fail. Change 100 ms to 300 ms:

```text
&gmac0 {
        /* Use rgmii-rxid mode to disable rx delay inside Soc */
        phy-mode = "rgmii-txid";
        clock_in_out = "output";

        snps,reset-gpio = <&gpio4 RK_PB2 GPIO_ACTIVE_LOW>;
        snps,reset-active-low;
-        /* Reset time is 20ms, 100ms for rtl8211f */
-        snps,reset-delays-us = <0 20000 100000>;
+        /* Reset time is 20ms, 300ms for rtl8367 */
+        snps,reset-delays-us = <0 20000 300000>;
```text
**3) Registers initialize correctly after increasing the reset delay, but link is intermittently not established**

Normal register dump:

```text
root@ok3588:/csws_test# cat /sys/devices/platform/fe1c0000.ethernet/mdio_bus/stmmac-1/stmmac-1\:1d/mdio_bus/dsa-2.0/dsa-2.0\:00/phy_registers
 0: 0x1140
 1: 0x79c9
 2: 0x1c
 3: 0xc942
 4: 0xde1
 5: 0x0
 6: 0x64
 7: 0x2001
 8: 0x0
 9: 0xe00
10: 0x0
11: 0x0
12: 0x0
13: 0x0
14: 0x0
15: 0x2000
16: 0x23
17: 0x0
18: 0xffff
19: 0x0
20: 0x0
21: 0x400
22: 0xf00
23: 0xf00
24: 0x19c
25: 0x43
26: 0x7002
27: 0xb822
28: 0x210
29: 0x200
30: 0x0
31: 0x0
```text
When the issue occurs:

```text
root@ok3588:/csws_test# cat /sys/devices/platform/fe1b0000.ethernet/mdio_bus/stmmac-0/stmmac-0:1d/mdio_bus/dsa-1.0/dsa-1.0:00/phy_registers
 0: 0x0
 1: 0x79c9
 2: 0x1c
 3: 0xc942
 4: 0x5e1
 5: 0x0
 6: 0x64
 7: 0x2001
 8: 0x0
 9: 0xe00
10: 0x0
11: 0x0
12: 0x0
13: 0x0
14: 0x0
15: 0x2000
16: 0x23
17: 0x0
18: 0xffff
19: 0x0
20: 0x0
21: 0x400
22: 0xf00
23: 0xf00
24: 0x19c
25: 0x43
26: 0x6000
27: 0xb822
28: 0xa400
29: 0x0
30: 0x0
31: 0x0

# Also check lan1 status with ethtool
root@ok3588:/csws_test# ethtool lan1
Settings for lan1:
        Supported ports: [ TP    MII ]
        Supported link modes:   10baseT/Half 10baseT/Full
                                100baseT/Half 100baseT/Full
                                1000baseT/Full
        Supported pause frame use: Symmetric Receive-only
        Supports auto-negotiation: Yes
        Supported FEC modes: Not reported
        Advertised link modes:  10baseT/Half 10baseT/Full
                                100baseT/Half 100baseT/Full
                                1000baseT/Full
        Advertised pause frame use: Symmetric Receive-only
        Advertised auto-negotiation: Yes
        Advertised FEC modes: Not reported
        Speed: Unknown!
        Duplex: Unknown! (255)
        Auto-negotiation: on
        Port: MII
        PHYAD: 4
        Transceiver: external
        Supports Wake-on: d
        Wake-on: d
        Link detected: no

# And an interrupt storm occurs
root@ok3588:~# cat /proc/interrupts | grep rtl
149:     100001          0          0          0          0          0          0          0  rockchip_gpio_irq  10 Level     rtl8365mb
161:          1          0          0          0          0          0          0          0  rockchip_gpio_irq  13 Level     rtl8365mb
```text
Comparing the registers:

| Register | Abnormal (lan1) | Normal (lan6) | Meaning |
| --- | --- | --- | --- |
| Reg 0 (BMCR) | 0x0 | 0x1140 | PHY control register |
| Reg 4 | 0x5e1 | 0xde1 | Advertised capabilities (missing 1000M bit) |
| Reg 26 | 0x6000 | 0x7002 | Extended status |
| Reg 28 | 0xa400 | 0x210 | Extended control |

`Reg 0 = 0x0` means the PHY is in a soft power-down state; normally it should be `0x1140`.

**The cause is reversed interrupt polarity: frequent interrupt triggering prevents the 8367 from initializing properly.**

```text
Chip not initialized → INT# pulled high
    ↓
DTS configured as LEVEL_HIGH → high level = trigger
    ↓
Interrupt handler reads MDIO → registers all 0 (uninitialized) → cannot clear interrupt source
    ↓
Level-triggered interrupt: pin stays high → keeps triggering → infinite loop
```text
```text
@@ -707,7 +707,7 @@ switch0: switch0@29 {
                        switch_intc0: interrupt-controller {
                                /* GPIO 15 provides the interrupt */
                                interrupt-parent = <&gpio0>;
-                               interrupts = <RK_PB3 IRQ_TYPE_LEVEL_HIGH>;
+                               interrupts = <RK_PB2 IRQ_TYPE_LEVEL_LOW>;
                                interrupt-controller;
                                #address-cells = <0>;
                                #interrupt-cells = <1>;
@@ -803,7 +803,7 @@ switch1: switch1@29 {
                        switch_intc1: interrupt-controller {
                                /* GPIO 15 provides the interrupt */
                                interrupt-parent = <&gpio1>;
-                               interrupts = <RK_PB5 IRQ_TYPE_LEVEL_HIGH>;
+                               interrupts = <RK_PB5 IRQ_TYPE_LEVEL_LOW>;
```text
#### 8.3.6 Additional References

[https://blog.csdn.net/weixin_42683394/article/details/160578688](https://blog.csdn.net/weixin_42683394/article/details/160578688)
