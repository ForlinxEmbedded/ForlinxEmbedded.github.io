# OK3576 6.1.118 Preempt-RT36 Real-Time Kernel Adapting the MCP2518

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026/11/25 | V1.0 | Initial release |

## Overview

Adapting the MCP2518 on the OK3576 6.1.118 kernel.
Also covers the RCU stall issue encountered with the MCP2518 on the preempt-rt36 real-time kernel.

## 1. Device Tree Modification
vi arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi

Add the clock; **note that `clock-frequency` must match the actual crystal frequency**.

```shell
mcp2518_clk: mcp2518_clk {
        compatible = "fixed-clock";
        #clock-cells = <0>;
        clock-frequency = <20000000>;
};

```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3576-6-1-118-preempt-rt36-adapting-the-mcp2518-en/d20_img001.png)

Add the SPI node and interrupt node.

**Note: The `reg` value must match the chip-select pin number: `spi1mX_csnX`.**

**Note: The native chip select must correspond to `reg`: cs0 corresponds to `reg = 0`, cs1 corresponds to `reg = 1`.**

```shell
&spi1{							// SPI - CAN MCP2518
	pinctrl-names = "default";
	pinctrl-0 = <&spi1m2_pins &spi1m2_csn0 &spi1m2_csn1>;
	status = "okay";
	spi@0{
		compatible = "microchip,mcp2518fd";
		reg = <0>;
		clocks = <&mcp2518_clk>;
		pinctrl-names = "default";
		pinctrl-0 = <&mcp2518_irq_pins_0>;
		spi-max-frequency = <20000000>;
		interrupts-extended= <&gpio4 RK_PA1 IRQ_TYPE_LEVEL_LOW>;
	};
	spi@1{
		compatible = "microchip,mcp2518fd";
		reg = <1>;
		clocks = <&mcp2518_clk>;
		pinctrl-names = "default";
		pinctrl-0 = <&mcp2518_irq_pins_1>;
		spi-max-frequency = <20000000>;
		interrupts-extended= <&gpio4 RK_PA7 IRQ_TYPE_LEVEL_LOW>;
	};
};
```

```shell
&pinctrl {

	mcp2518 {
		mcp2518_irq_pins_0:mcp2518_irq_pins_0 {
						rockchip,pins = <4 RK_PA1 RK_FUNC_GPIO &pcfg_pull_none>;
		};
		mcp2518_irq_pins_1:mcp2518_irq_pins_1 {
						rockchip,pins = <4 RK_PA7 RK_FUNC_GPIO &pcfg_pull_none>;
		};
    };
…………
};
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3576-6-1-118-preempt-rt36-adapting-the-mcp2518-en/d20_img002.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3576-6-1-118-preempt-rt36-adapting-the-mcp2518-en/d20_img003.png)

## 2. Kernel Configuration
Add the MCP2518 configuration to the defconfig file.

vi kernel/arch/arm64/configs/OK3576-C-linux_defconfig

```shell
CONFIG_CAN_MCP251XFD=y
CONFIG_CAN_MCP251XFD_SANITY=y
```

## 3. Function Test and Troubleshooting
Build the kernel separately and flash the image.

Run `ifconfig can* up` to check whether the node can be brought up (`*` is the MCP2518 CAN node).

If it cannot be brought up, check whether the driver was registered successfully.

```shell
dmesg | grep -i mcp
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3576-6-1-118-preempt-rt36-adapting-the-mcp2518-en/d20_img004.png)

If you see "failed to detect mcp2518" as shown above, check for pin multiplexing conflicts.

```shell
dmesg | grep -i pinctrl
```

Check whether the I/O pin voltage is 3.3V.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3576-6-1-118-preempt-rt36-adapting-the-mcp2518-en/d20_img005.png)

If the pin is 1.8V, add a voltage level translator.

If the CAN node can be brought up and down normally but cannot communicate with other CAN nodes and reports a "no buffer" error, check whether other CAN nodes are present on the CAN bus; if not, connect another CAN device. Also check the RX/TX circuitry of the CAN transceiver.


## 4. Issues on the preempt-rt36 Real-Time Kernel
This section only applies to the real-time kernel; users of the standard kernel can skip it.

In the customer application, two MCP2518FD devices are tested against each other. After running for some time, one CAN channel stops transmitting and receiving.

1. CAN Hang Issue

If the following error occurs after long-term operation,

```shell
[   32.950843] mcp251xfd spi1.1 can3: IRQ handler mcp251xfd_handle_tefif() returned -22.
[   32.950896] mcp251xfd spi1.1 can3: IRQ handler returned -22 (intf=0x3f1a0012).
```

merge the official patch into the driver.

[https://lore-kernel.gnuweeb.org/stable/20241212144415.085168534%40linuxfoundation.org](https://lore-kernel.gnuweeb.org/stable/20241212144415.085168534%40linuxfoundation.org)

This issue is resolved.

2. rcu stall

During long-term operation, a kernel RCU stall error may occur.

The log is as follows:

```shell
[13911.156097] rc.local[1136]: ETH_MTM : connect error
[13911.156207] rc.local[1136]: ETH_MTM : connect error
[13911.156389] rc.local[1136]: ETH_MTM : connect error
[13922.451567] rcu: INFO: rcu_preempt detected stalls on CPUs/tasks:
[13922.451579] rcu:     Tasks blocked on level-0 rcu_node (CPUs 0-7): P1201 P115/1:b..l
[13922.451730] CPU0 online:1
[13922.451732]  PC: <0xffffffc0094e8804> rt_spin_lock+0x14/0xb0
[13922.451737]  PC: <0xffffffc0080832bc> migrate_disable+0xc/0x84
[13922.451742]  PC: <0xffffffc008086be8> migrate_enable+0xf4/0x12c
[13922.451747]  PC: <0xffffffc0094e8854> rt_spin_lock+0x64/0xb0
[13922.451750]  PC: <0xffffffc0094e8804> rt_spin_lock+0x14/0xb0
[13922.451754]  PC: <0xffffffc0094e7868> rt_spin_unlock+0x54/0x8c
[13922.451757]  PC: <0xffffffc0094e884c> rt_spin_lock+0x5c/0xb0
[13922.451761]  PC: <0xffffffc0094e8834> rt_spin_lock+0x44/0xb0
[13922.451764]  PC: <0xffffffc008086b18> migrate_enable+0x24/0x12c
[13922.451769]  PC: <0xffffffc0094e8840> rt_spin_lock+0x50/0xb0
[13922.451772]  PC: <0xffffffc0094e7834> rt_spin_unlock+0x20/0x8c
[13922.451776]  PC: <0xffffffc0080832c8> migrate_disable+0x18/0x84
[13922.451780]  PC: <0xffffffc0094e787c> rt_spin_unlock+0x68/0x8c
[13922.451783]  PC: <0xffffffc0094e8850> rt_spin_lock+0x60/0xb0
[13922.451787]  PC: <0xffffffc0089e9628> rpm_resume+0xa8/0x6f0
[13922.451792]  PC: <0xffffffc0094e8858> rt_spin_lock+0x68/0xb0
[13922.451795]  PC: <0xffffffc0080832c4> migrate_disable+0x14/0x84
[13922.451799]  PC: <0xffffffc0094e787c> rt_spin_unlock+0x68/0x8c
[13922.451803]  PC: <0xffffffc0080832e0> migrate_disable+0x30/0x84
[13922.451807]  PC: <0xffffffc008086b0c> migrate_enable+0x18/0x12c
[13922.451811]  PC: <0xffffffc0080d4e68> __rcu_read_lock+0x8/0x20
[13922.451818]  PC: <0xffffffc0094e787c> rt_spin_unlock+0x68/0x8c
[13922.451822]  PC: <0xffffffc008086b18> migrate_enable+0x24/0x12c
[13922.451826]  PC: <0xffffffc0089e961c> rpm_resume+0x9c/0x6f0
[13922.451831]  PC: <0xffffffc0089e95e8> rpm_resume+0x68/0x6f0
[13922.451835]  PC: <0xffffffc0080832cc> migrate_disable+0x1c/0x84
[13922.451839]  PC: <0xffffffc008086be8> migrate_enable+0xf4/0x12c
[13922.451844]  PC: <0xffffffc0089e95e0> rpm_resume+0x60/0x6f0
[13922.451848]  PC: <0xffffffc0094e787c> rt_spin_unlock+0x68/0x8c
[13922.451852]  PC: <0xffffffc008086bcc> migrate_enable+0xd8/0x12c
[13922.451857]  PC: <0xffffffc0080d4e70> __rcu_read_lock+0x10/0x20
[13922.451861]  PC: <0xffffffc0080d4e68> __rcu_read_lock+0x8/0x20
[13922.451865]
[13922.451867] CPU1 online:1
[13922.451869]  PC: <0xffffffc0094de61c> cpu_do_idle+0xc/0x70
[13922.451946]
[13922.451948] CPU2 online:1
[13922.451950]  PC: <0xffffffc0094de61c> cpu_do_idle+0xc/0x70
[13922.451985]  PC: <0xffffffc0094de694> arch_cpu_idle+0x14/0x40
[13922.451990]  PC: <0x0000007f863de2e4> 0x7f863de2e4
[13922.451993]  PC: <0x0000000000403378> 0x403378
[13922.451995]  PC: <0x0000000000403374> 0x403374
[13922.451998]  PC: <0x000000000040387c> 0x40387c
[13922.452001]  PC: <0x00000000004036f8> 0x4036f8
[13922.452003]  PC: <0x000000000040391c> 0x40391c
[13922.452006]  PC: <0x0000000000403244> 0x403244
[13922.452009]  PC: <0x0000000000403718> 0x403718
[13922.452011]  PC: <0x0000000000402c88> 0x402c88
[13922.452014]  PC: <0xffffffc0094e787c> rt_spin_unlock+0x68/0x8c
[13922.452017]  PC: <0xffffffc008091e54> put_prev_entity+0x44/0x160
[13922.452024]  PC: <0xffffffc0094de61c> cpu_do_idle+0xc/0x70
[13922.452061]
[13922.452063] CPU3 online:1
[13922.452065]  PC: <0xffffffc0094de61c> cpu_do_idle+0xc/0x70
[13922.452141]
[13922.452142] CPU4 online:1
[13922.452145]  PC: <0xffffffc0094de61c> cpu_do_idle+0xc/0x70
[13922.452224]
[13922.452225] CPU5 online:1
[13922.452227]  PC: <0xffffffc00808dcc4> select_task_rq_fair+0x1f4/0xd20
[13922.452231]  PC: <0xffffffc0080976b4> dequeue_rt_stack+0xf4/0x260
[13922.452235]  PC: <0xffffffc0094de61c> cpu_do_idle+0xc/0x70
[13922.452281]  PC: <0xffffffc0094eb108> _raw_spin_lock_irqsave+0x18/0xc0
[13922.452286]  PC: <0xffffffc008f43480> arch_counter_get_cntpct+0x0/0x20
[13922.452295]  PC: <0xffffffc0080f9fd8> ktime_get+0x24/0x9c
[13922.452300]  PC: <0xffffffc008f4348c> arch_counter_get_cntpct+0xc/0x20
[13922.452303]  PC: <0xffffffc008f43480> arch_counter_get_cntpct+0x0/0x20
[13922.452306]  PC: <0xffffffc008f43494> arch_counter_get_cntpct+0x14/0x20
[13922.452310]  PC: <0xffffffc008f43480> arch_counter_get_cntpct+0x0/0x20
[13922.452314]  PC: <0xffffffc0080fa008> ktime_get+0x54/0x9c
[13922.452317]  PC: <0xffffffc008f43480> arch_counter_get_cntpct+0x0/0x20
[13922.452323]  PC: <0xffffffc008f4348c> arch_counter_get_cntpct+0xc/0x20
[13922.452326]  PC: <0xffffffc0080f9fb4> ktime_get+0x0/0x9c
[13922.452329]  PC: <0xffffffc0080fa008> ktime_get+0x54/0x9c
[13922.452333]  PC: <0xffffffc008023c6c> invoke_syscall+0x3c/0x114
[13922.452338]  PC: <0xffffffc0094de61c> cpu_do_idle+0xc/0x70
[13922.452359]
[13922.452361] CPU6 online:1
[13922.452363]  PC: <0xffffffc0094de61c> cpu_do_idle+0xc/0x70
[13922.452442]
[13922.452444] CPU7 online:1
[13922.452446]  PC: <0xffffffc00878b554> rockchip_panic_notify+0x264/0x3c4
[13922.452530]
```

**Strong suspicion of a race between DMA0 runtime PM and RT scheduling.** The [PL330 source](../../work/3576/OK3576-linux-source/kernel-6.1/drivers/dma/pl330.c) calls `pm_runtime_get_sync()` synchronously inside the channel lock in `pl330_issue_pending()`, while the driver also configures `pm_runtime_irq_safe()`. [Image disassembly](rcu-13922-20260929/rpm_resume-135.dis) shows CPU0 repeatedly in the unlock / `cpu_relax()` / relock loop of `rpm_resume()`. If a high-priority SPI IRQ thread waits for DMA0 to complete a suspend/resume transition while the normal PM worker performing the transition cannot run on the same CPU, this explains the RCU stall.

Quick workaround for verification:

```shell
echo on > /sys/devices/platform/2ab90000.dma-controller/power/control
```

Keep DMA0 always powered on in the kernel.

[hold-on-dma-sleep.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/45535139/1795578007435-53ba3511-16d5-493b-a41e-8cc722b7e1cb.patch)
