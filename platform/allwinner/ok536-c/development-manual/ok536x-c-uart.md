# OK536x-C UART Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK536x-C platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Release Version: V1.0.0

Date: 26/05/2025

## Disabling the RISC-V Core Debug Serial Port

### Composition of the RISC-V Serial Port

The RISC-V core serial output consists of three parts: debug messages, the FreeRTOS CLI, and `Multi_console`. They are essentially independent, so to disable debug output you must disable all three parts separately.

### Disabling Debug Messages

All RISC-V debug messages are output through `printf`, so it is sufficient to modify the `stdio` output so that characters from `printf` are no longer printed on the serial port.

File to modify: `rtos/lichee/rtos/components/thirdparty/common/printf_tiny.c`.

```text
void _putchar(char character)
{
    // comment out this section to stop sending data through putchar
    // putchar(character);
}
```

### Disabling the CLI

The CLI is implemented by the `vCommandConsoleStart` task, so simply disable its startup call.

File to modify: `rtos/lichee/rtos/projects/t536_e907/demo/src/main.c`

```text
void cpu0_app_entry(void *param)
{
	(void)param;

#ifdef CONFIG_COMPONENTS_PM
pm_init(1, NULL);
#endif

#ifdef CONFIG_COMPONENTS_OPENAMP
void *thread;
thread = hal_thread_create(openamp_init_thread, NULL,
"amp_init", 8 * 1024, HAL_THREAD_PRIORITY_SYS);
if (thread != NULL)
hal_thread_start(thread);
#endif

// comment out this section, or disable CONFIG_COMPONENT_CLI in defconfig
#ifdef CONFIG_COMPONENT_CLI
// vCommandConsoleStart(0x1000, HAL_THREAD_PRIORITY_CLI, NULL);
#endif

#ifdef CONFIG_COMMAND_AUTO_START_MEMTESTER
void *autotest_thread;
autotest_thread = hal_thread_create(auto_memtester_thread, NULL,
"auto_memtester", 8 * 1024, HAL_THREAD_PRIORITY_SYS);

if (autotest_thread != NULL)
hal_thread_start(autotest_thread);
#endif

vTaskDelete(NULL);
}
```

### Disabling Multi_console

This can be disabled directly in `menuconfig`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-uart/1744862081086_05b24cb3_7189_411f_ab51_95f909db95b9.png)

### Verification

After completing the above changes, start the RISC-V core again; no output appears on the corresponding debug port.

## Achieving 3 Mbaud on the RISC-V Core with s_uart

**The RISC-V debug serial port must be disabled first.**

### Expected Result

The serial port driven by the RISC-V core can reach a maximum baud rate of 3,000,000 bps.

Test environment: the RISC-V core drives `S_UART1`, connected to a PC through the on-board TTL-to-USB converter.

**Current limitation: the A-core must initialize `S_UART0`, otherwise the clock cannot be initialized.**

### Modification Steps

For the complete set of changes, refer to the patch at the end of this section.

#### Matching the Clock Source Frequency

From the driver, 3 Mbaud requires a 50 MHz clock source. According to the chip manual, `s_uart` and `uart` use different clock sources: `s_uart` uses the `apbs1` clock. Checking the source tree shows that `APBS1` has a 200 MHz source, which can be divided by 4 to obtain exactly 50 MHz, so this configuration is selected.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-uart/1744875344992_c5085ed3_2e66_4c60_8b24_f264cf995a47.png)

File to modify: `bsp/drivers/clk/sunxi-ng/ccu-sun55iw6-r.c`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-uart/1744875278119_ea017ac0_b066_4122_955c_fb676dcbb9e5.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-uart/1744875553567_8cbeef82_da22_4141_8a98_e9ee259c10f4.png)

File to modify: `bsp/configs/linux-5.10-origin/sun55iw6p1.dtsi`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-uart/1744875203249_94b8a3ed_06d5_4440_8533_582322be9642.png)

#### Modifying the RTOS Test Application

File to modify: `rtos/lichee/rtos-hal/hal/source/uart/hal_uart.c`

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-uart/1744875743357_bbad42e2_ef18_40fb_a87f_50dee4b8dfb6.png)

### Testing

After modifying, flash to the board and start the RISC-V core; the device sends data outward at fixed intervals. When the PC sends data to the device, the device echoes it back (not hardware loopback mode).

### Attachments

## 6 Mbaud Support on Regular UARTs

**This test does not require the modifications described earlier.**

### Expected Result

6 Mbaud is currently achievable on regular UARTs (`UART0` to `UART14`); both the A-core and M-core can control these serial ports.

### Current Limitations

1. Only TTL interface communication has been tested so far; the 485 interface on the base board has not been tested.

2. The test requires changing the UART clock source frequency. **This change applies to all regular UARTs** and affects the I2C bus, **making I2C unavailable**; there is currently no workaround.

3. The current test method replaces one existing baud rate with 6 Mbaud; the example replaces 4 Mbaud, and this can be adjusted as needed in actual applications.

4. **`s_uart` cannot use this solution** (different serial clock source).

5. Support for other baud rates under this solution has not yet been tested.

### Implementation

#### Hardware Design

UART3 (`ttyAS3`) is used for this test, with PH4 and PH5 selected as pins. Connect through the P6 header during testing.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok536-c/development-manual/ok536x-c-uart/1748065546657_601c3779_761d_4109_91fd_18079b5a1d95.png)

#### Software Design

The software changes are divided into the following steps:

1. Disable the original pin function (Local Bus in this example) and register the pins in the device tree;

2. Modify the parent clock source and UART controller clock frequency in the device tree to 96 MHz;

3. If the A-core controls the UART, enable the corresponding UART function; if the M-core controls it, keep the UART in `disabled` state in the device tree;

4. If the A-core controls the UART, modify the `tty` driver to support 6 Mbaud; if the M-core controls it, modify the UART initialization function to keep the clock source at 96 MHz;

5. Modify the corresponding test application, build the image, and run the test.

#### Modification Method

Because there is a large amount of code, only the key code is shown below. For complete changes, refer to the patch file in the attachment.

##### Main Kernel Changes

Serial communication in the kernel is implemented through the `tty` driver and `termios` mechanism with complex design, making it difficult to add a new baud rate. Instead, replace an unused baud rate with 6 Mbaud; here we replace the 4 Mbaud entry.

```text
diff --git a/drivers/tty/tty_baudrate.c b/drivers/tty/tty_baudrate.c
index 9d0093d84..43c29bdcf 100644
--- a/drivers/tty/tty_baudrate.c
+++ b/drivers/tty/tty_baudrate.c
@@ -25,7 +25,7 @@ static const speed_t baud_table[] = {
 	1000000, 1152000, 1500000, 2000000
 #else
 	500000, 576000, 921600, 1000000, 1152000, 1500000, 2000000,
-	2500000, 3000000, 3500000, 4000000
+	2500000, 3000000, 3500000, 6000000
 #endif
 };
```

##### Main Device Tree Changes

The UART uses a 24 MHz clock source by default, which cannot be multiplied to 96 MHz, so a new clock source must be configured in the device tree.

```text
diff --git a/bsp/configs/linux-5.10-origin/sun55iw6p1.dtsi b/bsp/configs/linux-5.10-origin/sun55iw6p1.dtsi
index fa03aab3..38e992e3 100644
--- a/bsp/configs/linux-5.10-origin/sun55iw6p1.dtsi
+++ b/bsp/configs/linux-5.10-origin/sun55iw6p1.dtsi
@@ -972,10 +973,11 @@
 			reg = <0x0 0x02603000 0x0 0x400>;
 			interrupts = <GIC_SPI 5 IRQ_TYPE_LEVEL_HIGH>;
 			sunxi,uart-fifosize = <128>;
-			clocks = <&ccu CLK_BUS_UART3>;
+			clocks = <&ccu CLK_BUS_UART3>, <&ccu CLK_APB_UART>, <&ccu CLK_PLL_PERI0_480M>;
 			resets = <&ccu RST_BUS_UART3>;
+			clock-frequency = <96000000>;
 			uart3_port = <3>;
-			uart3_type = <4>;
+			uart3_type = <2>;
 			//dmas = <&dma0 17>,<&dma0 17>;
 			//dma-names = "tx","rx";
 			status = "disabled";
```

##### Main UART Driver Changes

The UART driver does not provide a 6 Mbaud frequency option by default, so it must be added manually.

```text
diff --git a/bsp/drivers/uart/sunxi-uart-ng-core.c b/bsp/drivers/uart/sunxi-uart-ng-core.c
index d948a959..045383c2 100644
--- a/bsp/drivers/uart/sunxi-uart-ng-core.c
+++ b/bsp/drivers/uart/sunxi-uart-ng-core.c
@@ -502,6 +502,7 @@ static int sunxi_uart_check_baudset(struct uart_port *port, unsigned int baud)
 		{3250000, 54000000, 120000000}, /* 54545454 */
 		{3500000, 54000000, 120000000}, /* 54545454 */
 		{4000000, 66000000, 120000000}, /* 66666666 */
+		{6000000, 80000000, 120000000}, /* 96000000 */
 	};
 	struct baudset *setsel;
 	int i;
```

##### Main RTOS Changes (only needed when the M-core controls the UART)

The test application in the source tree does not fully meet the test plan, so a new test application must be added.

This test application outputs 20 `'0x55'` characters every 1 second on UART3 and echoes back data once 10 characters have been received.

There is a large amount of code here, so it is not shown.

##### Main Buildroot Changes (optional when the A-core controls the UART)

Because our UART test application sends random strings, it is difficult to measure the output waveform with an oscilloscope. After software testing, you can apply this change to set the output character to `'0x55'` so the output frequency can be determined more accurately.

```text
diff --git a/package/auto/forlinx/cmd_demo/fltest_uarttest/main.c b/package/auto/forlinx/cmd_demo/fltest_uarttest/main.c
index 1fb1d135..3278bd0b 100644
--- a/package/auto/forlinx/cmd_demo/fltest_uarttest/main.c
+++ b/package/auto/forlinx/cmd_demo/fltest_uarttest/main.c
@@ -121,7 +121,7 @@ int main(int argc, char *const *argv)
                     case 2500000: speed = B2500000; break;
                     case 3000000: speed = B3000000; break;
                     case 3500000: speed = B3500000; break;
-                    case 4000000: speed = B4000000; break;
+                    case 6000000: speed = B4000000; break;
                     default: printf("ERROR: baudrate %d
", baudrate); return -1;
                 }
                 break;
@@ -301,8 +301,8 @@ int main(int argc, char *const *argv)
     if(direction == 1){
         while(num--)
         {
-            memset(buffer_tx, 0x00, len);
-            get_rand_str(buffer_tx, len);
+            memset(buffer_tx, 0x55, len);
+            // get_rand_str(buffer_tx, len);
             n = 0;
             do {
                 nwrite = write(fd, &buffer_tx[n], len - n);
```

Note that the change replaces the 4 Mbaud case in the `switch` statement with 6 Mbaud, while the `speed` assignment remains unchanged. This is because earlier we remapped the `B4000000` definition to 6 Mbaud, so no further change is needed here.

### Test Method

#### Checking the Clock Frequency

Use the following commands to check whether the clock frequency has been updated:

```text
root@OK536:~# mount -t debugfs none /sys/kernel/debug/
root@OK536:~# cat /sys/kernel/debug/clk/clk_summary
                                 enable  prepare  protect                                duty
   clock                          count    count    count        rate   accuracy phase  cycle
---------------------------------------------------------------------------------------------
......
    pll-peri0-parent                  3        3        0  2400000000          0     0  50000
       pll-peri0-480m                 2        2        0   480000000          0     0  50000
          apb-uart                    3        3        0    96000000          0     0  50000
             uart14                   0        0        0    96000000          0     0  50000
             uart13                   0        0        0    96000000          0     0  50000
             uart12                   0        0        0    96000000          0     0  50000
             uart11                   0        0        0    96000000          0     0  50000
             uart10                   0        0        0    96000000          0     0  50000
             uart9                    0        0        0    96000000          0     0  50000
             uart8                    0        0        0    96000000          0     0  50000
             uart7                    0        0        0    96000000          0     0  50000
             uart6                    0        0        0    96000000          0     0  50000
             uart5                    0        0        0    96000000          0     0  50000
             uart4                    0        0        0    96000000          0     0  50000
             uart3                    0        0        0    96000000          0     0  50000
             uart2                    0        0        0    96000000          0     0  50000
             uart1                    1        1        0    96000000          0     0  50000
             uart0                    1        1        0    96000000          0     0  50000
```

If all UART-related clock frequencies are 96 MHz, the modification succeeded.

#### UART Transmit/Receive Test

The A-core UART transmit/receive test is as follows:

```text
root@OK536:/# fltest_uarttest -d /dev/ttyAS3 -b 6000000 -r &	# reception test
root@OK536:/# fltest_uarttest -d /dev/ttyAS3 -b 6000000 -w		# transmission test
```

For the M-core test, start the M-core as described in the manual. After startup, UART3 outputs 20 `'0x55'` characters every 1 second and echoes back data once 10 characters have been received.

### Attachments

The complete modification patch is provided below.
