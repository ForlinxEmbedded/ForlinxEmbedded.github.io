# OK3588 5.10.209 Reading Files from Storage Devices in the U-Boot Stage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/10/2025 | V1.0 | Initial release |

## Overview

This document briefly describes how to read the contents of files from storage devices in the U-Boot console.

Common storage devices include eMMC, TF cards, and USB drives. Although their initialization subsystems differ, all of these common storage devices can be read from and written to in the U-Boot console, as described below.

## I. Entering the U-Boot Console

Press Space or Ctrl+C during the U-Boot startup stage to enter the console.

```c
Hit key to stop autoboot('Spacebar'):  0 
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
---------------------------------------------
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
---------------------------------------------
=> 
```

## II. Reading and Writing MMC Devices

1. Run `mmc list` to view the current MMC controllers. These controllers are defined by the device tree: 0 is eMMC and 1 is the TF card.

```c
=> mmc list        // View the currently initialized MMC controllers
mmc@fe2c0000: 1
mmc@fe2e0000: 0 (eMMC)Device 'mmc@fe2c0000': seq 1 is in use by 'mmc@fe2c0000'

mmc@fe2c0000: 1Device 'mmc@fe2e0000': seq 0 is in use by 'mmc@fe2e0000'

mmc@fe2e0000: 0

=》
```

2. Run `mmc dev` to switch the initialized MMC device.

```plain
=> mmc dev 0                 // Switch to eMMC
switch to partitions #0, OK
mmc0(part 0) is current device

=> mmc dev 1                 // Switch to the TF card
switch to partitions #0, OK
mmc0(part 0) is current device
```

3. Run `mmc info` to view information about the selected MMC device.

```c
=> mmc info                  // eMMC device information
Device: mmc@fe2e0000
Manufacturer ID: 15
OEM: 100
Name: CJTD4 
Timing Interface: HS400 Enhanced Strobe
Tran Speed: 200000000
Rd Block Len: 512
MMC version 5.1
High Capacity: Yes
Capacity: 58.2 GiB
Bus Width: 8-bit DDR
Erase Group Size: 512 KiB
HC WP Group Size: 8 MiB
User Capacity: 58.2 GiB WRREL
Boot Capacity: 4 MiB ENH
RPMB Capacity: 4 MiB ENH

=> mmc info                  // TF card device information
Device: mmc@fe2c0000
Manufacturer ID: 3
OEM: 5344
Name: SL16G 
Timing Interface: Legacy
Tran Speed: 52000000
Rd Block Len: 512
SD version 3.0
High Capacity: Yes
Capacity: 14.8 GiB
Bus Width: 4-bit
Erase Group Size: 512 Bytes
```

4. View the eMMC partitions.

```c
=> mmc part

Partition Map for MMC device 0  --   Partition Type: EFI

Part    Start LBA       End LBA         Name
        Attributes
        Type GUID
        Partition GUID
  1     0x00004000      0x00005fff      "uboot"
        attrs:  0x0000000000000000
        type:   da7a0000-0000-400e-8000-214900006be8
        guid:   ae050000-0000-417a-8000-728a000054cf
  2     0x00006000      0x00007fff      "misc"
        attrs:  0x0000000000000000
        type:   c10f0000-0000-4668-8000-6c1900007940
        guid:   be6b0000-0000-4a6b-8000-70c100005f18
  3     0x00008000      0x00027fff      "boot"
        attrs:  0x0000000000000000
        type:   946c0000-0000-4d20-8000-2b9000005e74
        guid:   7a3f0000-0000-446a-8000-702f00006273
  4     0x00028000      0x00067fff      "recovery"
        attrs:  0x0000000000000000
        type:   bc230000-0000-4e14-8000-4c160000636c
        guid:   29230000-0000-4740-8000-142700003382
  5     0x00068000      0x00077fff      "backup"
        attrs:  0x0000000000000000
        type:   a27b0000-0000-4215-8000-741300004910
        guid:   54020000-0000-4b46-8000-012600007773
  6     0x00078000      0x01c77fff      "rootfs"
        attrs:  0x0000000000000000
        type:   ad6f0000-0000-4f68-8000-7aef00003f49
        guid:   614e0000-0000-4b53-8000-1d28000054a9
  7     0x01c78000      0x01cb7fff      "oem"
        attrs:  0x0000000000000000
        type:   442c0000-0000-4f46-8000-6a1200006dfd
        guid:   9e6d0000-0000-4444-8000-49c700005156
  8     0x01cb8000      0x039cffde      "userdata"
        attrs:  0x0000000000000000
        type:   d1160000-0000-495b-8000-03e400006c15
        guid:   8c3e0000-0000-4a17-8000-223800001a18
```

5. View the files in the file system.

```c
=> ext4ls mmc 0:6
<DIR>       4096 .
<DIR>       4096 ..
<DIR>      16384 lost+found
<SYM>          7 bin
<DIR>       4096 boot
<DIR>       4096 dev
<DIR>       8192 etc
<DIR>       4096 home
<SYM>          7 lib
<DIR>       4096 media
<DIR>       4096 mnt
<DIR>       4096 opt
<DIR>       4096 proc
<DIR>       4096 root
<DIR>       4096 run
<SYM>          8 sbin
<DIR>       4096 snap
<DIR>       4096 srv
      2147483648 swapfile
<DIR>       4096 sys
<DIR>       4096 tmp
<DIR>       4096 usr
<DIR>       4096 var
<DIR>       4096 oem
<DIR>       4096 userdata
```

6. Read the contents of `Hello.txt` under `home/forlinx` in the file system.

```plain
=> ext4ls mmc 0:6 home/forlinx        // Confirm the file exists
<DIR>       4096 .
<DIR>       4096 ..
              14 Hello.txt
              
=> bdinfo                  // Determine the available DDR range
arch_number = 0x00000000
boot_params = 0x00000000
DRAM bank   = 0x00000000      // Small DDR block, possibly reserved by the system; do not modify
-> start    = 0x00200000
-> size     = 0x08200000
DRAM bank   = 0x00000001      // Safe usable area
-> start    = 0x09400000
-> size     = 0xE6C00000
baudrate    = 115200 bps
TLB addr    = 0xEFFF0000
relocaddr   = 0xEDC1F000
reloc off   = 0xEDA1F000
irq_sp      = 0xEB9FA580
sp start    = 0xEB9FA580
Early malloc usage: 3600 / 80000
fdt_blob = 0000000008300000
              
=> ext4load mmc 0:6 0xA0000000  /home/forlinx/Hello.txt // Load the file into an available memory address
14 bytes read in 5 ms (2 KiB/s)
 
=> md.b 0xA0000000 0x10  // Display the contents at that memory address
a0000000: 48 69 2c 20 46 4f 52 4c 49 4e 58 21 21 0a ff fe    Hi, FORLINX!!...
```

7. There are two ways to modify file system contents (this requires `ext4write` support. To prevent the file system from being tampered with during the U-Boot stage, this command is not enabled by default in U-Boot; it can be enabled if needed).

The first method is replacement modification: an already-modified file from another storage device can be downloaded into the file system with `ext4load`.

```plain
// First, load the file data from another storage device into memory
ext4write mmc 0:6 0xA0000000 /home/forlinx/Hello.txt 0xe 
```

The second method is interactive modification: directly edit the data loaded into memory (this is more cumbersome, because the data has to be modified character by character).

```c
=> mm.b 0xA0000000
A0000000: 48 ?                        // This means the current value at address 0xA0000000 is 0x48 (ASCII 'H').
                                                                            // You can enter a new hexadecimal value and press Enter.
                                                                            
For example, change "Hi, FORLINX!!" to "Hi!\n":

=> mw.b 0xA0000000 0x48
=> mw.b 0xA0000001 0x69
=> mw.b 0xA0000002 0x21
=> mw.b 0xA0000003 0x0A 
=> md.b 0xA0000000 0x20                                
a0000000: 48 69 21 0a 46 4f 52 4c 49 4e 58 21 21 0a ff fe    Hi!.FORLINX!!...
=> ext4write mmc 0:6 0xA0000000 /home/forlinx/Hello.txt 0xe
```

## III. Reading File Contents from a USB Device

The procedure is the same as for eMMC, except that the USB subsystem must be initialized first.

```c
=> usb start            // Initialize the USB subsystem
starting USB...
Bus usb@fc000000: usb maximum-speed not found
Register 2000140 NbrPorts 2
Starting the controller
USB XHCI 1.10
Bus usb@fc800000: USB EHCI 1.00
Bus usb@fc840000: USB OHCI 1.0
Bus usb@fc880000: USB EHCI 1.00
Bus usb@fc8c0000: USB OHCI 1.0
Bus usb@fcd00000: usb maximum-speed not found
Failed to get USB PHY0 for usb@fcd00000
Port not available.
Bus usb@fc400000: usb maximum-speed not found
Register 2000140 NbrPorts 2
Starting the controller
USB XHCI 1.10
scanning bus usb@fc000000 for devices... 1 USB Device(s) found
scanning bus usb@fc800000 for devices... 2 USB Device(s) found
scanning bus usb@fc840000 for devices... 1 USB Device(s) found
scanning bus usb@fc880000 for devices... 1 USB Device(s) found
scanning bus usb@fc8c0000 for devices... 1 USB Device(s) found
scanning bus usb@fc400000 for devices... 1 USB Device(s) found
       scanning usb for storage devices... 1 Storage Device(s) found
       
       
=> fatls usb 0               // List the contents of the USB drive
            System Volume Information/
       16   sram_code.bin
=> fatload usb 0:1 0xA0000000 sram_code.bin   // Load the file into memory
reading sram_code.bin
16 bytes read in 23 ms (0 Bytes/s)

=>=> md.b 0xA0000000 0x10 // Display the contents at that memory address, same as above
a0000000: 80 5a a5 d2 01 09 80 d2 01 00 00 f9 c0 03 5f d6    .Z............_.

```

The methods above read storage data through the U-Boot console. However, writing is not permitted in the console, otherwise the file system would not be secure. The same APIs can also be called from the U-Boot source code to read data, and `ext4write` can be called directly to write data.
