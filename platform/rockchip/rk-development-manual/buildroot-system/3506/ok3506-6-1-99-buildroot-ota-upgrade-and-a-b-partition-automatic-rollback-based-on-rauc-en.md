# OK3506 6.1.99 Buildroot OTA Upgrade and A/B Partition Automatic Rollback Based on RAUC

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/03/2026 | V1.0 | Initial release |

## Implementation

### 1. Buildroot

Enable the RAUC configuration in the graphical configuration interface:

![RAUC option in Buildroot](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782445618012_39bfd28a_2dd5_407d_bc7e_e1dcc78d43c1.png)

Modify the `parameter.txt` partitions:

```text
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(misc),0x00020000@0x00008000(boot),0x00040000@0x00028000(recovery),0x000FA000@0x00068000(rootfs_a),0x000FA000@0x00162000(rootfs_b),0x00040000@0x0025C000(oem),-@0x0029C000(userdata:grow)
```

Create the `system.conf` configuration file under `/buildroot/board/forlinx/ok3506/fs-overlay-emmc/etc/rauc/`. This file defines the hardware model and the physical mapping rules of the A/B partitions:

```text
[system]
compatible=rk3506-ok3506-v1
bootloader=uboot
mountprefix=/mnt/rauc

[keyring]
path=rauc.cert.pem

[slot.rootfs.A]
device=/dev/mmcblk0p5
type=ext4
bootname=A

[slot.rootfs.B]
device=/dev/mmcblk0p6
type=ext4
bootname=B
```

### 2. U-Boot

Modify `u-boot/board/forlinx/ok3506/ok3506.c`:

```text
#include <common.h>
#include <command.h> 
#include <dwc3-uboot.h>
#include <usb.h>
#include <dm.h>
#include <blk.h>
#include <part.h>
#include <malloc.h>
#include <memalign.h>

extern char *env_get(const char *name);
extern int env_set(const char *varname, const char *varvalue);

int rk_board_late_init(void)
{
    struct udevice *lt8912b_dev;
    u32 ret = 0;

    ret = uclass_get_device_by_name(UCLASS_I2C_GENERIC, "lt8912b", &lt8912b_dev);
    if(ret) {
        printf("%s: Cannot get lt8912b:%d\n", __func__, ret);
    }

    // RAUC countdown and rollback logic
    const char *boot_order = env_get("BOOT_ORDER");
    char *root_node = "/dev/mmcblk0p5"; // Default to slot A
    
    // Dynamically resolve the target and fallback partitions for this boot, and safely
    // read the remaining boot attempts ("lives") of the target partition from the environment
    if (boot_order) {
        char current_slot = boot_order[0]; // Slot to boot ('A' or 'B')
        char fallback_slot = (current_slot == 'A') ? 'B' : 'A'; // Fallback slot
        
        char tries_var[16];
        snprintf(tries_var, sizeof(tries_var), "BOOT_%c_LEFT", current_slot);
        
        const char *tries_str = env_get(tries_var);
        int tries = tries_str ? (int)simple_strtol(tries_str, NULL, 10) : 0;
        
        if (tries > 0) {
            printf("RAUC: Booting Slot %c (Tries left: %d)\n", current_slot, tries);

            tries--;
            char new_tries[16];
            snprintf(new_tries, sizeof(new_tries), "%d", tries);
            env_set(tries_var, new_tries);
            run_command("saveenv", 0);
            
            root_node = (current_slot == 'A') ? "/dev/mmcblk0p5" : "/dev/mmcblk0p6";
        } else {
            printf("RAUC: Tries exhausted! Slot %c is BAD. Rolling back to Slot %c\n", current_slot, fallback_slot);
            
            // Trigger rollback and change the boot order
            char new_order[8];
            snprintf(new_order, sizeof(new_order), "%c %c", fallback_slot, current_slot);
            env_set("BOOT_ORDER", new_order);
            
            // Restore the fallback partition to full boot attempts
            char fallback_tries_var[16];
            snprintf(fallback_tries_var, sizeof(fallback_tries_var), "BOOT_%c_LEFT", fallback_slot);
            env_set(fallback_tries_var, "3");
            
            // Persist the rollback result
            run_command("saveenv", 0);
            
            root_node = (fallback_slot == 'A') ? "/dev/mmcblk0p5" : "/dev/mmcblk0p6";
        }
    } else {
        printf("RAUC: BOOT_ORDER not found, defaulting to A\n");
    }

    // Append the selected root_node to bootargs and pass it to the kernel
    const char *old_bootargs = env_get("bootargs");
    if (old_bootargs) {
        char new_bootargs[1024];
        snprintf(new_bootargs, sizeof(new_bootargs), "%s root=%s rw rootwait", old_bootargs, root_node);
        env_set("bootargs", new_bootargs);
    }

    return 0;
}
```

**Core logic of the U-Boot code:**

1. **Read the state:** at boot, read `BOOT_ORDER` to determine the preferred boot partition (A or B).
2. **Decrement the boot attempts:** check the remaining tries of that partition. If greater than 0, subtract 1, run `saveenv`, and boot normally.
3. **Trigger rollback:** if tries equals 0, the partition is considered broken. `BOOT_ORDER` is changed to the fallback partition, the fallback's tries are restored to 3, the environment is saved, and the fallback partition is booted.
4. **Pass parameters:** the selected device node (for example `/dev/mmcblk0p5`) is appended dynamically to the `root=` parameter of `bootargs` and passed to the kernel.

Modify `u-boot/include/configs/ok3506.h`:

```text
/*
 * SPDX-License-Identifier:     GPL-2.0+
 *
 * Copyright (c) 2024 Rockchip Electronics Co., Ltd
 */

#ifndef __CONFIGS_FORLINX_OK3506_H
#define __CONFIGS_FORLINX_OK3506_H

#include <configs/rk3506_common.h>

#ifndef CONFIG_SPL_BUILD

#undef ROCKCHIP_DEVICE_SETTINGS
#define ROCKCHIP_DEVICE_SETTINGS \
		"stdin=serial,usbkbd\0" \
		"stdout=serial,vidconsole\0" \
		"stderr=serial,vidconsole\0" \
		"BOOT_ORDER=A B\0" \
		"BOOT_A_LEFT=3\0" \
		"BOOT_B_LEFT=3\0" \
		"bootargs=storagemedia=emmc androidboot.storagemedia=emmc androidboot.mode=normal rw rootwait earlycon=uart8250,mmio32,0xff0a0000 console=ttyFIQ0 snd_aloop.index=7 snd_aloop.use_raw_jiffies=1 androidboot.fwver=ddr-v1.04-0ac6b06a19,tee-v1.25,uboot-06/29/2026 user_debug=31\0"

#define CONFIG_SYS_MMC_ENV_DEV		0

#undef CONFIG_BOOTCOMMAND
#define CONFIG_BOOTCOMMAND RKIMG_BOOTCOMMAND
#endif

#endif /* __CONFIGS_FORLINX_OK3506_H */
```

Here `bootargs` defines the low-level runtime environment required by the Linux kernel, such as the storage medium, read/write permissions, and the log output serial port.

⚠️ **Note:** The U-Boot source is not open. Contact a sales engineer if U-Boot changes are needed.

### 3. Kernel

Enable `loop` and `ZLIB` in the graphical configuration interface:

![Enabling loop device support](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782705229003_96b1cdf9_2ad5_4ef9_bedd_c1567ccd646f.png)

![Enabling ZLIB support](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782716557384_47ca92b5_3dbc_4be0_bab8_cfd4730d9971.png)

### 4. Generate the Security Certificate Set

Choose a directory in the Ubuntu virtual machine to hold the keys:

```text
mkdir -p /home/forlinx/nas/tmp/tools/rauc-keys
cd /home/forlinx/nas/tmp/tools/rauc-keys
```

Use openssl to generate a private key and a public certificate valid for 10 years:

```text
openssl req -x509 -newkey rsa:4096 -nodes \
  -keyout rauc.key.pem -out rauc.cert.pem \
  -days 3650 -subj "/O=rk3506-test/CN=rauc-test"
```

Two key files are generated in the target directory:

![Generated key files](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782722598519_9daeb2a1_caa7_40fd_a78e_849f9314ce23.png)

### 5. Create the .raucb Upgrade Bundle

Before packaging, make sure the RAUC host tool is installed in the Ubuntu virtual machine:

```text
sudo apt install rauc
```

Prepare a folder for the files needed for packaging (the root filesystem image and the manifest file):

```text
# Create the folder
mkdir -p /home/forlinx/nas/tmp/rk3506-rauc-bundle
```

Copy the compiled filesystem into that directory and rename it to `rootfs.img`, which RAUC recognizes:

```text
cp /home/forlinx/3506/OK3506-linux-source/buildroot/output/rockchip_ok3506_emmc/images/rootfs.ext4 /home/forlinx/nas/tmp/rk3506-rauc-bundle/rootfs.img
```

Create the packaging manifest `manifest.raucm`:

```text
cat > /home/forlinx/nas/tmp/rk3506-rauc-bundle/manifest.raucm <<'EOF'
[update]
compatible=rk3506-ok3506-v1
version=1.0.0

[image.rootfs]
filename=rootfs.img
EOF
```

Digitally sign and compress the folder into a bundle:

```text
rauc --cert /home/forlinx/nas/tmp/tools/rauc-keys/rauc.cert.pem \
     --key /home/forlinx/nas/tmp/tools/rauc-keys/rauc.key.pem \
     bundle /home/forlinx/nas/tmp/rk3506-rauc-bundle \
     /home/forlinx/nas/tmp/update-1.0.0.raucb
```

After the command completes, a `.raucb` file is generated in `/home/forlinx/nas/tmp/`. It is essentially a ZLIB-compressed SquashFS virtual disk image with a digital signature attached.

![Generated raucb bundle](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782722956459_dc08ad7a_977d_4e92_bab4_1af0a2fc55ec.png)

### 6. Board Side

Because U-Boot has just been refreshed, inject the initial boot-attempt values required by RAUC:

```text
=> setenv BOOT_ORDER "A B"
=> setenv BOOT_A_LEFT 3
=> setenv BOOT_B_LEFT 3
=> saveenv
```

The U-Boot output then shows:

![U-Boot RAUC output](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782724236717_b1e2fdea_5d4c_42d3_91b5_1539d004eca2.png)

Before running the upgrade, force-unmount the background partition. The Linux automounter detects that partition B is a free ext4 disk and mounts it under `/run/media/`; to protect the filesystem, RAUC refuses to perform low-level overwrite writes on a mounted partition.

```text
umount /dev/mmcblk0p6
```

Then run the upgrade:

```text
rauc install /userdata/update-1.0.0.raucb
```

The progress bar goes from 0 to 100% and shows `Installing succeeded`.

![RAUC install progress](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782725018191_b80ba6e0_42cf_4075_8db9_fdeedcc8423e.png)

![RAUC install succeeded](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782725033678_e7eecca2_9679_4fed_b3cc_5de890cf0031.png)

Then run:

```text
root@ok3506-buildroot:/# sync
root@ok3506-buildroot:/# reboot
```

After reboot, the U-Boot output shows:

![U-Boot output after upgrade](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782725133868_1b152c82_ee1f_491a_9be5_08e6edd15012.png)

Then check with:

```text
root@ok3506-buildroot:/# cat /proc/cmdline
storagemedia=emmc androidboot.storagemedia=emmc androidboot.mode=normal  root=/dev/mmcblk0p5 rw rootwait root=/dev/mmcblk0p6 rw rootwait earlycon=uart8250,mmio32,0xff0a0000 console=ttyFIQ0 snd_aloop.index=7 snd_aloop.use_raw_jiffies=1 androidboot.fwver=ddr-v1.04-0ac6b06a19,tee-v1.25,uboot-06/29/2026 user_debug=31
```

The system has successfully entered partition B.

Verification:

First boot:

![First boot verification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782782505878_efe1bcc9_3cab_4a00_a8de_70f63d07fb4b.png)

First reboot:

![First reboot verification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782782424371_9e709814_4d27_4c20_870e_2dcc453e382a.png)

Second reboot:

![Second reboot verification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782782585719_0ec865d9_cc34_42f7_b699_e18ef283383c.png)

Third reboot:

![Third reboot verification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782782620076_6c5fd0f3_408d_4ce0_a2f0_8ef56ec1e1d5.png)

```text
root@ok3506-buildroot:/# cat /proc/cmdline
storagemedia=emmc androidboot.storagemedia=emmc androidboot.mode=normal rw rootwait earlycon=uart8250,mmio32,0xff0a0000 console=ttyFIQ0 snd_aloop.index=7 snd_aloop.use_raw_jiffies=1 androidboot.fwver=ddr-v1.04-0ac6b06a19,tee-v1.25,uboot-06/29/2026 user_debug=31 root=/dev/mmcblk0p6 rw rootwait user_debug=31
```

The system has switched from partition A to partition B.

**Application-layer usage**

1. **Confirm the upgrade succeeded.** Once the application has started and passed its self-check, you must call `rauc status mark-good`. This resets the anti-rollback counter, restoring the current partition's boot tries to the full value (3) and permanently locking this version as a known-good state.
2. **Trigger rollback on error.** RAUC rollback is based on U-Boot decrementing the boot attempts. If an application crashes or hangs but the system does not reboot, U-Boot cannot intervene. Therefore, add a watchdog mechanism at the application layer: when consecutive initialization failures or a severe hang are detected, actively issue `reboot` to trigger a hard restart. After three consecutive restarts, the underlying rollback mechanism is fully activated and automatically rolls back to the previous stable partition.

![Application-layer rollback flow](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782800174491_6d0df362_da9b_407a_8bcc_85f73067b391.png)

### 7. Practical Test

Add a new `test` folder under `$SDK/buildroot/board/forlinx/ok3506/fs-overlay-emmc/`, then compile the filesystem and upgrade using the RAUC method.

After the upgrade, save and reboot; the system has entered partition B.

![System booted into partition B](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782806247679_a5f43c69_b092_4f7d_b448_7c60cab9604f.png)

The new `test` folder is visible in the root directory.

![test folder present](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782806212519_a3daf77c_c13b_4376_93f1_40f8d3f2794b.png)

Reboot three times in a row to force a rollback to partition A.

![Rollback to partition A](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782806556340_88011598_4e0a_40d7_9ab4_b178374f9756.png)

Check for the `test` folder in the root directory.

![test folder no longer present](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-ota-upgrade-and-a-b-partition-automatic-rollback-based-on-rauc-en/1782806588940_13b00f30_e3f9_4b09_8954_d64b22741bd6.png)

The `test` folder no longer exists, confirming the switch from partition B back to partition A.

```text
root@ok3506-buildroot:/# cat /proc/cmdline
storagemedia=emmc androidboot.storagemedia=emmc androidboot.mode=normal rw rootwait earlycon=uart8250,mmio32,0xff0a0000 console=ttyFIQ0 snd_aloop.index=7 snd_aloop.use_raw_jiffies=1 androidboot.fwver=ddr-v1.04-0ac6b06a19,tee-v1.25,uboot-06/30/2026 user_debug=31 root=/dev/mmcblk0p5 rw rootwait user_debug=31
```
