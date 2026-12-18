# OK3576 Android 14 TP2815 AHD Adaptation and Camera Interface Support

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 17/12/2026 | V1.0 | Initial release |

## 1. Overview

The original camera path of OK3576 was MIPI CSI directly connected to the OV13855. This guide describes adapting the TP2815 adapter module and implementing desktop camera interface support.

The overall changes are divided into three parts:

1. Device tree `OK3576-C-cam.dtsi`
2. Kernel configuration (`rockchip_defconfig` and `OK3576-C-android.config`)
3. Cropping the video modes supported by TP2855

**Note:** the TP2815 module must be connected and powered on before booting; otherwise, after adding the TP2815 configuration to the kernel, the board will reboot continuously and cannot enter the system normally.

**Application note:** the camera app on the desktop only has a single camera preview. You can use it to check the camera preview display and the TP2815 adaptation; generally, if TP2815 can be previewed, it is working.

## 2. Device Tree Adaptation

Modification description: the camera module adapted here is TP2815. Because the register operations and video path logic of TP2815 and TP2855 are completely identical, the driver code classifies TP2815 as CHIP_TP2855 after detecting its chip ID. Both share the same driver (`techpoint_tp2855.c`). Therefore, adapting TP2815 is identical to adapting TP2855, and configuration and usage are unified under the TP2855 driver.

### 1. Changing the Remote Endpoint of the MIPI Endpoint

```bash
diff --git a/arch/arm64/boot/dts/rockchip/OK3576-C-cam.dtsi b/arch/arm64/boot/dts/rockchip/OK3576-C-cam.dtsi
index 2bc7ce700..0b8412a75 100644
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-cam.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-cam.dtsi
@@ -26,7 +26,7 @@ port@0 {
 
             mipi_in_ucam0: endpoint@1 {
                 reg = <1>;
-				remote-endpoint = <&cam1_ov13855_out>;
+				remote-endpoint = <&cam1_tp2855_out>;
                 data-lanes = <1 2 3 4>;
             };
         };

```

The YUV422 (UYVY) image output by TP2815 enters `rkcif` through this CSI path.

### 2. Removing the VCM Motor

Change the node status of the DW9763 focus motor from `okay` to `disabled`. TP2855 is a decoder chip and does not involve lens focus, so `lens-focus` is no longer referenced.

```bash
diff --git a/arch/arm64/boot/dts/rockchip/OK3576-C-cam.dtsi b/arch/arm64/boot/dts/rockchip/OK3576-C-cam.dtsi
index 2bc7ce700..0b8412a75 100644
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-cam.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-cam.dtsi
@@ -49,7 +49,7 @@ &i2c3 {
 
     cam1_dw9763: cam1-dw9763@c {
         compatible = "dongwoon,dw9763";
-		status = "okay";
+		status = "disabled";
         reg = <0x0c>;
         rockchip,vcm-max-current = <120>;
         rockchip,vcm-start-current = <20>;

```

### 3. Adding the tp2855 Node

Change `cam1_ov13855@36` to `cam1_tp2855@44`:

```bash
cam1_tp2855: cam1-tp2855@44 {
        compatible = "techpoint,tp2855";
        status = "okay";
        reg = <0x44>;

        clocks = <&cru CLK_MIPI_CAMERAOUT_M2>;
        clock-names = "xvclk";
        pinctrl-names = "default";
        pinctrl-0 = <&cam_clk2m0_clk2>;

        power-gpios = <&gpio99 1 GPIO_ACTIVE_HIGH>;
        reset-gpios = <&gpio99 0 GPIO_ACTIVE_LOW>;

        rockchip,camera-module-index = <0>;
        rockchip,camera-module-facing = "back";
        rockchip,camera-module-name = "NC";
        rockchip,camera-module-lens-name = "NC";

        port {
            cam1_tp2855_out: endpoint {
                remote-endpoint = <&mipi_in_ucam0>;
                data-lanes = <1 2 3 4>;
            };
        };
    };
```

### 4. CIF Configuration Adjustment

Add `rockchip,android-usb-camerahal-enable;` to the `&rkcif` node to allow the Android USB Camera HAL to participate in this CIF node.

```bash
 &rkcif {
     status = "okay";
+	rockchip,android-usb-camerahal-enable;
 };
 
```

Change `&rkcif_mipi_lvds_sditf` from `okay` to `disabled`, so it does not use the MIPI/LVDS sditf path and only keeps the CIF MIPI input.

```bash
&rkcif_mipi_lvds_sditf {
-	status = "okay";
+	status = "disabled";

    port {
        mipi_lvds_sditf: endpoint {
            remote-endpoint = <&isp_vir0>;
        };
    };
};
```

## 3. Kernel Configuration

Add `CONFIG_VIDEO_TECHPOINT=y` at the end of `kernel/configs/OK3576-C-android.config`

```bash
diff --git a/kernel/configs/OK3576-C-android.config b/kernel/configs/OK3576-C-android.config
index 2c7198c65..07129bf55 100644
--- a/kernel/configs/OK3576-C-android.config
+++ b/kernel/configs/OK3576-C-android.config
@@ -26,3 +26,5 @@ CONFIG_CAN=y
 CONFIG_CANFD_RK3576=y
 
 CONFIG_USB_SERIAL_EXAR=y
+
+CONFIG_VIDEO_TECHPOINT=y
```

## 4. Possible Problems

Symptom: when a customer uses their own app to call the AHD camera, after running for a period of time it freezes and the screen goes black.

Explanation: the techpoint driver has two locks:

- Global static lock `reg_sem` (`techpoint_dev.c`), used to serialize chip register reads/writes
- Per-device lock `techpoint->mutex`, used for V4L2 control and stream operations

The original code mixed the two locks with inconsistent locking order, resulting in an **ABBA deadlock**:

- The detection thread (`tp2855_get_channel_input_status`) path is: first `reg_sem`, then `techpoint->mutex`
- The `techpoint_stream()` -> `techpoint_stop_video_stream()` path is: first `techpoint->mutex`, then `kthread_stop()` to wait for the detection thread to exit

Both sides wait for the lock held by the other, causing a deadlock.

Modification:

1. `tp2855_get_channel_input_status()`: remove the internal `mutex_lock(&techpoint->mutex)`. All callers already hold `reg_sem`, which itself guarantees serialization of register access, so there is no need to take the device lock.
2. `tp2855_set_quick_stream()`: also remove the internal `techpoint->mutex`; the caller `techpoint_set_quick_stream()` is responsible for holding the lock.
3. `techpoint_set_quick_stream()`: explicitly add `mutex_lock/unlock(&reg_sem)` before and after calling `tp2855_set_quick_stream()`, consistent with the detection thread's locking.
4. `techpoint_start_video_stream()`: add `reg_sem` protection when writing `common_reg_list` after `auto_detect_channel_fmt()` to avoid concurrency with the detection thread or other register access.

The fixed locking order is unified as `reg_sem -> techpoint->mutex`, with no more cycles.

```bash
diff --git a/drivers/media/i2c/techpoint/techpoint_dev.c b/drivers/media/i2c/techpoint/techpoint_dev.c
index 5692fbc34..fcef6f8ec 100644
--- a/drivers/media/i2c/techpoint/techpoint_dev.c
+++ b/drivers/media/i2c/techpoint/techpoint_dev.c
@@ -404,8 +404,12 @@ void techpoint_get_vc_hotplug_inf(struct techpoint *techpoint,
 
 void techpoint_set_quick_stream(struct techpoint *techpoint, u32 stream)
 {
-	if (techpoint->chip_id == CHIP_TP2855)
+	if (techpoint->chip_id == CHIP_TP2855) {
+		/* reg_sem serializes chip register access, as in detect thread */
+		mutex_lock(&reg_sem);
         tp2855_set_quick_stream(techpoint, stream);
+		mutex_unlock(&reg_sem);
+	}
 }
 
 int techpoint_start_video_stream(struct techpoint *techpoint)
@@ -419,9 +423,11 @@ int techpoint_start_video_stream(struct techpoint *techpoint)
     mutex_unlock(&reg_sem);
 
     auto_detect_channel_fmt(techpoint);
+	mutex_lock(&reg_sem);
     ret = techpoint_write_array(techpoint->client,
                     techpoint->cur_video_mode->common_reg_list,
                     techpoint->cur_video_mode->common_reg_size);
+	mutex_unlock(&reg_sem);
     if (ret) {
         dev_err(&client->dev,
             "%s common_reg_list failed", __func__);
```

```bash
diff --git a/drivers/media/i2c/techpoint/techpoint_tp2855.c b/drivers/media/i2c/techpoint/techpoint_tp2855.c
index 52275b230..d6355d4a4 100644
--- a/drivers/media/i2c/techpoint/techpoint_tp2855.c
+++ b/drivers/media/i2c/techpoint/techpoint_tp2855.c
@@ -207,10 +207,16 @@ int tp2855_get_channel_input_status(struct techpoint *techpoint, u8 ch)
     struct i2c_client *client = techpoint->client;
     u8 val = 0;
 
-	mutex_lock(&techpoint->mutex);
+	/*
+	 * All callers already hold reg_sem, which serializes register
+	 * access. Do not take techpoint->mutex here: the detect thread
+	 * locks reg_sem -> techpoint->mutex, while techpoint_stream() ->
+	 * techpoint_stop_video_stream() locks techpoint->mutex and then
+	 * waits in kthread_stop() for this thread to exit. That is a
+	 * classic ABBA deadlock.
+	 */
     techpoint_write_reg(client, PAGE_REG, ch);
     techpoint_read_reg(client, INPUT_STATUS_REG, &val);
-	mutex_unlock(&techpoint->mutex);
     dev_dbg(&client->dev, "input_status ch %d : %x\n", ch, val);
 
     return (val & INPUT_STATUS_MASK) ? 0 : 1;
@@ -584,7 +590,7 @@ int tp2855_set_quick_stream(struct techpoint *techpoint, u32 stream)
 {
     struct i2c_client *client = techpoint->client;
 
-	mutex_lock(&techpoint->mutex);
+	/* caller (techpoint_set_quick_stream) holds reg_sem */
     if (stream) {
         techpoint_write_reg(client, 0x40, 0x8);
         techpoint_write_reg(client, 0x23, 0x0);
@@ -593,7 +599,6 @@ int tp2855_set_quick_stream(struct techpoint *techpoint, u32 stream)
         techpoint_write_reg(client, 0x23, 0x2);
         usleep_range(40 * 1000, 50 * 1000);
     }
-	mutex_unlock(&techpoint->mutex);
 
     return 0;
 }

```
