# OK3576 6.1.118 Buildroot RS-485 Self-transmission and Reception

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/08/2026 | V1.0 | Initial release |

## Overview

OK3576 6.1.118 Buildroot RS-485 Self-Transmission and Reception

Modified
### Device Tree Modification
Add the DE pin

```plain
+	uart10_de {
+		uart10_rts_gpio:uart10_rts_gpio {
+			rockchip,pins = <4 RK_PC3 RK_FUNC_GPIO &pcfg_pull_up>;
+ 		};
+ 	};

 &uart10 {
 	status = "okay";
 	pinctrl-names = "default";
-	pinctrl-0 = <&uart10m2_xfer>;
+	pinctrl-0 = <&uart10m2_xfer &uart10_rts_gpio>;
+	rs485-de-gpio = <&gpio4 RK_PC3 GPIO_ACTIVE_HIGH>;
+	linux,rs485-enabled-at-boot-time;
+	rs485-rts-active-low;
 };
```


## Driver Modification
```shell
diff --git a/kernel-6.1/drivers/tty/serial/8250/8250.h b/kernel-6.1/drivers/tty/serial/8250/8250.h
index a1c9b0002..c75051324 100644
--- a/kernel-6.1/drivers/tty/serial/8250/8250.h
+++ b/kernel-6.1/drivers/tty/serial/8250/8250.h
@@ -185,7 +185,9 @@ static inline bool serial8250_set_THRI(struct uart_8250_port *up)
 		return false;
 	up->ier |= UART_IER_THRI;
 #if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
-	up->ier |= UART_IER_PTIME;
+	/* Disable PTIME when it is rs485 mode*/
+	if (!up->em485)
+		up->ier |= UART_IER_PTIME;
 #endif
 	serial_out(up, UART_IER, up->ier);
 	return true;
@@ -197,7 +199,8 @@ static inline bool serial8250_clear_THRI(struct uart_8250_port *up)
 		return false;
 	up->ier &= ~UART_IER_THRI;
 #if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
-	up->ier &= ~UART_IER_PTIME;
+	if (!up->em485)
+		up->ier &= ~UART_IER_PTIME;
 #endif
 	serial_out(up, UART_IER, up->ier);
 	return true;
diff --git a/kernel-6.1/drivers/tty/serial/8250/8250_dw.c b/kernel-6.1/drivers/tty/serial/8250/8250_dw.c
index 88025c347..0ba4d0dfc 100644
--- a/kernel-6.1/drivers/tty/serial/8250/8250_dw.c
+++ b/kernel-6.1/drivers/tty/serial/8250/8250_dw.c
@@ -599,6 +599,12 @@ static int dw8250_probe(struct platform_device *pdev)
 	p->set_ldisc	= dw8250_set_ldisc;
 	p->set_termios	= dw8250_set_termios;
 
+#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
+	p->rs485_config = serial8250_em485_config;
+	uart.rs485_start_tx = serial8250_em485_start_tx;
+	uart.rs485_stop_tx = serial8250_em485_stop_tx;
+#endif
+
 	p->membase = devm_ioremap(dev, regs->start, resource_size(regs));
 	if (!p->membase)
 		return -ENOMEM;
diff --git a/kernel-6.1/drivers/tty/serial/8250/8250_dwlib.c b/kernel-6.1/drivers/tty/serial/8250/8250_dwlib.c
index f1c4c64fa..39a3a1c89 100644
--- a/kernel-6.1/drivers/tty/serial/8250/8250_dwlib.c
+++ b/kernel-6.1/drivers/tty/serial/8250/8250_dwlib.c
@@ -287,6 +287,7 @@ void dw8250_setup_port(struct uart_port *p)
 	u32 reg, old_dlf;
 
 	pd->hw_rs485_support = dw8250_detect_rs485_hw(p);
+	pd->hw_rs485_support = 0;
 	if (pd->hw_rs485_support) {
 		p->rs485_config = dw8250_rs485_config;
 		up->lsr_save_mask = LSR_SAVE_FLAGS | DW_UART_LSR_ADDR_RCVD;
diff --git a/kernel-6.1/drivers/tty/serial/8250/8250_port.c b/kernel-6.1/drivers/tty/serial/8250/8250_port.c
index 1edb0f4e3..27d2f7998 100644
--- a/kernel-6.1/drivers/tty/serial/8250/8250_port.c
+++ b/kernel-6.1/drivers/tty/serial/8250/8250_port.c
@@ -55,6 +55,14 @@
 #define DEBUG_AUTOCONF(fmt...)	do { } while (0)
 #endif
 
+#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
+#if 0
+#define DEBUG_EM485(fmt...)	printk(fmt)
+#else
+#define DEBUG_EM485(fmt...)	do { } while (0)
+#endif
+#endif
+
 /*
  * Here we define the default xmit fifo size used for each type of UART.
  */
@@ -612,6 +620,9 @@ EXPORT_SYMBOL_GPL(serial8250_rpm_put);
  */
 static int serial8250_em485_init(struct uart_8250_port *p)
 {
+#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
+	DEBUG_EM485("%s ttyS%d\n", __func__, p->port.line);
+#endif
 	if (p->em485)
 		goto deassert_rts;
 
@@ -683,14 +694,28 @@ int serial8250_em485_config(struct uart_port *port, struct ktermios *termios,
 			    struct serial_rs485 *rs485)
 {
 	struct uart_8250_port *up = up_to_u8250p(port);
-
+	int value = 0;
 	/* pick sane settings if the user hasn't */
 	if (!!(rs485->flags & SER_RS485_RTS_ON_SEND) ==
 	    !!(rs485->flags & SER_RS485_RTS_AFTER_SEND)) {
 		rs485->flags |= SER_RS485_RTS_ON_SEND;
 		rs485->flags &= ~SER_RS485_RTS_AFTER_SEND;
 	}
+	gpiod_set_value(port->rs485_term_gpio,
+ 			rs485->flags & SER_RS485_TERMINATE_BUS);
+
+#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
+	DEBUG_EM485("%s ttyS%d\n", __func__, port->line);
+#endif
+	if (up->port.rs485_de_gpio) {
+                if (up->port.rs485.flags & SER_RS485_RTS_AFTER_SEND)
+                        value = 0;
+                else
+                        value = 0;
 
+                gpiod_set_value(up->port.rs485_de_gpio, value);
+                DEBUG_EM485("%s ttyS%d gpio:%d\n", __func__, up->port.line, value);
+        }
 	/*
 	 * Both serial8250_em485_init() and serial8250_em485_destroy()
 	 * are idempotent.
@@ -1044,8 +1069,7 @@ static void autoconfig_16550a(struct uart_8250_port *up)
 	up->port.type = PORT_16550A;
 	up->capabilities |= UART_CAP_FIFO;
 
-	if (!IS_ENABLED(CONFIG_SERIAL_8250_16550A_VARIANTS) &&
-	    !(up->port.flags & UPF_FULL_PROBE))
+	if (!IS_ENABLED(CONFIG_SERIAL_8250_16550A_VARIANTS))
 		return;
 
 	/*
@@ -1425,13 +1449,22 @@ static void autoconfig_irq(struct uart_8250_port *up)
 static void serial8250_stop_rx(struct uart_port *port)
 {
 	struct uart_8250_port *up = up_to_u8250p(port);
-
+	int value = 0;
 	serial8250_rpm_get(up);
 
 	up->ier &= ~(UART_IER_RLSI | UART_IER_RDI);
 	up->port.read_status_mask &= ~UART_LSR_DR;
 	serial_port_out(port, UART_IER, up->ier);
 
+	if (up->port.rs485_de_gpio) {
+                if (up->port.rs485.flags & SER_RS485_RTS_ON_SEND)
+                        value = 0;
+                else
+                        value = 0;
+                gpiod_set_value(up->port.rs485_de_gpio, value);
+                DEBUG_EM485("%s ttyS%d gpio:%d\n", __func__, up->port.line, value);
+                return;
+        }
 	serial8250_rpm_put(up);
 }
 
@@ -1444,13 +1477,32 @@ static void serial8250_stop_rx(struct uart_port *port)
 void serial8250_em485_stop_tx(struct uart_8250_port *p)
 {
 	unsigned char mcr = serial8250_in_MCR(p);
+#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
+	int value = 0;
+
+	if (p->port.rs485_de_gpio) {
+		if (p->port.rs485.flags & SER_RS485_RTS_AFTER_SEND)
+			value = 0;
+		else
+			value = 0;
 
+		gpiod_set_value(p->port.rs485_de_gpio, value);
+		DEBUG_EM485("%s ttyS%d gpio:%d\n", __func__, p->port.line, value);
+	} else {
+		if (p->port.rs485.flags & SER_RS485_RTS_AFTER_SEND)
+			mcr |= UART_MCR_RTS;
+		else
+			mcr &= ~UART_MCR_RTS;
+		serial8250_out_MCR(p, mcr);
+		DEBUG_EM485("%s ttyS%d mcr:%02x\n", __func__, p->port.line, mcr);
+	}
+#else
 	if (p->port.rs485.flags & SER_RS485_RTS_AFTER_SEND)
 		mcr |= UART_MCR_RTS;
 	else
 		mcr &= ~UART_MCR_RTS;
 	serial8250_out_MCR(p, mcr);
-
+#endif
 	/*
 	 * Empty the RX FIFO, we are not interested in anything
 	 * received during the half-duplex transmission.
@@ -1493,7 +1545,9 @@ static void start_hrtimer_ms(struct hrtimer *hrt, unsigned long msec)
 static void __stop_tx_rs485(struct uart_8250_port *p, u64 stop_delay)
 {
 	struct uart_8250_em485 *em485 = p->em485;
-
+#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
+	DEBUG_EM485("%s ttyS%d\n", __func__, p->port.line);
+#endif
 	stop_delay += (u64)p->port.rs485.delay_rts_after_send * NSEC_PER_MSEC;
 
 	/*
@@ -1531,6 +1585,9 @@ static inline void __stop_tx(struct uart_8250_port *p)
 		 * for emptying of the shift register.
 		 */
 		if (!(lsr & UART_LSR_TEMT)) {
+#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
+			stop_delay = p->port.frame_time + 10000;
+#else
 			if (!(p->capabilities & UART_CAP_NOTEMT))
 				return;
 			/*
@@ -1541,6 +1598,7 @@ static inline void __stop_tx(struct uart_8250_port *p)
 			 * Roughly estimate 1 extra bit here with / 7.
 			 */
 			stop_delay = p->port.frame_time + DIV_ROUND_UP(p->port.frame_time, 7);
+#endif
 		}
 
 		__stop_tx_rs485(p, stop_delay);
@@ -1610,15 +1668,30 @@ static inline void __start_tx(struct uart_port *port)
 void serial8250_em485_start_tx(struct uart_8250_port *up)
 {
 	unsigned char mcr = serial8250_in_MCR(up);
-
+#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
+	int value = 0;
+#endif
 	if (!(up->port.rs485.flags & SER_RS485_RX_DURING_TX))
 		serial8250_stop_rx(&up->port);
-
+#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
+	if (up->port.rs485_de_gpio) {
+		if (up->port.rs485.flags & SER_RS485_RTS_ON_SEND)
+			value = 1;
+		else
+			value = 1;
+		gpiod_set_value(up->port.rs485_de_gpio, value);
+		DEBUG_EM485("%s ttyS%d gpio:%d\n", __func__, up->port.line, value);
+		return;
+	}
+#endif
 	if (up->port.rs485.flags & SER_RS485_RTS_ON_SEND)
 		mcr |= UART_MCR_RTS;
 	else
 		mcr &= ~UART_MCR_RTS;
 	serial8250_out_MCR(up, mcr);
+#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
+	DEBUG_EM485("%s ttyS%d mcr:%02x\n", __func__, up->port.line, mcr);
+#endif
 }
 EXPORT_SYMBOL_GPL(serial8250_em485_start_tx);
 
@@ -2382,9 +2455,9 @@ int serial8250_do_startup(struct uart_port *port)
 	if (port->irq && (up->port.flags & UPF_SHARE_IRQ))
 		up->port.irqflags |= IRQF_SHARED;
 
-	retval = up->ops->setup_irq(up);
-	if (retval)
-		goto out;
+	// retval = up->ops->setup_irq(up);
+	// if (retval)
+	// 	goto out;
 
 	if (port->irq && !(up->port.flags & UPF_NO_THRE_TEST)) {
 		unsigned char iir1;
@@ -2428,7 +2501,10 @@ int serial8250_do_startup(struct uart_port *port)
 		}
 	}
 
-	up->ops->setup_timer(up);
+	//	up->ops->setup_timer(up);
+	retval = up->ops->setup_irq(up);
+	if (retval)
+		goto out;
 
 	/*
 	 * Now, initialize the UART
@@ -2540,6 +2616,17 @@ EXPORT_SYMBOL_GPL(serial8250_do_startup);
 
 static int serial8250_startup(struct uart_port *port)
 {
+	struct uart_8250_port *up = up_to_u8250p(port);
+        int value = 0; 
+        if (up->port.rs485_de_gpio) {
+                if (up->port.rs485.flags & SER_RS485_RTS_AFTER_SEND)
+                        value = 0;
+                else
+                        value = 0;
+
+                gpiod_set_value(up->port.rs485_de_gpio, value);
+                DEBUG_EM485("%s ttyS%d gpio:%d\n", __func__, up->port.line, value);
+        }
 	if (port->startup)
 		return port->startup(port);
 	return serial8250_do_startup(port);
@@ -3451,12 +3538,12 @@ static void serial8250_console_restore(struct uart_8250_port *up)
 	unsigned int baud, quot, frac = 0;
 
 	termios.c_cflag = port->cons->cflag;
-	termios.c_ispeed = port->cons->ispeed;
-	termios.c_ospeed = port->cons->ospeed;
+	// termios.c_ispeed = port->cons->ispeed;
+	// termios.c_ospeed = port->cons->ospeed;
 	if (port->state->port.tty && termios.c_cflag == 0) {
 		termios.c_cflag = port->state->port.tty->termios.c_cflag;
-		termios.c_ispeed = port->state->port.tty->termios.c_ispeed;
-		termios.c_ospeed = port->state->port.tty->termios.c_ospeed;
+		// termios.c_ispeed = port->state->port.tty->termios.c_ispeed;
+		// termios.c_ospeed = port->state->port.tty->termios.c_ospeed;
 	}
 
 	baud = serial8250_get_baud_rate(port, &termios, NULL);
diff --git a/kernel-6.1/drivers/tty/serial/serial_core.c b/kernel-6.1/drivers/tty/serial/serial_core.c
index 19a53801f..051214f7a 100644
--- a/kernel-6.1/drivers/tty/serial/serial_core.c
+++ b/kernel-6.1/drivers/tty/serial/serial_core.c
@@ -3500,6 +3500,12 @@ int uart_get_rs485_mode(struct uart_port *port)
 	if (port->rs485_term_gpio)
 		port->rs485_supported.flags |= SER_RS485_TERMINATE_BUS;
 
+#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
+	port->rs485_de_gpio = devm_gpiod_get_optional(dev, "rs485-de",
+							GPIOD_OUT_LOW);
+	if (IS_ERR(port->rs485_de_gpio))
+		port->rs485_de_gpio = NULL;
+#endif
 	return 0;
 }
 EXPORT_SYMBOL_GPL(uart_get_rs485_mode);
diff --git a/kernel-6.1/include/linux/serial_core.h b/kernel-6.1/include/linux/serial_core.h
index 5a83db0ac..5157e59fe 100644
--- a/kernel-6.1/include/linux/serial_core.h
+++ b/kernel-6.1/include/linux/serial_core.h
@@ -580,6 +580,9 @@ struct uart_port {
 	struct serial_rs485     rs485;
 	struct serial_rs485	rs485_supported;	/* Supported mask for serial_rs485 */
 	struct gpio_desc	*rs485_term_gpio;	/* enable RS485 bus termination */
+#if defined(CONFIG_ARCH_ROCKCHIP) && defined(CONFIG_NO_GKI)
+	struct gpio_desc	*rs485_de_gpio;		/* enable RS485 de */
+#endif
 	struct serial_iso7816   iso7816;
 	void			*private_data;		/* generic platform data pointer */
 };
```
