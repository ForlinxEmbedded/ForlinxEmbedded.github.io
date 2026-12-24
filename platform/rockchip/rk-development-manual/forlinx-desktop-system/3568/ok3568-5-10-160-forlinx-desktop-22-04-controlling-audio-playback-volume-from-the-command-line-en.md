# OK3568 5.10.160 Forlinx Desktop 22.04 Controlling Audio Playback Volume from the Command Line

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 04/01/2026 | V1.0 | Initial release |


## Overview

This manual describes how to control audio playback volume from the command line.

## 1. Introduction

`amixer` is a command-line tool for controlling audio settings in Linux.

On OK3568 5.10.160 Forlinx Desktop 22.04, the ALSA layer (`amixer`) provides only audio switches and path controls, with no volume control. Volume must be adjusted through hardware controls via `numid` together with the PulseAudio software layer (`pactl`).

Notes:

1. The development board normally detects an inserted audio device automatically. After insertion, use step 2.1 to check whether the audio output path is correct; if not, use step 2.2 to select the correct output path (the following uses the speaker as an example).
2. `aplay` accesses the ALSA layer directly and bypasses PulseAudio, so `pactl` cannot directly adjust its volume. See step 2.5.1.
3. When playing with `gst-play`, follow step 2.5.2 to avoid interruption signals stopping the process.

## 2. Configuration Method

### 2.1 List All Audio Control numids

```text
amixer -c 0 contents
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-controlling-audio-playback-volume-from-the-command-line-en/1767488471217_9788a432_eafa_4a73_b81d_9f6769b39cbc.png)

`-c 0` specifies audio device 0 (on RK3568 the default audio device is almost always 0; try 1 or 2 if there are multiple devices).

Here `Playback Path` has `values=2` (with no external audio module connected, the default output path on the board is the speaker).

### 2.2 Check the Available Values of a Control

```text
amixer cget numid=2
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-controlling-audio-playback-volume-from-the-command-line-en/1767488538902_07a729c8_2d64_405d_8566_872256318757.png)

```text
amixer cget numid=8
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-controlling-audio-playback-volume-from-the-command-line-en/1767488550355_35bd46b5_969d_43e1_b4fd_1db5c8363df6.png)

### 2.3 Configure the Audio Hardware

Step 1: Set the playback path to the speaker (SPK):

```text
amixer cset numid=2 2
```text
Step 2: Enable the speaker switch:

```text
amixer cset numid=8 1
```text
### 2.4 Check Whether PulseAudio Is Running

```text
pulseaudio --check || pulseaudio --start
```text
### 2.5 Restart PulseAudio When Using aplay or gst-play

(Not required for `gst-launch`.)

```text
pulseaudio -k && pulseaudio --start
```text
#### 2.5.1 aplay

```text
aplay -D pulse /userdata/media/Radio.wav > /dev/null 2>&1 &
```text
#### 2.5.2 gst-play

```text
nohup setsid gst-play-1.0 --audiosink=pulsesink /userdata/media/test.mp3 > /dev/null 2>&1 &
```text
### 2.6 Play Audio/Video from the Command Line

(Append `&` to run in the background.)

```text
gst-launch-1.0 filesrc location=/userdata/media/test.mp3 ! id3demux ! mpegaudioparse ! mpg123audiodec ! pulsesink &
```text
```text
sudo -E gst-launch-1.0 filesrc location=/userdata/media/1080p_30fps_h265.mp4 ! qtdemux name=dec dec. ! queue ! h265parse ! mppvideodec ! xvimagesink dec.! queue ! decodebin ! audioconvert ! audioresample ! alsasink &
```text
### 2.7 Adjust the Volume from the Command Line

```text
pactl set-sink-volume @DEFAULT_SINK@ +30%
```text
```text
pactl set-sink-volume @DEFAULT_SINK@ -10%
```text
`@DEFAULT_SINK@` is the system's default audio output device (no need to specify a device name manually). `+10%` increases the volume by 10% and can be repeated (for example, running it twice gives +20%).

Set an absolute volume level:

```text
pactl set-sink-volume @DEFAULT_SINK@ 70%
```text
Query the current volume:

```text
pactl get-sink-volume @DEFAULT_SINK@
```text
Example output: `Volume: front-left: 45875 / 70% / -11.00 dB, front-right: 45875 / 70% / -11.00 dB`

### 2.8 Stop Background Audio Playback

```text
ps -ef | grep gst-launch-1.0 | grep -v grep
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-controlling-audio-playback-volume-from-the-command-line-en/1767489379656_7648940d_2ff7_4fb9_b27f_8374de48eb54.png)

```text
kill 1932
```text
```text
kill -9 1932
```text
