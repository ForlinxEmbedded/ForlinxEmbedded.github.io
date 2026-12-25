# OK3588-C Screen Rotation and Touch Flip - Application Note_V1.0

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.

Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## Application Scope

This document mainly applies to the Android 12.0 operating system on the Forlinx OK3588 platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 04/11/2023 | V1.0 | Initial Version |

## Screen Rotation

Modify the `device/rockchip/rk3588/BoardConfig.mk` file in the SDK:

```plain
SF_PRIMARY_DISPLAY_ORIENTATION := 0/90/180/270
```

- `0`: Landscape
- `90`: Rotate 90 degrees clockwise
- `180`: Rotate 180 degrees clockwise
- `270`: Rotate 270 degrees clockwise

Taking a 90-degree screen rotation as an example, modify the file as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3588-c/OK3588-C_Android_12_Screen_Rotation_and_Touch_Flip_Application_Note/screen_rotation_90.png)

Perform a full build:

```plain
forlinx@ubuntu20:~/3588/OK3588-android-source$ ./forlinx.sh all
```

After the build completes, the `update.img` image will be generated in the `rockdev/Image-ok3588_c` directory.

> **Note:** Multi-display is not supported after screen rotation, and the screen to be rotated must be set as the primary display in U-Boot. For example, to rotate the screen connected to the `hdmi0` interface, modify the configuration as shown below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3588-c/OK3588-C_Android_12_Screen_Rotation_and_Touch_Flip_Application_Note/uboot_primary_display.png)

## Touch Flip

Modify the device tree file `kernel-5.10/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi`.

The example below shows how to flip the `mipi0` touch panel by 90 degrees:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3588-c/OK3588-C_Android_12_Screen_Rotation_and_Touch_Flip_Application_Note/mipi0_touch_flip.png)

Parameter description:

- `touchscreen-size-x`: X-axis coordinate
- `touchscreen-size-y`: Y-axis coordinate
- `touchscreen-inverted-x`: Invert the X-axis coordinate
- `touchscreen-inverted-y`: Invert the Y-axis coordinate
- `touchscreen-swapped-x-y`: Swap the X-axis and Y-axis coordinates
