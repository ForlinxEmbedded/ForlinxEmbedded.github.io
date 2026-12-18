# OK3568 4.19.193 Android 11 Failure to Set a Static Ethernet IP When the PC Is Directly Connected to the Board

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/05/2025 | V1.0 | Initial release |

## 1. Symptom

With a switch connected, setting the Ethernet static IP from Settings works fine. When directly connecting the PC and the development board with a network cable and setting the static IP from Settings, it fails and `ipconfig.txt` has content. Only after unplugging and replugging the cable can the setting succeed.

## 2. Cause

When the PC and the development board are directly connected with a network cable, manually calling the native Android method fails because `NetworkAgent` has not been initialized and reconnection has stopped. We can remove the validity check of `NetworkAgent` to force a reconnection.

Source path: `frameworks/opt/net/ethernet/java/com/android/server/ethernet/EthernetNetworkFactory.java`

```java
void setIpConfig(IpConfiguration ipConfig) {
	if (Objects.equals(this.mIpConfig, ipConfig)) {
		if (DBG) Log.d(TAG, "ipConfig have not changed,so ignore setIpConfig");
		return;
	}
	this.mIpConfig = ipConfig;
	// if (mNetworkAgent != null) {
	//     restart();
	// }
	restart();
}
```

**However, it is not recommended to directly modify the native Android logic with the method above.** Forcing a reconnection makes the system assume the network cable is plugged in even when it is not **after setting the IP** (the app will show Ethernet as connected when getting the network status, which is acceptable if Ethernet is the only network). If you have other network devices (Wi-Fi, 4G) at this time, they will not work because ETH has the highest network priority. In that case, you must manually disconnect ETH to use other network devices.

Optimized method: do not modify the native Android logic; grant the app root privileges so that after setting the static IP with the native method, it uses shell commands (`ifconfig down/up`) to simulate unplugging/replugging the cable to force a reconnection.
