# OK3568 4.19.206 Buildroot Auto-Starting an Application at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Auto-start Applications on Boot

When viewing the /etc/init.d directory, you will find many script files starting with “K” or “S”. These scripts run automatically during system startup and shutdown: scripts beginning with “S” run at boot, while those beginning with “K” run at shutdown.

In Linux buildroot, the desktop application is launched via the /etc/init.d/S99matrix-browser script file. To auto-start your own application, you can modify this file and replace the desktop application startup command with your own program.

Step 1: Create and compile a runnable “Hello World” Qt application to generate the executable binary file helloworld for the development board;

Step 2: Copy the helloworld file generated in Step 1 to the /usr/bin/ directory on the development board;

Step 3: Modify /etc/init.d/S99matrix-browser as shown in the following code, then save and exit:

#!/bin/sh

. /etc/profile

case "$1" in

start)

                printf "Starting matrix: "
    
                export LC_ALL='zh_CN.utf8'
                    # Uncomment to disable mirror mode
        

                # unset WESTON_DRM_MIRROR
                    export XDG_RUNTIME_DIR=${XDG_RUNTIME_DIR:-/var/run}
        

                export QT_QPA_PLATFORM=${QT_QPA_PLATFORM:-wayland}
    
                {
    
                        # Wait for weston ready
    
                        while [ ! -e ${XDG_RUNTIME_DIR}/wayland-0 ]; do
    
                                sleep .1
    
                        done

<font style="color:#FF0000;">#/usr/bin/matrix-browser -no-sandbox --disable-gpu 127.0.0.1 >> /dev/null \&</font>

<font style="color:#FF0000;">/usr/bin/helloworld</font>

                }&
    
        ;;

stop)

                #killall matrix-browser

killall helloworld

                printf "stop finished"
    
        ;;

\*)

        echo "Usage: $0 {start|stop}"
    
        exit 1
    
        ;;

esac

exit 0

Step 4: Enter the sync command to save changes synchronously, then reboot the development board. You will see the helloworld program start automatically.
