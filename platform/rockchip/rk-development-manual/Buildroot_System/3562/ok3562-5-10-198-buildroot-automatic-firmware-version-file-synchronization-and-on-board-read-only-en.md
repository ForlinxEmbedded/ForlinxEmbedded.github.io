# OK3562 5.10.198 Buildroot Automatic Firmware Version File Synchronization and On-Board Read-Only

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/10/2025 | V1.0 | Initial release |

## Modification Method

Add the `device/forlinx/.chip/jw-release.conf` file:

```text
# JW firmware version information configuration
# NAME: firmware name identifier; change only when the firmware name needs to change
NAME="Linux ok3562 5.10.198"

# Initial version number (used only when jw-release.ver does not exist)
# Afterwards the build script increments the number automatically and records it in jw-release.ver
JW_VERSION_BASE="1.1.1"
```

Add `device/forlinx/.chip/jw-release.ver`:

```text
1.0.0
```

Each time the main rootfs is built, the script reads this file, uses the number, and automatically increments the last field before writing it back (1.0.0 -> used as V1.0.0 -> stored as 1.0.1).

Add `device/forlinx/common/post-hooks/11-jw-release.sh`:

```text
#!/bin/bash -e
source ".../post-hooks/post-helper"      # (1) Reuse the SDK hook framework (TARGET_DIR variables, logging functions)

CHIP_DIR="${RK_CHIP_DIR:-...}"           # (2) Locate the directory holding the three configuration files
[ -f "$CONF_FILE" ] || exit 0            #     Exit silently if there is no config file (other models unaffected)

# (3) Determine whether this build is packaging recovery
case "$TARGET_DIR" in *recovery*) IS_RECOVERY=1 ;; esac

# (4) Get the version number: main rootfs uses .ver and writes back +1, records .last; recovery only reads .last
if [ "$IS_RECOVERY" = "1" ]; then
    NEW_VER=$(cat "$LAST_FILE")            # recovery: align with the main firmware
else
    NEW_VER=$(cat "$VER_FILE")             # main rootfs: take the pending number
    echo "$NEW_VER" > "$LAST_FILE"
    NEXT_VER=$(echo "$NEW_VER" | awk -F. -v OFS=. '{$NF=$NF+1; print}')
    echo "$NEXT_VER" > "$VER_FILE"         # increment the last field
fi

DATE=$(date +%Y%m%d%H)                     # (5) Packaging time, same format as the customer sample (YYYYMMDDHH)

rm -f "$RELEASE_FILE"                      #     The old file is 444 and must be deleted before rewriting
{
    echo "NAME=\"$NAME\""
    echo "VERSION=\"V$NEW_VER\""
    echo "DATE=\"$DATE\""
} > "$TARGET_DIR/etc/jw-release"           #     Generate the version file (before ext4 packaging, so permissions persist into the image)
chmod 444 "$TARGET_DIR/etc/jw-release"     #     Set read-only

cat > "$TARGET_DIR/etc/init.d/S02jw-release" <<'EOF'   # (6) Generate the boot lock script
#!/bin/sh
case "$1" in
  start)
    [ -f /etc/jw-release ] && chattr +i /etc/jw-release 2>/dev/null
    ;;
esac
EOF
chmod 755 "$TARGET_DIR/etc/init.d/S02jw-release"
```

Verify on the board:

```text
cat /etc/jw-release
```

![Firmware version file on the board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3562/ok3562-5-10-198-buildroot-automatic-firmware-version-file-synchronization-and-on-board-read-only-en/1790563508260_efa210f9_3a00_457f_8b52_db2b0625d0c5.png)
