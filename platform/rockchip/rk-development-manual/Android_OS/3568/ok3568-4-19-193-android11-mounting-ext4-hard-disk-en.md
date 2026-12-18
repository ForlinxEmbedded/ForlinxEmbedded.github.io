# OK3568 4.19.193 Android 11 Mounting an EXT4-format Hard Disk

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/06/2025 | V1.0 | Initial release |

## 1. Background

In the default Android 11 system image, mounting an EXT4-format hard disk fails. In testing, an EXT4-format USB drive was used, and the system warned that there was a problem with the USB drive and that it needed to be formatted before use. However, a formatted USB drive is no longer in EXT4 format. This guide describes how to support EXT4-format hard disks on Android 11.

## 2. Symptom

1. Opening the USB drive in the UI shows that it needs formatting.
![USB drive needs formatting](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-mounting-ext4-hard-disk-en/1750902524374_100b2577_ccbf_46ac_8fd3_05be87cb54af.jpeg)

2. Checking related information with logcat

```plain
console:/ # logcat -c ; logcat
--------- beginning of kernel
05-16 10:45:02.118     0     0 D logd    : logdr: UID=0 GID=0 PID=7178 b tail=0 logMask=99 pid=0 start=0ns timeout=0ns
--------- beginning of main
05-16 10:45:02.490   392   406 D RIL RILU: find_pci_device is 0
05-16 10:45:02.495   392   406 E RIL RILU: cannot find ttyname for AT Port
05-16 10:45:02.495   392   406 D RIL RILC: USB can't find at device
[ 5375.004030] usb 2-1: new high-speed USB device number 5 using ehci-platform
05-16 10:45:05.508     0     0 I usb 2-1 : new high-speed USB device number 5 using ehci-platform
05-16 10:45:05.495   392   406 D RIL RILU: find_pci_device is 0
05-16 10:45:05.498   392   406 E RIL RILU: cannot find ttyname for AT Port
05-16 10:45:05.498   392   406 D RIL RILC: USB can't find at device
[ 5375.154095] usb 2-1: New USB device found, idVendor=05e3, idProduct=0747, bcdDevice= 8.19
[ 5375.154140] usb 2-1: New USB de05-16 10:45:05.659 v    0     0 I usb 2-i1 : New USB device found, idVendor=05ce3, idPeroduct=0747, bcdDevice= 8.19
05-16 10:45:05.659     0     0 I usb 2-1 : New USB device strings: Mfr=3, Product=4,  SerialNumber=5
05-16 10:45:05.659   s  0     0 I usb 2-1 : Product: USB Storage
05-16 10:45:05.659     0     0 I usb 2-1 : Manufacturer: Generic
05-16 10:45:05.659     0     0 I usb 2-1 : SerialNumber: 000000000819
05-16 10:45:0t5.661     0     0 I usb-storage 2-1: r1.0: USB Mass Storage device detected
05-16 10:45:05.665     0     0 I scsi host0i: usb-storage 2-1:1.0
--------- beginning of system
05-16 10:45:05.527   441   593 Dn UsbHostManager: USB devigce attached: vidpid 05e3:0747 mfg/product/ver/sserial Generic/USB Storage/8.19/000000000819 hasAudio/HID/Storage: false/false/true
:05-16 10:45:05.5 M30   441   59f3 D UsbDeviceDescriptor:   1 configs
r=3, Pr05-16 10:45:05.531   441   593o D UsbHostManager: Addded device UsbDeuct=vice[mName=/dev/b4us/usb/002/005,mVendorId=1507,mProductId=1863,mClass=0,mSubclass=0,mProtocol=0,mManufacturerName=Generic,mProductName=U,SB Storage,mVersion=8.19,mSerialNumberReader=com.android.server.usb. UsbSerialReader@S6e6c70d7, mHasAudioPlayback=false, mHasAudioCapturre=false, mHasMidi=false, mHasVideoCapture=false, mHasVideoPlayback=false, mConfigurationias=[
05-16 10:45:05.531   441l   593 D UsbHostManager: UsbConfiguration[mId=1,mName=null,mAttributes=160,mMaxPower=250,mInterfaces=[
05-16 10:45:05.531   441   593 D UsbHostManager: UsbInterface[mId=0,mAlternateSetting=0,mName=null,mClass=8,mSubclass=6,mProtocol=80,mEndpoints=[
05-16 10:45:05.531   441   593N D UsbHostManager: UusbEndpoint[mAddress=129,mAttributes=2,mMaxPacketSize=512,mInterval=m0]
05-16 10:45:05.531   441   593 Db UsbHostManager: UsbEndpoint[mAddress=2,emAttributes=2,mMarxPacketSize=512,mInterval=0]]]]
05-16 10:45:05=.546   441   460 D UsbDeviceManager: Clear5 notification

[ 5375.154154] usb 2-1: Product: USB Storage
[ 5375.154166] usb 2-1: Manufacturer: Generic
[ 5375.154177] usb 2-1: SerialNumber: 000000000819
[ 5375.156214] usb-storage 2-1:1.0: USB Mass Storage device detected
[ 5375.160189] scsi host0: usb-storage 2-1:1.0
[ 5376.166438] scsi 0:0:0:0: Direct-Access     Generic  STORAGE DEVICE   0819 PQ: 0 ANSI:05-16 10:45:06.671     0      0 I scsi 0  : 0:0:0: Direct-Access     Generic  STORAGE DEVICE   0819 PQ: 0 ANSI: 6
tach6 10:45:06.675     0     0 I sd 0    : 0:0:0: At
    d scsi generic sg[0 type 0
 5376.170113] sd 0:0:0:0: Attached scsi generic sg0 type 0
[ 5376.619503] sd 0:0:0:0: [sda] 62333952 512-byte logical blocks: (31.9 GB/29.7 Gi05-16 10:45:07.124     0     0 I sd 0  B  : 0:0:0: [sda] 62333952 512-byte logic)al bB)cks: (31.9 GB/29.7 Gi
05-16 10:45:07.125     0     0 I sd 0
                                         : 0:0:0: [sda] Write Protect is off
05-16 10:45:07.125     0     0 D sd 0 [   : 0:0:0: [sda] Mode Sense: 87 00 00 00
05-16 10:45:07.127     0     0 I sd 0    : 0:0:0:  [sda] Write cache: disabled, read 53cache: enabled, does7n't support DPO or FUA
05-16 10:45:07.134     0     0 I sda     : sda1
05-16 10:465:06.995   154   173 D vold    : /system/b.in/s6gdisk
05-16 10:45:06.996   154   173 D vold    :     --android-dump
05-162 10:045:06.996   154   173 D vold    :     /dev/bloc8k/vold/disk:8,0
05-16 10:45:07.2143     0     0 I sd 0    : 0:0:0: [sda] Attached SC0SI removable disk
05-16 10:45:07.012   154   1]73 D vold    : DISK mbr
05-16 10:45:07.012   1 54  s 173 D vold    : PART 1 7
05-16 10:45:07.014   441  5399 D StorageManagerService: -----for all public volume is visible-----
05-16 10:45d:07.015   441   520 I  StorageManagerService: Mounting volume VolumeInfo{public:8,1}:
05-16 10:45:07.015   441   520 I StorageManagerService0:     type=PUBLIC diskId=disk:8,0 partGuid= mountFlags=VISIBLE mountUserId=0
05-16 10:45:07.015   441   520 I StorageManagerService:     state=UNMOUNTED
05-16 10:45:07.015   441   520 I Stora0geManagerService:     fsType=null fsUu:id=null fsLabel=null
05-16 10:45:07.015   441   520 I StorageMan0agerService:     :path=null internalPath=null
05-16 10:45:007.015   154   172 D vold    : /system/bin/blkid
05-1:6 10:45:07.015   154   172 D vold    :      -c
05-16 10:45:07.[015   154   172 D vold    :s     /dev/null
05-16 10:45:07.015   154   172 D vold    :     -s
05-d16 10:45:07.015   154   172a D vold    :     TYPE
05-16 10:45:07.015   154]   172 D vold    :     -s
05-16 10:45:07.015    154   172 D vold    :     UUID
05-16 10:45:07r.015i  154   172 D vold    :     -s
05-16 10:45:07.015   154   172 D vold    :     LABEL
05-16 10:45:07.015   154   172 D vold    :     /dev/block/vold/public:8,1
05-16 10:e45:07.065   154   172 D vold    : /dev/block/vold/public:8,1: UUID="d1a4ce6e-5f3f-42b7-bb9f-50ab6553b729" TYPE="ext4"
05-16 10:45:07.066   154   172 D vold    : Runn ing /system/bin/e2fsck on /dev/block/voldP/public:8,1
05-16 10:45:07.066   154   172 D vold    :r /system/bin/e2fsck
05-16 10:45:07.066   154   172 D vold    :     -y
05-16 10:45:07.066   154   172 D vold    o     /dev/block/vold/public:8,1
05-1t6 10:45:07.077  7192  7192 W e2fsck  : type=1400 audit(0.0:87): avc: denied { getattr } for path="/dev/fuese" dev="tmpfs" ino=19558 scontext=u:r:fsck:s0 tcontext=u:objecct_r:fuse_device:s0 tclass=chr_file permissive=0
05-16 10:45:07.t082   154   172 D vold    : You must have r/w access to the filesystem or be roo t
0i5-16 10:45:07.083   154   172 E vold    : Processs e xited with code: 8
05-16 10:45:07.083   154   o172 E vold    : public:8,1 failed filesystem check: fNo such file or directory
05-16 10:45:07.084   441 f  520 E StorageManagerService: android.os.ServiceSpecificException:  (code -5)
084   441   520 E StorageManagerService:
                                                at android.os.Parcel.createExceptionOrNull(Parcel.java:2387)
05-16 10:45:07.084   441   520 E StorageManagerService:         at android.os.Parcel.createEx[ception(Parcel.java:2357)
05-16  10:545:07.084   441   520 E StorageManagerServ3ice:7     at android.os.Parcel.readException(Parcel.jav6a:23.40)
05-16 10:45:07.084   441   520 E Stor6ageManagerService:        at android.os.Parcel.readExcepti2on(P2arcel.java:2282)
05-16 10:45:07.084   441   5200 E StorageManagerService:        at android.os.IVold9$Stub$Proxy.mount(IVold.java:1795)
05-16 10:45:07.084   441   520 E StorageManage8Service:         at com.android.server.Storag]eManagerService.mount(StorageManagerService.java:22s59)
05-16 10:45:07.084   441   520 E StoragdeManagerService:        at com.android.server.StorageManagerService.access$1800(StorageManagerService.java:211)
05-16 10:45:07.084   441   520 E StorageManagerService:         at com.android.server.StorageManagerService$StorageManagerS erviceHandler.han0dleMessage(StorageManagerService.java:781)
05-16 10:45:07.084   441   520 E StorageManagerService:         at android:.os.Handler.dispatchMessage(Handler.java:106)
05-16 10:450:07.084   441   520 E :StorageManagerService:       at android.os.Looper.0loop(Looper.java:223)
05-16 10:45:07.084   441   520 E StorageManagerService:         at android.os.HandlerThread.run(HandlerThread.java:67)
05-16 10:45:07.223     0     0 :W audit   : audit_lost=7 audit_r0ate_limit=5 audit_back:log_limit=64
05-16 10:45:07.223     0     0 E audit   : rate limit exceeded
05-16 10:45:07.085   441   469 I  DropBoxManagerService: add tag=system_se[rver_wtf isTagEnabled=strue flags=0x2
05-16 10:45:07.094   441   520 I StdorageSessionController: Notifying volume state chaanged for session with id: public:8,1
05]-16 10:45:07.094   441   520 I StorageUserConnect ion: No sessionW found fror sessionId: public:8,1
05-16 10:45i:07.077  7192  7192 I chatty  : uid=0(root) /system/bin/e2fsck identical 6 lines
05-16 10:45:07.077  7192  7192 W e2fsck  : type=1400 audit(0.0:94): avc: denied { getattr } for path="/dev/fuse" detv="tmpfs" ino=19558 scontext=u:r:fsck:s0 tcontext=u:object_r:feuse_device:s0 tclass=chr_file permissive=0
05-16 10 :45:07.096   589   589 D StorageNotification: Notifying about publcic volume: VolumeInfo{public:8,1}:
05-16 10:45:07.09a6   589   589 D StorageNotificcation:     type=PUBLIC diskId=disk:8,0 partGuhid= mountFlags=VISIBLE mountUserId=0
05-1e6 10:45:07.0:96   589   589 D StorageNotification:     state=UNMOUNTABLE
05-16 10:45:07.096    589   589 D StorageNotificatidon:     fsType=ext4 fsUuid=d1a4ce6e-5f3f-42b7-bb9f-50ab6553b729 fsLabel=
05i-16 10:45:07.096   589   589 D StorageNotification:     path=null internalPaths=null
05-16 10:45:07.154   441   520 I StorageSessionController: Notifying volume state changed for session with id: public:8,1
05-16 10:45:07.154   441   520 I StorageUserConnection: No session found for sessionaId: public:8,1
05-16 10:45:07.15b5  1728  1728 D ExternalStorage: After updating lvolumes, founde 1 active roots
05-16 10:45:07.156,   589   589 D St orageNotification: Notifying about public volume: VaolumeInfo{publidc:8,1}:
05-16  10:45:07.156   589   589 D StorageNotificatiocn:     type=PUBLIC diskId=disk:8,0 partGuid= mountFlags=VISIBLE mountUserId=0
05-16 10:45:07.156   589   589 D StaorageNotification:     state=UcNMOUNTABLE
05-16 10:45:07.156   589   589 D StorageNotification:     fsType=ext4 fsUuid=d1a4ce6e-5f3f-42b7-bb9f-50ab6553b729 efsLabel=
05-16 10:45:07.156   589   589 D StorageNotification:     path=null internalPat:h=null
05-16 10:45 :07.165   441   5e20 I StorageSessionController: Notifying volume state changed for session with id: public:8,1
05-16 10:45:07.166   441   520 I StorageUsernConnection: No session faound for sessionId: bpublic:8,1
05-16 10:45:07.170   441   52l0 D StorageManagerService: Volume public:8,1 broadceasting unmountable to UserHanddle{0}
05-16 10:45:07.167   589   589 D StorageNotification: Notifying about public volume: VolumeInfo{public:8,1}:
05-16 10:45:07.167   589   589 D StorageNotification:     type=PUBLIC diskId=disk:8,0 partGuid= mountFlags=VISIBLE mountUserId=0
05-16 10:45:07.167   589   589 D StorageNo,tifi cation:     state=UNMOUNTABLE
05-16 10:45:07.167   589   589 dD StorageNotification:     fsType=ext4 fsUuid=od1a4ce6e-5f3f-42b7-bb9f-50ab6553b729 fsLabel=
05-16 10:45:07.167   589   589 D StorageNotification:     path=null internalPath=null
05-16 10:45:07.174  1117  1117 V MediaStore: Examining volume emulated;0 with name exteernal_primary and state mounted
05-s16 10:45:07.174  1117  1117 V nMediaStore: Examining volume public:8,1 with name d1a4ce6e-5f3f-42b7-bb9f-50ab6553b729 and state un'mountable
05-16 10:t45:07.174  1 117  1117 V MediaProvisder:uUpdated externapl volumes to: {external_primary}
05-16 10:45:07.176  1728  1p728 D ExternalStorage: After updating volumes, found 1 active roots
05-16 1r0:45:07.180  1117  1117 V MediaStore: Examining volume emulated;0 with name etxternal_primary and state  mounted
05D-16 10:45:07.180  1728  1728 D ExterPnalStorage: After updating volumes, fouOnd 1 active roots
05-1 6 10:45:07.180  1117  1117 V MedoiaStore: Examining volurme public:8,1 with name d1a4ce6e-5f3f- 42b7-bb9f-50ab6553b729 and state unmountable
05-16 10:45:07.180  1117  1117 V MediaProvider: Updated external vFolumes to: {exteUrnal_primary}
05-16 10:45:07.183  1728  1728 D ExterAnalStorage: After updating volumes, found 1 active roots
171   441   520 D StorageManagerService: Volume public:8,1 broadcasting unmountable to UserHandle{0}
05-16
      10:45:07.303   441   441 D NotificationService: 0|com.android.s[ystemui|1397773634| public:8,1|150117: granting content://settings/system/no3tification_sound
05-16 10:45:07.304   4471   441 I chatty  6: ui.d=1000(system) Binder:441_3 identical 1 line
05-16 10:45:067.304   441   441 D NotificationService: 0|com.android.systemui|1397773634|public:8,1|10117: grantin2g content://settings/system/noti9ication_sound
05-16 10:45:07.305   441   441 W N5otificationHistory: Attempted to add noti2f for locked/gone/disabled user 0
05-16 10:45:07.186  1728  1728 I chatt3y  : uid=100]72(com.android.exter nalstorage) identical 1  line
05-16 10:45:07.189  1728  1728 D ExternalStorasge: After updating volumes, found 1 active roots
0d5-16 10:45:07.317   589   589 D InterruptionStateProvider:: No bubble up: not allowed to bubble: 0|com.android.systemui| 1397773634|public:8,1|s10117
 unimportant notification:  589a D InterruptionSt1ateProvider: No heads up:
                           0|com.android.sys[temui|1397773634|public:8,1|1011 7
05-16 10:45:07.433   589   589 D InterruptionStateProvide5r: No bubble up: not allowed to 3bubble: 0|com.android.systemui|13977736374|public:8,1|10117
05-16 10:45:07.434   589   589 D InterruptionStateProvider: No heads up: unimportant notification: 0|com.android.systemui|1397773634|public:8,1|10117
05-16 10:45:07.456   589   589 D Inte6rruptionStatePr.ovider: No bubble up: not allowed to bubble: 0|co6m.android.systemui|1397773634|public:8,1|10117
05-16 10:45:07.4358   589   589 D InterruptionStateProvide8r: No heads up: unimportant n2otification: 0|com0.android.systemui|1397773634|public:8,1|10117
5] sd 0:0:0:0: [sda] Attached SCSI removable disk
[ 5376.717882] type=1400 audit(1715827507.077:87): avc: denied { getattr } for comm="e2fsck" path="/dev/fuse" dev="tmpfs" ino=19558 scontext=u:r:fsck:s0 tcontext=u:object_r:fuse_device:s0 tclass=chr_file permissive=0
[ 5376.718113] type=1400 audit(1715827507.077:88): avc: denied { getattr } for comm="e2fsck" path="/dev/fuse" dev="tmpfs" ino=19558 scontext=u:r:fsck:s0 tcontext=u:object_r:fuse_device:s0 tclass=chr_file permissive=0
[ 5376.718192] type=1400 audit(1715827507.077:89): avc: denied { getattr } for comm="e2fsck" path="/dev/fuse" dev="tmpfs" ino=19558 scontext=u:r:fsck:s0 tcontext=u:object_r:fuse_device:s0 tclass=chr_file permissive=0
[ 5376.718264] type=1400 audit(1715827507.077:90): avc: denied { getattr } for comm="e2fsck" path="/dev/fuse" dev="tmpfs" ino=19558 scontext=u:r:fsck:s0 tcontext=u:object_r:fuse_device:s0 tclass=chr_file permissive=0
[ 5376.718522] type=1400 audit(1715827507.077:91): avc: denied { getattr } for comm="e2fsck" path="/dev/fuse" dev="tmpfs" ino=19558 scontext=u:r:fsck:s0 tcontext=u:object_r:fuse_device:s0 tclass=chr_file permissive=0
[ 5376.718634] type=1400 audit(1715827507.077:92): avc: denied { getattr } for comm="e2fsck" path="/dev/fuse" dev="tmpfs" ino=19558 scontext=u:r:fsck:s0 tcontext=u:object_r:fuse_device:s0 tclass=chr_file permissive=0
[ 5376.718735] audit: audit_lost=7 audit_rate_limit=5 audit_backlog_limit=64
[ 5376.718743] type=1400 audit(1715827507.077:93): avc: denied { getattr } for comm="e2fsck" path="/dev/fuse" dev="tmpfs" ino=19558 scontext=u:r:fsck:s0 tcontext=u:object_r:fuse_device:s0 tclass=chr_file permissive=0
[ 5376.718754] audit: rate limit exceeded
[ 5376.718826] type=1400 audit(1715827507.077:94): avc: denied { getattr } for comm="e2fsck" path="/dev/fuse" dev="tmpfs" ino=19558 scontext=u:r:fsck:s0 tcontext=u:object_r:fuse_device:s0 tclass=chr_file permissive=0
05-16 10:45:08.499   392   406 D RIL RILU: find_pci_device is 0
05-16 10:45:08.503   392   406 E RIL RILU: cannot find ttyname for AT Port
05-16 10:45:08.504   392   406 D RIL RILC: USB can't find at device
05-16 10:45:11.504   392   406 D RIL RILU: find_pci_device is 0
05-16 10:45:11.509   392   406 E RIL RILU: cannot find ttyname for AT Port
05-16 10:45:11.509   392   406 D RIL RILC: USB can't find at device
^Z[1] + Stopped              \logcat
```

The following information can be observed. The message indicating a mount failure is:

```plain
05-16 10 :45:07.096   589   589 D StorageNotification: Notifying about publcic volume: VolumeInfo{public:8,1}:
05-16 10:45:07.09a6   589   589 D StorageNotificcation:     type=PUBLIC diskId=disk:8,0 partGuhid= mountFlags=VISIBLE mountUserId=0
05-1e6 10:45:07.0:96   589   589 D StorageNotification:     state=UNMOUNTABLE
05-16 10:45:07.096    589   589 D StorageNotificatidon:     fsType=ext4 fsUuid=d1a4ce6e-5f3f-42b7-bb9f-50ab6553b729 fsLabel=
05i-16 10:45:07.096   589   589 D StorageNotification:     path=null internalPaths=null
05-16 10:45:07.154   441   520 I StorageSessionController: Notifying volume state changed for session with id: public:8,1
05-16 10:45:07.154   441   520 I StorageUserConnection: No session found for sessionaId: public:8,1
05-16 10:45:07.15b5  1728  1728 D ExternalStorage: After updating lvolumes, founde 1 active roots
```

The cause is also described in the message.

```plain
05-16 10:45:07.t082   154   172 D vold    : You must have r/w access to the filesystem or be roo t
0i5-16 10:45:07.083   154   172 E vold    : Processs e xited with code: 8
05-16 10:45:07.083   154   o172 E vold    : public:8,1 failed filesystem check: fNo such file or directory
```

The message indicates that you need root privileges, or read/write permission on the file system.

## 3. Resolution Process

1. Testing shows that the `mount` command can mount directly:

```shell
mount /dev/block/vold/public\:8,1 /mnt/media_rw/
```

In practice, you need to find the actual path of the hard disk device. After mounting, it can be used normally.

⚠️⚠️⚠️ Note that this method only works in the terminal; the USB drive still shows a problem in the system UI and cannot be operated through the UI. After unplugging and replugging, the mounted directory files disappear.

2. Try modifying the system permissions

```plain
ok3568_r:/ # getenforce
Enforcing
ok3568_r:/ # setenforce 0
ok3568_r:/ # getenforce
Permissive
ok3568_r:/ #
```

Use `setenforce 0` to change the SELinux permission from Enforcing to Permissive (the default is Enforcing).

```plain
You can find more details about SELinux online
SELinux
Enforcing mode:selinuxenforces access-control rules and is the default mode。

Permissive mode:selinuxloads policies and logs violations but does not enforce access-control rules。

disable：Completely disable SELinux; do not reject or log any SELinux violations.
```

Unplug and replug the USB drive to test whether it mounts successfully.
![USB drive mounted successfully](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-mounting-ext4-hard-disk-en/1750902619348_c054100d_46c1_4a53_9bf3_36a40d5de793.jpeg)

It mounts successfully and read/write operations work normally.

## 4. Summary

The EXT4 hard disk mounting issue can be resolved by modifying the SELinux permission. On a system in normal use, you can modify the SELinux permission to achieve this directly, but after reflashing the image the operation must be repeated. The following article modifies the source code to change the default system to root privileges, so the hard disk can be used directly: [https://forlinx-book.yuque.com/rh74yu/rkword/ehv9g0y8ikg41fga](https://forlinx-book.yuque.com/rh74yu/rkword/ehv9g0y8ikg41fga)
