# OK3568 Adapting an SPI Display

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/07/2025 | V1.0 | Initial release |

## Overview

This article provides an SPI display test.

# RK3568 - Adapting a 1.8-inch TFT Color SPI Display
```plain
Driver IC: st7735s
Display resolution: 128x160
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-adapting-an-spi-display-en/1752478272338_3b0a07d1_faeb_46f7_ac73_e49887e86faa.png)

Hardware Connections
```plain
VCC -- VCC -- Connect to the 3.3V pin on the development board
GND -- GND -- Connect to the GND pin on the development board
BL -- Backlight control -- Not controlled by software; connect to the 3.3V pin on the development board
CS -- Chip select -- Connect to the spi0_cs0 pin on the development board
DC -- Data/command control -- Connect to the GPIO3_A2 pin on the development board
RES -- Display reset -- Connect to the GPIO3_B3 pin on the development board
SCL -- SPI clock pin -- Connect to the spi0_clk pin on the development board
SDA -- SPI data pin -- Connect to the spi0_mosi pin on the development board
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-adapting-an-spi-display-en/1762311902233_45c4bb38_46b4_439f_9f21_e9940585e4cc.jpeg)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-adapting-an-spi-display-en/1762311908281_9109670b_a4f0_44af_a875_4bf63f7fb906.jpeg)
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-adapting-an-spi-display-en/1762311912383_32d4e943_55e3_4b1a_91d5_0cf6a75ae55a.jpeg)

# Modifying the Device Tree
```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
index 31ffd6024..2274b26ec 100644
--- a/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
@@ -673,7 +673,7 @@
 	rx_delay = <0x00>;
 
 	phy-handle = <&rgmii_phy1>;
-	status = "okay";
+	status = "disabled";     // Disable the Ethernet function; the &gmac1 reset pin conflicts with the spi0 dc pin
 };
 
 &mdio0 {
@@ -1813,12 +1813,15 @@
 	pinctrl-names = "default", "high_speed";
 	pinctrl-0 = <&spi0m1_cs0 &spi0m1_pins>;
 	pinctrl-1 = <&spi0m1_cs0 &spi0m1_pins_hs>;
-	status = "disabled";
+	status = "okay";
 
 	spi@0 {
-		compatible = "rockchip,spidev";
+		compatible = "sitronix,st7735r";
 		reg = <0>;
+		dc-gpios =  <&gpio3 RK_PA2 GPIO_ACTIVE_HIGH>;
+		reset-gpios = <&gpio3 RK_PB3 GPIO_ACTIVE_HIGH>;
 		spi-max-frequency = <50000000>;
+		rotation = <0>;
 	};
 };
```

# Enabling the Kernel Driver
```plain
CONFIG_FB_TFT=y
CONFIG_FB_TFT_ST7735R=y
```

# Modifying the Driver fb_st7735r.c
```diff
diff --git a/drivers/staging/fbtft/fb_st7735r.c b/drivers/staging/fbtft/fb_st7735r.c
index 9670a8989..e13625cc7 100644
--- a/drivers/staging/fbtft/fb_st7735r.c
+++ b/drivers/staging/fbtft/fb_st7735r.c
@@ -18,73 +18,49 @@
 
 static const s16 default_init_sequence[] = {
 	-1, MIPI_DCS_SOFT_RESET,
-	-2, 150,                               /* delay */
+	-2, 10,
 
 	-1, MIPI_DCS_EXIT_SLEEP_MODE,
-	-2, 500,                               /* delay */
+	-2, 120,
 
-	/* FRMCTR1 - frame rate control: normal mode
-	 * frame rate = fosc / (1 x 2 + 40) * (LINE + 2C + 2D)
-	 */
-	-1, 0xB1, 0x01, 0x2C, 0x2D,
+	-1, 0x11,
+	-2, 120,
 
-	/* FRMCTR2 - frame rate control: idle mode
-	 * frame rate = fosc / (1 x 2 + 40) * (LINE + 2C + 2D)
-	 */
+	-1, 0xB1, 0x01, 0x2C, 0x2D,
 	-1, 0xB2, 0x01, 0x2C, 0x2D,
-
-	/* FRMCTR3 - frame rate control - partial mode
-	 * dot inversion mode, line inversion mode
-	 */
 	-1, 0xB3, 0x01, 0x2C, 0x2D, 0x01, 0x2C, 0x2D,
 
-	/* INVCTR - display inversion control
-	 * no inversion
-	 */
 	-1, 0xB4, 0x07,
 
-	/* PWCTR1 - Power Control
-	 * -4.6V, AUTO mode
-	 */
 	-1, 0xC0, 0xA2, 0x02, 0x84,
-
-	/* PWCTR2 - Power Control
-	 * VGH25 = 2.4C VGSEL = -10 VGH = 3 * AVDD
-	 */
 	-1, 0xC1, 0xC5,
-
-	/* PWCTR3 - Power Control
-	 * Opamp current small, Boost frequency
-	 */
 	-1, 0xC2, 0x0A, 0x00,
-
-	/* PWCTR4 - Power Control
-	 * BCLK/2, Opamp current small & Medium low
-	 */
 	-1, 0xC3, 0x8A, 0x2A,
-
-	/* PWCTR5 - Power Control */
 	-1, 0xC4, 0x8A, 0xEE,
-
-	/* VMCTR1 - Power Control */
 	-1, 0xC5, 0x0E,
 
-	-1, MIPI_DCS_EXIT_INVERT_MODE,
+	-1, 0x36, 0xC0,
 
-	-1, MIPI_DCS_SET_PIXEL_FORMAT, MIPI_DCS_PIXEL_FMT_16BIT,
+	-1, 0xE0, 0x0F, 0x1A, 0x0F, 0x18, 0x2F, 0x28, 0x20, 0x22, 0x1F, 0x1B, 0x23, 0x37, 0x00, 0x07, 0x02, 0x10,
+	-1, 0xE1, 0x0F, 0x1B, 0x0F, 0x17, 0x33, 0x2C, 0x29, 0x2E, 0x30, 0x30, 0x39, 0x3F, 0x00, 0x07, 0x03, 0x10,
 
-	-1, MIPI_DCS_SET_DISPLAY_ON,
-	-2, 100,                               /* delay */
+	-1, 0x2A, 0x00, 0x02, 0x00, 0x82,
+	-1, 0x2B, 0x00, 0x03, 0x00, 0x83,
 
-	-1, MIPI_DCS_ENTER_NORMAL_MODE,
-	-2, 10,                               /* delay */
+	-1, 0xF0, 0x01,
+	-1, 0xF6, 0x00,
+	-1, 0x2A, 0x00, 0x02, 0x00, 0x82,
+	-1, 0x2B, 0x00, 0x01, 0x00, 0xa1,
 
-	/* end marker */
+	-1, 0x3A, 0x05,
+	-1, 0x29,
 	-3
 };
 
 static void set_addr_win(struct fbtft_par *par, int xs, int ys, int xe, int ye)
 {
+	xs=2;xe=127+2;ys=1;ye=159+1;
 	write_reg(par, MIPI_DCS_SET_COLUMN_ADDRESS,
 		  xs >> 8, xs & 0xFF, xe >> 8, xe & 0xFF);
 
@@ -161,8 +137,10 @@ static int set_gamma(struct fbtft_par *par, u32 *curves)
 
 static struct fbtft_display display = {
 	.regwidth = 8,
+	.buswidth = 8,
 	.width = 128,
 	.height = 160,
+	.bpp = 16,
 	.init_sequence = default_init_sequence,
 	.gamma_num = 2,
 	.gamma_len = 16,
```


# Application Program test2.c
```plain
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/ioctl.h>
#include <linux/fb.h>
#include <string.h>
#include <stdint.h>

int main(int argc, char *argv[]) {
    char *endptr;
    uint16_t color = 0xFFFF;  // Default color (white)
    long int num = strtol(argv[1], &endptr, 10);  // Number of pixels to fill

    // Check if arguments are passed correctly
    if (argc < 3) {
        printf("Usage: %s <num_rows> <color>\n", argv[0]);
        return 1;
    }

    // Parse color based on argv[2]
    if (strcmp(argv[2], "red") == 0) {
        color = 0xF800;  // Red: 11111 000000 00000
    } else if (strcmp(argv[2], "green") == 0) {
        color = 0x07E0;  // Green: 00000 111111 00000
    } else if (strcmp(argv[2], "blue") == 0) {
        color = 0x001F;  // Blue: 00000 000000 11111
    } else if (strcmp(argv[2], "white") == 0) {
        color = 0xFFFF;  // White: 111111 111111 11111
    } else if (strcmp(argv[2], "black") == 0) {
        color = 0x0000;  // Black: 00000 000000 00000
    } else {
        printf("Unknown color: %s. Defaulting to white.\n", argv[2]);
    }

    int fb = open("/dev/fb0", O_RDWR);
    if (fb == -1) {
        perror("Error opening framebuffer device");
        return 1;
    }

    // Get display properties
    struct fb_var_screeninfo vinfo;
    if (ioctl(fb, FBIOGET_VSCREENINFO, &vinfo)) {
        perror("Error reading variable information");
        close(fb);
        return 1;
    }

    int width = vinfo.xres;
    int height = vinfo.yres;
    int bpp = vinfo.bits_per_pixel; // Bytes per pixel

    printf("Screen resolution: %dx%d\n", width, height);
    printf("Color depth: %d bpp\n", bpp);

    // Map the framebuffer memory
    size_t framebuffer_size = width * height * 2;
    uint16_t *framebuffer = mmap(NULL, framebuffer_size, PROT_READ | PROT_WRITE, MAP_SHARED, fb, 0);
    if (framebuffer == MAP_FAILED) {
        perror("Error mapping framebuffer memory");
        close(fb);
        return 1;
    }

    // Fill the background color
    for (int y = 0; y < num; y++) {
        framebuffer[y] = color;
    }

    // Unmap and close the file
    munmap(framebuffer, framebuffer_size);
    close(fb);

    return 0;
}
```

# Test and Verification
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-adapting-an-spi-display-en/1762311389993_7668ebac_4512_40bf_9292_9b497a5075d1.png)

# Display Result
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/spi/ok3568-adapting-an-spi-display-en/5fcbe06176fc4c96827d1b6693d24ad5.png)

# Attached Patches
[spi_lcd_linux_driver.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2025/patch/40395721/1762313330247-6a1e79b6-7e67-4a59-b3d7-e5d1d37c75b4.patch)
