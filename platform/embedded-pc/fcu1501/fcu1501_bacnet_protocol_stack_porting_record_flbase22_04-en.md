

# BACnet Protocol Stack Porting Record

Document classification: □ Top secret □ Secret □ Internal information ■ Open                                                                                                              

## Copyright 

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.   
Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.  
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## **Target Device**

● IP: 172.20.2.184 (credentials: forlinx/forlinx)
● Model: FCU1501 (armv7l architecture, RK3506 SoC, Forlinx base image 22.04, Linux kernel 6.1.99+)
● Memory: 475MiB total, ~380MiB available (note memory pressure during compilation)
● Storage: Only ~1GB free on root partition `/`; 4GB free on `/userdata` (mmcblk0p6) → set compilation directory to `/userdata/dev`

## **Implementation Approach**

Adopt the open-source BACnet C protocol stack *bacnet-stack* (BSD-style open-source license, the most widely adopted open-source BACnet implementation in the industry). Perform native compilation directly on the target device (no cross-compilation required, as gcc/cmake are pre-installed and the CPU has sufficient computing power).

**Environment Setup**

```bash
sudo apt-get update -qq
sudo apt-get install -y -qq cmake unzip
```

**Result**: cmake 3.22.1 installed successfully. The `forlinx` user is in the sudo group with passwordless sudo access.

**Source Code Retrieval (Pitfall Record)**

Download the `bacnet-stack-master.zip` package (GitHub master branch archive, available at https://github.com/bacnet-stack/bacnet-stack/archive/refs/heads/master.zip) on the local host. Upload it to the target device via SFTP to path `/userdata/dev/bacnet-stack-master.zip` (file size: 12,066,272 bytes, MD5 checksum: 08fd6b97e97d644eda08196ad1d6bfb3).

**Extraction and Directory Organization**

```bash
cd /userdata/dev
unzip -q bacnet-stack-master.zip
mv bacnet-stack-master bacnet-stack
```

**CMake Configuration Result**

```bash
cd /userdata/dev/bacnet-stack
mkdir build
cd build
cmake .. -DCMAKE_BUILD_TYPE=Release
```

Key output (default data link layer switch status):
● BACDL_BIP (BACnet/IP): Enabled ← Available by default, matches expectation (FCU1501 is equipped with 2 Gigabit/Fast Ethernet ports)
● BACDL_BIP6 (BACnet/IPv6): Enabled
● BACDL_ZIGBEE: Enabled
● BACDL_MSTP (RS-485 MS/TP): Disabled ← Requires separate enablement and joint commissioning in follow-up, which confirms previous assessment that “MS/TP integration involves more workload”
● BACDL_ARCNET / BACDL_ETHERNET / BACDL_BSC: Disabled
● Compiler: GCC 11.4.0, BACNET_PROTOCOL_REVISION = 28

**Compilation Result**

```
cd /userdata/dev/bacnet-stack/build
nohup make -j2 > /userdata/dev/build.log 2>&1 &
```

● Total duration: ~7 minutes (16:32 → 16:39). Dual-core compilation (`-j2`) is used to avoid OOM risk under the 478MB available single-core memory constraint
● Outputs: Static library `libbacnet-stack.a` plus approximately 50 executable demo/tools, including:
○ `server`: BACnet/IP demo server that simulates a full-featured BACnet device
○ Standard client and gateway utilities: `whois` / `iam` / `readprop` / `writeprop` / `readpropm` / `writepropm` / `scov` (Subscribe-COV) / `epics` (read full device property descriptions) / `gateway` / `router-ipv6`, etc.

**Runtime Verification (Key Conclusion: The protocol stack works properly)**

Final verification method: Manually construct standard BACnet/IP packets
Bypass the encapsulation of client tools, directly use Python to construct BVLC/NPDU/APDU packets that comply with ANSI/ASHRAE 135 standard for transmission and verification:

1. **Who-Is → I-Am Verification Passed**
   Transmitted: Original-Broadcast-NPDU, Unconfirmed-Request/Who-Is (no parameters, full range)
   Response: `810a001501001000c40203f7a12205c49100220104`
   Decoded: Unconfirmed-Request/I-Am, Device-Instance=260001 ✓ (consistent with server startup parameters)
2. **ReadProperty → ComplexACK Verification Passed** (core service, proves APDU encoding/decoding and object model function normally)
   Transmitted: Confirmed-Request/ReadProperty(device,260001,object-name)
   Response: `810a0025010030070c0c0203f7a1194d3e751100464355313530312d4444432d546573743f`
   Decoded: ComplexACK, property value (CharacterString) = “FCU1501-DDC-Test” ✓ (fully consistent with the device-name specified at server startup)
3. **Error Handling Verification**: Manually send a ReadProperty request with 1-byte encoding error, the server correctly identifies the anomaly and returns a Reject-PDU (`810a00090100600109`), which proves the protocol exception handling path also works properly.

## Conclusion

The BACnet/IP protocol stack compiles and runs fully normally on FCU1501 (armv7l, RK3506, Linux 6.1.99, Ubuntu 22.04). The Who-Is/I-Am discovery service, ReadProperty read service, and error handling functions all pass verification. The core porting work of the protocol stack is completed. The compilation outputs (static library `libbacnet-stack.a` + application source codes in the `apps` directory that demonstrate API calling references) can be directly used as the foundation for subsequent development.