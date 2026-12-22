# OK3588 CAN Issues Summary

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/02/2025 | V1.0 | Initial release |

# Issue 1: The extended frame ID probabilistically changes to a standard frame.
Solutions
Replace the CAN driver; before sending an extended frame, send a standard remote frame to guide the extended frame so that the ID is not lost.

[rockchip_canfd (20240119).c](https://forlinx-book.yuque.com/attachments/yuque/0/2024/c/45387297/1725007396223-930f543f-4fb7-438b-9e83-f64bbb956dfd.c)

[GitHub - rockchip-linux/kernel at develop-5.10](https://github.com/rockchip-linux/kernel/tree/develop-5.10) can also be obtained via GitHub.

# Issue 2: System lag when using CAN
 scenario: 
3 devices on the CAN bus CAN box 3588CAN motor Baud rate 500K

3588 Receive Only

The CAN box sends the data frame with frame ID 701. After receiving it, the motor starts to respond with three frames: ID 181, 281, and 381.

When the 3588 receives data, you can see that there are dropped packets using the command "ip -d -s link show can0".

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/can/ok3588-can-issues-summary-en/1725006701441_5ad4ab29_14b6_437c_a294_af11dddb74db.png)

After a period of time, the debug serial port will enter a non-responsive state.
After stopping the motor, the serial port can be restored by debugging.
At this time, check the 3588 status. The single-core load of the CPU is high.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/can/ok3588-can-issues-summary-en/1725006688112_044bea4b_e1e3_4f01_b91c_3afcce494f60.png)

Viewing system interruptions CAN trigger a surge in the number of interruptions, increasing by an order of magnitude of 100,000 times.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/can/ok3588-can-issues-summary-en/1725006739469_8685a8ce_c95c_4411_a27d_7398a4c47332.png) Check CAN register status fifo_overflow

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/can/ok3588-can-issues-summary-en/1725006786129_bd120d49_6575_4e4e_ad58_5df809f6b94c.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/can/ok3588-can-issues-summary-en/1725006794447_b997502b_5a56_4f63_9efc_1a2e47046eaa.png)

System-level dropped connections and frequent interruptions causing system lag or even freezes.

Solutions
No solution. The issue was communicated to RK, but to no avail.


Appendices
RK updated the 3588 Datasheet in July 2024, removing descriptions related to the CAN function. No further support will be provided for the CAN function of RK3588 and RK3588J. If the CAN function is required, it is recommended to use a solution that extends the CAN interface via a chip or to use RK's new chip, RK3576, for testing.
