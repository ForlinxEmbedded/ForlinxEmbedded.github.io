# OK3568 5.10.160 Forlinx Desktop 22.04 Setting a Specific Sound Card as the Default ALSA Audio Playback Device

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/12/2025 | V1.0 | Initial release |

## Overview

If you do not want to specify a sound card on the command line for audio playback, you can set the default playback device through a conf file.

# Procedure
First check the sound card devices with aplay -l.

```shell
aplay -l
```

For example:

```shell
card 0 = HDMI
card 1 = RK809
```

If no sound card is specified for playback, card 0 is used by default.

To specify a sound card, for example RK809 as the default ALSA playback device,

create an asound.conf file in the etc directory.

```shell
pcm.!default {
    type plug
    slave.pcm "hw:rockchiprk809co,0"
}

ctl.!default {
    type hw
    card "rockchiprk809co"
}
```

Then the default playback sound card will be RK809.
