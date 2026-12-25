# Virtual Machine Cannot Connect to the Network

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to the Ubuntu development environment used with Forlinx platforms. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Overview

Solution for Ubuntu being unable to connect to the network (the network icon has disappeared).

## 1. Symptom

Ubuntu cannot connect to the network, the network connection icon is missing, and there is no network settings option in Settings, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/faq/virtual-machine-cannot-connect-to-network/1723273289663_ceee8158_9834_41ec_bea3_c9b466d1e370.png)

## 2. Solution

For Ubuntu 18.04 and Ubuntu 20.04:

```plain
$ sudo service network-manager stop
$ sudo rm /var/lib/NetworkManager/NetworkManager.state
$ sudo service network-manager start
```

For Ubuntu 22.04:

```plain
$ sudo service NetworkManager stop
$ sudo rm /var/lib/NetworkManager/NetworkManager.state
$ sudo service NetworkManager start
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ok-mx9352-c/development-manual/faq/virtual-machine-cannot-connect-to-network/1723273315074_92cd7346_9106_4078_bb40_b9f19cf96867.png)
