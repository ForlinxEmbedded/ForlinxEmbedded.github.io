# OK3568 4.19.193 Android 11 Changing Network Priority

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/12/2023 | V1.0 | Initial release |

## Scope

This guide applies mainly to the OKT3568-C platform running the Android 11 operating system. Other platforms can also use it as a reference, but differences exist between platforms, so customers need to adapt the steps to their own use.

## Changing Network Priority

![Network score definition](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719391320470-fb40d647-115f-4669-8269-e3b712eb4264.png)

```java
private final static int NETWORK_SCORE = 15;
```

![Ethernet transport configuration](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719391320731-87e9a883-3e57-4c96-adc9-e7c2cef73d8b.png)

```java
new TransportInfo(ConnectivityManager.TYPE_ETHERNET, 15));
```

![Network score return](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719391320950-eb955f27-d60e-4def-8a40-b96f1d6179eb.png)

```java
return NETWORK_SCORE;
```

![Priority modification](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719391321184-fbe9252d-a549-4df5-9c3e-942afdfb66f9.png)

The modified priority is: Wi-Fi > 4G > Ethernet.
