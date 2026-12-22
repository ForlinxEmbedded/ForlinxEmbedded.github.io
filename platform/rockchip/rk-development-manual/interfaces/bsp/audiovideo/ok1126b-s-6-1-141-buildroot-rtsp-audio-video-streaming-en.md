# OK1126B-S 6.1.141 Buildroot RTSP Audio/Video Streaming

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/04/2026 | V1.0 | Initial release |

## Overview

Firmware version: commit 2f2f7646db8533bddebd170f17e615bcbcfd3364 | **Date**    | **Manual Version**    | **Updates**    | | --- | --- | --- | | March 4, 2025    | V1.0    | Filing    | # I. Source Code Modification -- Adding RTSP-Related Packages **defconfig File** Add `BR2_PACKAGE_GST1_RTSP_SERVER=y` to `buildroot/configs/rockchip_ok1126b-s_defconfig`, then build `buildroot`. Ensure the built folder contains the following: ```powershell forlinx@ubuntu:~/35xx-nas/1126b/OK1126B-linux-source/buildroot/output/latest/build/gst1-rtsp-server-1.24.11$ ls AUTHORS  ChangeLog  COPYING.LIB  examples  gst1-rtsp-server-1.24.11.tar  meson.build        NEWS    RELEASE       scripts  TODO build    COPYING    docs         gst       gst-rtsp-server.doap          meson_options.txt  README  REQUIREMENTS  tests ``` # II. Modifying and Building the RTSP Test Demo Demo modification (**This modification consolidates the current board's test paths and node information so the built tool can run directly without configuring parameters. The default configuration of this file supports adding parameters to drive different audio/video nodes; decide whether to modify it according to your needs.**) The demo is located at: `buildroot/output/latest/build/gst1-rtsp-server-1.24.11/examples` There is a file named `test-launch.c`, which is the file we need for testing. Modify it to the following content: ```c #include <gst/gst.h> #include <gst/rtsp-server/rtsp-server.h> int main(int argc, char *argv[]) { GstRTSPServer *server; GstRTSPMountPoints *mounts; GstRTSPMediaFactory *factory; // Initialize GStreamer gst_init(&argc, &argv); // Create the RTSP server and configure it server = gst_rtsp_server_new(); g_object_set(server, "service", "8554", NULL);  // Specify the port mounts = gst_rtsp_server_get_mount_points(server); // Create the media factory factory = gst_rtsp_media_factory_new(); gst_rtsp_media_factory_set_shared(factory, TRUE); gst_rtsp_media_factory_set_protocols(factory, GST_RTSP_LOWER_TRANS_TCP); // Optimized pipeline configuration gst_rtsp_media_factory_set_launch(factory, "( " "v4l2src device=/dev/video23 io-mode=4 ! video/x-raw,format=NV12,width=1920,height=1080,framerate=30/1 ! queue ! videoscale ! video/x-raw,width=1280,height=720 ! mpph264enc rc-mode=1 bps=2000000 gop=30 ! h264parse ! rtph264pay name=pay0 pt=96 " "alsasrc device=plughw:0,0 ! queue ! audioconvert ! audioresample ! audio/x-raw,rate=44100,channels=2,format=S16BE ! rtpL16pay name=pay1 pt=97 " ")" ); // Bind to the /stream path gst_rtsp_mount_points_add_factory(mounts, "/test", factory); g_object_unref(mounts); // Start the service gst_rtsp_server_attach(server, NULL); g_print("RTSP server start：rtsp://localhost:8554/test\n"); g_main_loop_run(g_main_loop_new(NULL, FALSE)); return 0; } ``` Build Create a folder for building the demo at any location. Place the modified `test-launch.c` here. Configure the cross-compilation environment (**<font style="color:#DF2A3F;">configure according to your own environment paths!!</font>**) ```powershell export SDK_DIR=~/35xx-nas/1126b/OK1126B-linux-source export PATH=$SDK_DIR/buildroot/output/rockchip_ok1126b-s/host/bin:$PATH export PKG_CONFIG_SYSROOT_DIR=$SDK_DIR/buildroot/output/rockchip_ok1126b-s/host/aarch64-buildroot-linux-gnu/sysroot export PKG_CONFIG_PATH=$PKG_CONFIG_SYSROOT_DIR/usr/lib/pkgconfig ### Building aarch64-buildroot-linux-gnu-gcc test-launch.c -o test-launch $(pkg-config --cflags --libs gstreamer-1.0 gstreamer-rtsp-server-1.0) ``` After the build completes, a `test-launch` binary is generated. Copy it to the board, grant execute permission, and run it. # III. Testing The devices used for testing are the `OK1126B` board and `VLC` software on a PC. Before starting the test, ensure network connectivity between both devices. ```powershell root@OK1126B-buildroot:~# ifconfig eth0      Link encap:Ethernet  HWaddr 1A:75:63:08:53:22 inet addr:172.20.2.151  Bcast:172.20.2.255  Mask:255.255.255.0 inet6 addr: fe80::1875:63ff:fe08:5322/64 Scope:Link UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1 RX packets:36928 errors:0 dropped:1513 overruns:0 frame:0 TX packets:22624 errors:0 dropped:0 overruns:0 carrier:0 collisions:0 txqueuelen:1000 RX bytes:2894353 (2.7 MiB)  TX bytes:25825279 (24.6 MiB) Interrupt:79 root@OK1126B-buildroot:~# ping 172.20.2.51 PING 172.20.2.51 (172.20.2.51) 56(84) bytes of data. 64 bytes from 172.20.2.51: icmp_seq=1 ttl=128 time=0.535 ms 64 bytes from 172.20.2.51: icmp_seq=2 ttl=128 time=0.473 ms 64 bytes from 172.20.2.51: icmp_seq=3 ttl=128 time=0.464 ms --- 172.20.2.51 ping statistics --- 3 packets transmitted, 3 received, 0% packet loss, time 2043ms rtt min/avg/max/mdev = 0.464/0.490/0.535/0.031 ms ``` Then you can run the demo application for testing. The video input used is an `ov13850` camera, and the audio input is the onboard `MIC`. Actual results: ```powershell ###  Running on the Board root@OK1126B-buildroot:~# GST_DEBUG=3 ./test-launch RTSP server start?rtsp://localhost:8554/test mpp[1904]: mpp_info: mpp version: unknown mpp version for missing VCS info mpp[1904]: mpp_info: mpp version: unknown mpp version for missing VCS info mpp[1904]: mpp_info: mpp version: unknown mpp version for missing VCS info mpp[1904]: mpp: unable to create enc vp8 for soc rv1126b unsupported mpp[1904]: mpp_info: mpp version: unknown mpp version for missing VCS info Using mplane plugin for capture 0:00:00.555670165  1904   0x7f9c000d90 FIXME                default gstutils.c:4089:gst_element_decorate_stream_id_internal:<alsasrc0> Creating random stream-id, consider implementing a deterministic way of creating a stream-id 0:00:00.555929178  1904   0x7f9c000f80 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event. mpp[1904]: mpp_info: mpp version: unknown mpp version for missing VCS info mpp[1904]: mpp: Only rk3588's h264/265/jpeg and rk3576's h264/265 encoder can use frame parallel 0:00:00.557817233  1904   0x7f9c001380 WARN                    v4l2 gstv4l2object.c:4984:gst_v4l2_object_probe_caps:<v4l2src0:src> Failed to probe pixel aspect ratio with VIDIOC_CROPCAP: Invalid argument 0:00:00.560072222  1904   0x7f9c000d90 WARN                    alsa pcm_hw.c:1429:snd_pcm_hw_get_chmap: alsalib error: Cannot read Channel Map ctl: No such file or directory mpp[1904]: mpp_enc: MPP_ENC_SET_RC_CFG bps 2000000 [1875000 : 2125000] fps [30:30] gop 30 mpp[1904]: mpp_enc: mode cbr bps [1875000:2000000:2125000] fps fix [30/1] -> fix [30/1] gop i [30] v [0] 0:00:00.562769693  1904   0x7f9c001170 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event. 0:00:00.563530106  1904   0x7f9c000f80 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event. 0:00:00.563812162  1904   0x7f9c001380 WARN                    v4l2 gstv4l2object.c:4768:gst_v4l2_object_get_crop_rect:<v4l2src0:src> Failed to get default crop rectangle with VIDIOC_G_SELECTION: Invalid argument 0:00:00.563912209  1904   0x7f9c001380 WARN                    v4l2 gstv4l2object.c:3356:gst_v4l2_object_reset_compose_region:<v4l2src0:src> Failed to get default compose rectangle with VIDIOC_G_SELECTION: Invalid argument 0:00:00.574747468  1904   0x7f9c000f80 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event. 0:00:00.574808138  1904   0x7f9c000f80 WARN              rtpsession gstrtpsession.c:2484:gst_rtp_session_chain_send_rtp_common:<rtpsession1> Can't determine running time for this packet without knowing configured latency 0:00:00.653885533  1904   0x7f9c001380 WARN          v4l2bufferpool gstv4l2bufferpool.c:1345:gst_v4l2_buffer_pool_dqbuf:<v4l2src0:pool0:src> Driver should never set v4l2_buffer.field to ANY current rga_api version 1.10.5_[4]. The called RockchipRga API is deprecated and will be removed in a future release, currently using the legacy API for compatibility. Please refer to the latest IM2D API documentation to update your implementation. 0:00:00.669052679  1904   0x7f9c001590 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event. 0:00:00.669681253  1904   0x7f9c001590 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event. 0:00:00.669855970  1904   0x7f9c001590 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event. 0:00:00.669924223  1904   0x7f9c001590 WARN              rtpsession gstrtpsession.c:2484:gst_rtp_session_chain_send_rtp_common:<rtpsession0> Can't determine running time for this packet without knowing configured latency 0:00:00.670959109  1904   0x7f9c000b70 FIXME              rtspmedia rtsp-media.c:4892:gst_rtsp_media_suspend: suspend for dynamic pipelines needs fixing 0:00:00.672962378  1904   0x7f9c000b70 FIXME              rtspmedia rtsp-media.c:4892:gst_rtsp_media_suspend: suspend for dynamic pipelines needs fixing 0:00:00.673009047  1904   0x7f9c000b70 WARN               rtspmedia rtsp-media.c:4932:gst_rtsp_media_suspend: media 0x7f94064b00 was not prepared 0:00:00.673235975  1904   0x7f9c000b70 WARN              rtspclient rtsp-client.c:2368:parse_transport: unsupported transport RTP/AVP;unicast;client_port=49724-49725 0:00:00.673269518  1904   0x7f9c000b70 ERROR             rtspclient rtsp-client.c:3187:handle_setup_request: client 0x55b6340af0: unsupported transports 0:00:00.674477372  1904   0x7f9c000b70 FIXME              rtspmedia rtsp-media.c:4892:gst_rtsp_media_suspend: suspend for dynamic pipelines needs fixing 0:00:00.674518207  1904   0x7f9c000b70 WARN               rtspmedia rtsp-media.c:4932:gst_rtsp_media_suspend: media 0x7f94064b00 was not prepared 0:00:00.680123450  1904   0x7f9c001780 FIXME                default gstutils.c:4089:gst_element_decorate_stream_id_internal:<appsrc0> Creating random stream-id, consider implementing a deterministic way of creating a stream-id 0:00:00.680226414  1904   0x7f9c001780 WARN                GST_PADS gstpad.c:4414:gst_pad_peer_query:<appsrc0:src> could not send sticky events 0:00:00.683157396  1904   0x7f9c001970 FIXME                default gstutils.c:4089:gst_element_decorate_stream_id_internal:<appsrc1> Creating random stream-id, consider implementing a deterministic way of creating a stream-id 0:00:00.684377792  1904   0x7f9c000b70 FIXME              rtspmedia rtsp-media.c:3147:gst_rtsp_media_seek_trickmode:<GstRTSPMedia@0x7f94064b00> Handle going back to 0 for none live not seekable streams. ``` Running on the PC: Open VLC, select **Media** > **Open Network Stream**, choose **Network**, and enter the **Network URL**; the port and path are fixed in the demo. ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-s-6-1-141-buildroot-rtsp-audio-video-streaming-en/1777252325475_4971fa05_c66a_4b4d_931b_d1f4d661d5eb.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-s-6-1-141-buildroot-rtsp-audio-video-streaming-en/1777252329998_39753983_5fd3_425d_98c0_1453b16b9987.png) The **Play** button below may not be labeled Play; open the drop-down menu, select Play, and confirm. ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-s-6-1-141-buildroot-rtsp-audio-video-streaming-en/1777252347609_87275d11_1ff1_43e8_bf45_9a2845094832.png) At this point the entire process is complete: **the camera feed can be seen in VLC, and with headphones connected to the PC, speaking into the MIC or making noise will be heard in the headphones** ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-s-6-1-141-buildroot-rtsp-audio-video-streaming-en/1777252363565_6c1e8258_6972_4cc5_b50b_df7f0059271e.png) PS: The image is quite dark; this should be a camera issue. --- #### Stage 1: On-Board Processing (Capture & Encode) 1. **Peripheral Capture:** * **Video:** The camera sensor captures light through the MIPI interface into the RK chip, and the V4L2 driver outputs raw NV12 frames on `/dev/video23`. - **Audio:** The microphone captures sound waves, converts them to electrical signals via ADC, and the ALSA software interface `plughw:0,0` outputs raw 44.1 kHz PCM digital audio. 2. **Hardware Encoding and Processing (Process):** The raw data is too large for Ethernet to handle. - Video frames are fed into Rockchip's dedicated MPP hardware encoder (`mpph264enc`) and quickly compressed into a compact H.264 stream. - Audio data is resampled and byte-swapped (`S16BE`) to prepare it for transmission as a raw L16 stream. 3. **Slicing and Payloading (Payload):** Network transmission cannot send a large file all at once. `rtph264pay` and `rtpL16pay` slice the H.264 video stream and audio stream, load them into RTP packets, and attach timestamps (for later audio/video synchronization). #### Stage 2: Across the Network Cable (Transport) Timestamped RTP packets travel over the Ethernet cable at high frequency toward 172.20.2.51 (the PC). #### Stage 3: PC-Side Reverse Reconstruction (Decode & Render) 1. **Receiving and Depayload (Depayload):** VLC receives the RTP packets, removes the network headers, and reassembles the fragments into a complete H.264 video stream and L16 audio stream. 2. **Decoding (Decode):** * The PC's CPU/GPU starts the video decoder and restores H.264 into displayable frames. - Because the audio is a lossless raw stream, almost no decompression is needed. 3. **Synchronization and Playback (Sync & Render):** This is the most critical step. VLC checks the timestamps on audio and video; if video runs ahead of audio, it holds the video back for a few milliseconds. After synchronization, the frames are sent to the display and the audio to the speakers.

DISCLAIMER
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.
All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

General
Firmware version:

commit 2f2f7646db8533bddebd170f17e615bcbcfd3364

| **Date**    | **Manual Version**    | **Updates**    |
| --- | --- | --- |
| March 4, 2025    | V1.0    | Filing    |


# I. Source Code Modification -- Adding RTSP-Related Packages
**defconfig File**

Add `BR2_PACKAGE_GST1_RTSP_SERVER=y` to `buildroot/configs/rockchip_ok1126b-s_defconfig`, then build `buildroot`.

Ensure the built folder contains the following:

```powershell
forlinx@ubuntu:~/35xx-nas/1126b/OK1126B-linux-source/buildroot/output/latest/build/gst1-rtsp-server-1.24.11$ ls
AUTHORS  ChangeLog  COPYING.LIB  examples  gst1-rtsp-server-1.24.11.tar  meson.build        NEWS    RELEASE       scripts  TODO
build    COPYING    docs         gst       gst-rtsp-server.doap          meson_options.txt  README  REQUIREMENTS  tests
```


# II. Modifying and Building the RTSP Test Demo
Demo modification (**This modification consolidates the current board's test paths and node information so the built tool can run directly without configuring parameters. The default configuration of this file supports adding parameters to drive different audio/video nodes; decide whether to modify it according to your needs.**)

The demo is located at: `buildroot/output/latest/build/gst1-rtsp-server-1.24.11/examples`

There is a file named `test-launch.c`, which is the file we need for testing.

Modify it to the following content:

```c
#include <gst/gst.h>
#include <gst/rtsp-server/rtsp-server.h>

int main(int argc, char *argv[]) {
    GstRTSPServer *server;
    GstRTSPMountPoints *mounts;
    GstRTSPMediaFactory *factory;

    // Initialize GStreamer
    gst_init(&argc, &argv);

    // Create the RTSP server and configure it
    server = gst_rtsp_server_new();
    g_object_set(server, "service", "8554", NULL);  // Specify the port

    mounts = gst_rtsp_server_get_mount_points(server);

    // Create the media factory
    factory = gst_rtsp_media_factory_new();
    gst_rtsp_media_factory_set_shared(factory, TRUE);
    gst_rtsp_media_factory_set_protocols(factory, GST_RTSP_LOWER_TRANS_TCP);
    // Optimized pipeline configuration
    gst_rtsp_media_factory_set_launch(factory,
                                      "( "
                                      "v4l2src device=/dev/video23 io-mode=4 ! video/x-raw,format=NV12,width=1920,height=1080,framerate=30/1 ! queue ! videoscale ! video/x-raw,width=1280,height=720 ! mpph264enc rc-mode=1 bps=2000000 gop=30 ! h264parse ! rtph264pay name=pay0 pt=96 "
                                      "alsasrc device=plughw:0,0 ! queue ! audioconvert ! audioresample ! audio/x-raw,rate=44100,channels=2,format=S16BE ! rtpL16pay name=pay1 pt=97 "
                                      ")"
                                     );


    // Bind to the /stream path
    gst_rtsp_mount_points_add_factory(mounts, "/test", factory);
    g_object_unref(mounts);

    // Start the service
    gst_rtsp_server_attach(server, NULL);
    g_print("RTSP server start：rtsp://localhost:8554/test\n");
    g_main_loop_run(g_main_loop_new(NULL, FALSE));

    return 0;
}
```

Build

Create a folder for building the demo at any location.

Place the modified `test-launch.c` here.

Configure the cross-compilation environment (**<font style="color:#DF2A3F;">configure according to your own environment paths!!</font>**)

```powershell
export SDK_DIR=~/35xx-nas/1126b/OK1126B-linux-source
export PATH=$SDK_DIR/buildroot/output/rockchip_ok1126b-s/host/bin:$PATH
export PKG_CONFIG_SYSROOT_DIR=$SDK_DIR/buildroot/output/rockchip_ok1126b-s/host/aarch64-buildroot-linux-gnu/sysroot
export PKG_CONFIG_PATH=$PKG_CONFIG_SYSROOT_DIR/usr/lib/pkgconfig
### Building
aarch64-buildroot-linux-gnu-gcc test-launch.c -o test-launch $(pkg-config --cflags --libs gstreamer-1.0 gstreamer-rtsp-server-1.0)
```

After the build completes, a `test-launch` binary is generated. Copy it to the board, grant execute permission, and run it.


# III. Testing
The devices used for testing are the `OK1126B` board and `VLC` software on a PC.

Before starting the test, ensure network connectivity between both devices.

```powershell
root@OK1126B-buildroot:~# ifconfig
eth0      Link encap:Ethernet  HWaddr 1A:75:63:08:53:22
          inet addr:172.20.2.151  Bcast:172.20.2.255  Mask:255.255.255.0
          inet6 addr: fe80::1875:63ff:fe08:5322/64 Scope:Link
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:36928 errors:0 dropped:1513 overruns:0 frame:0
          TX packets:22624 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:2894353 (2.7 MiB)  TX bytes:25825279 (24.6 MiB)
          Interrupt:79
root@OK1126B-buildroot:~# ping 172.20.2.51
PING 172.20.2.51 (172.20.2.51) 56(84) bytes of data.
64 bytes from 172.20.2.51: icmp_seq=1 ttl=128 time=0.535 ms
64 bytes from 172.20.2.51: icmp_seq=2 ttl=128 time=0.473 ms
64 bytes from 172.20.2.51: icmp_seq=3 ttl=128 time=0.464 ms

--- 172.20.2.51 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2043ms
rtt min/avg/max/mdev = 0.464/0.490/0.535/0.031 ms
```

Then you can run the demo application for testing.

The video input used is an `ov13850` camera, and the audio input is the onboard `MIC`.

Actual results:

```powershell
###  Running on the Board
root@OK1126B-buildroot:~# GST_DEBUG=3 ./test-launch
RTSP server start?rtsp://localhost:8554/test
mpp[1904]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1904]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1904]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1904]: mpp: unable to create enc vp8 for soc rv1126b unsupported
mpp[1904]: mpp_info: mpp version: unknown mpp version for missing VCS info
Using mplane plugin for capture
0:00:00.555670165  1904   0x7f9c000d90 FIXME                default gstutils.c:4089:gst_element_decorate_stream_id_internal:<alsasrc0> Creating random stream-id, consider implementing a deterministic way of creating a stream-id
0:00:00.555929178  1904   0x7f9c000f80 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event.
mpp[1904]: mpp_info: mpp version: unknown mpp version for missing VCS info
mpp[1904]: mpp: Only rk3588's h264/265/jpeg and rk3576's h264/265 encoder can use frame parallel
0:00:00.557817233  1904   0x7f9c001380 WARN                    v4l2 gstv4l2object.c:4984:gst_v4l2_object_probe_caps:<v4l2src0:src> Failed to probe pixel aspect ratio with VIDIOC_CROPCAP: Invalid argument
0:00:00.560072222  1904   0x7f9c000d90 WARN                    alsa pcm_hw.c:1429:snd_pcm_hw_get_chmap: alsalib error: Cannot read Channel Map ctl: No such file or directory
mpp[1904]: mpp_enc: MPP_ENC_SET_RC_CFG bps 2000000 [1875000 : 2125000] fps [30:30] gop 30
mpp[1904]: mpp_enc: mode cbr bps [1875000:2000000:2125000] fps fix [30/1] -> fix [30/1] gop i [30] v [0]
0:00:00.562769693  1904   0x7f9c001170 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event.
0:00:00.563530106  1904   0x7f9c000f80 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event.
0:00:00.563812162  1904   0x7f9c001380 WARN                    v4l2 gstv4l2object.c:4768:gst_v4l2_object_get_crop_rect:<v4l2src0:src> Failed to get default crop rectangle with VIDIOC_G_SELECTION: Invalid argument
0:00:00.563912209  1904   0x7f9c001380 WARN                    v4l2 gstv4l2object.c:3356:gst_v4l2_object_reset_compose_region:<v4l2src0:src> Failed to get default compose rectangle with VIDIOC_G_SELECTION: Invalid argument
0:00:00.574747468  1904   0x7f9c000f80 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event.
0:00:00.574808138  1904   0x7f9c000f80 WARN              rtpsession gstrtpsession.c:2484:gst_rtp_session_chain_send_rtp_common:<rtpsession1> Can't determine running time for this packet without knowing configured latency
0:00:00.653885533  1904   0x7f9c001380 WARN          v4l2bufferpool gstv4l2bufferpool.c:1345:gst_v4l2_buffer_pool_dqbuf:<v4l2src0:pool0:src> Driver should never set v4l2_buffer.field to ANY
current rga_api version 1.10.5_[4]. The called RockchipRga API is deprecated and will be removed in a future release, currently using the legacy API for compatibility. Please refer to the latest IM2D API documentation to update your implementation.
0:00:00.669052679  1904   0x7f9c001590 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event.
0:00:00.669681253  1904   0x7f9c001590 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event.
0:00:00.669855970  1904   0x7f9c001590 WARN              rtspstream rtsp-stream.c:5381:rtp_pad_blocking: Passing event.
0:00:00.669924223  1904   0x7f9c001590 WARN              rtpsession gstrtpsession.c:2484:gst_rtp_session_chain_send_rtp_common:<rtpsession0> Can't determine running time for this packet without knowing configured latency
0:00:00.670959109  1904   0x7f9c000b70 FIXME              rtspmedia rtsp-media.c:4892:gst_rtsp_media_suspend: suspend for dynamic pipelines needs fixing
0:00:00.672962378  1904   0x7f9c000b70 FIXME              rtspmedia rtsp-media.c:4892:gst_rtsp_media_suspend: suspend for dynamic pipelines needs fixing
0:00:00.673009047  1904   0x7f9c000b70 WARN               rtspmedia rtsp-media.c:4932:gst_rtsp_media_suspend: media 0x7f94064b00 was not prepared
0:00:00.673235975  1904   0x7f9c000b70 WARN              rtspclient rtsp-client.c:2368:parse_transport: unsupported transport RTP/AVP;unicast;client_port=49724-49725
0:00:00.673269518  1904   0x7f9c000b70 ERROR             rtspclient rtsp-client.c:3187:handle_setup_request: client 0x55b6340af0: unsupported transports
0:00:00.674477372  1904   0x7f9c000b70 FIXME              rtspmedia rtsp-media.c:4892:gst_rtsp_media_suspend: suspend for dynamic pipelines needs fixing
0:00:00.674518207  1904   0x7f9c000b70 WARN               rtspmedia rtsp-media.c:4932:gst_rtsp_media_suspend: media 0x7f94064b00 was not prepared
0:00:00.680123450  1904   0x7f9c001780 FIXME                default gstutils.c:4089:gst_element_decorate_stream_id_internal:<appsrc0> Creating random stream-id, consider implementing a deterministic way of creating a stream-id
0:00:00.680226414  1904   0x7f9c001780 WARN                GST_PADS gstpad.c:4414:gst_pad_peer_query:<appsrc0:src> could not send sticky events
0:00:00.683157396  1904   0x7f9c001970 FIXME                default gstutils.c:4089:gst_element_decorate_stream_id_internal:<appsrc1> Creating random stream-id, consider implementing a deterministic way of creating a stream-id
0:00:00.684377792  1904   0x7f9c000b70 FIXME              rtspmedia rtsp-media.c:3147:gst_rtsp_media_seek_trickmode:<GstRTSPMedia@0x7f94064b00> Handle going back to 0 for none live not seekable streams.
```

Running on the PC:

Open VLC, select **Media** > **Open Network Stream**, choose **Network**, and enter the **Network URL**; the port and path are fixed in the demo.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-s-6-1-141-buildroot-rtsp-audio-video-streaming-en/1777252325475_4971fa05_c66a_4b4d_931b_d1f4d661d5eb.png)![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-s-6-1-141-buildroot-rtsp-audio-video-streaming-en/1777252329998_39753983_5fd3_425d_98c0_1453b16b9987.png)

The **Play** button below may not be labeled Play; open the drop-down menu, select Play, and confirm.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-s-6-1-141-buildroot-rtsp-audio-video-streaming-en/1777252347609_87275d11_1ff1_43e8_bf45_9a2845094832.png)

At this point the entire process is complete: **the camera feed can be seen in VLC, and with headphones connected to the PC, speaking into the MIC or making noise will be heard in the headphones**

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/audiovideo/ok1126b-s-6-1-141-buildroot-rtsp-audio-video-streaming-en/1777252363565_6c1e8258_6972_4cc5_b50b_df7f0059271e.png)

PS: The image is quite dark; this should be a camera issue.

---

#### Stage 1: On-Board Processing (Capture & Encode)
1. **Peripheral Capture:** * **Video:** The camera sensor captures light through the MIPI interface into the RK chip, and the V4L2 driver outputs raw NV12 frames on `/dev/video23`.
    - **Audio:** The microphone captures sound waves, converts them to electrical signals via ADC, and the ALSA software interface `plughw:0,0` outputs raw 44.1 kHz PCM digital audio.
2. **Hardware Encoding and Processing (Process):** The raw data is too large for Ethernet to handle.
    - Video frames are fed into Rockchip's dedicated MPP hardware encoder (`mpph264enc`) and quickly compressed into a compact H.264 stream.
    - Audio data is resampled and byte-swapped (`S16BE`) to prepare it for transmission as a raw L16 stream.
3. **Slicing and Payloading (Payload):** Network transmission cannot send a large file all at once. `rtph264pay` and `rtpL16pay` slice the H.264 video stream and audio stream, load them into RTP packets, and attach timestamps (for later audio/video synchronization).

#### Stage 2: Across the Network Cable (Transport)
Timestamped RTP packets travel over the Ethernet cable at high frequency toward 172.20.2.51 (the PC).

#### Stage 3: PC-Side Reverse Reconstruction (Decode & Render)
1. **Receiving and Depayload (Depayload):** VLC receives the RTP packets, removes the network headers, and reassembles the fragments into a complete H.264 video stream and L16 audio stream.
2. **Decoding (Decode):** * The PC's CPU/GPU starts the video decoder and restores H.264 into displayable frames.
    - Because the audio is a lossless raw stream, almost no decompression is needed.
3. **Synchronization and Playback (Sync & Render):** This is the most critical step. VLC checks the timestamps on audio and video; if video runs ahead of audio, it holds the video back for a few milliseconds. After synchronization, the frames are sent to the display and the audio to the speakers.
