# OK3568 4.19.193 Android 11 System Test APIs (Usable Directly in AS)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/07/2025 | V1.0 | Initial release |

## Overview

This guide describes methods for testing Android system APIs.

## 1. Obtaining the CPU ID

Obtaining the CPU ID generally means obtaining its device serial number.

```java
127|console:/ # cat /proc/cpuinfo
...
processor       : 3
BogoMIPS        : 48.00
Features        : fp asimd evtstrm aes pmull sha1 sha2 crc32 atomics fphp asimdhp cpuid asimdrdm lrcpc dcpop asimddp
CPU implementer : 0x41
CPU architecture: 8
CPU variant     : 0x2
CPU part        : 0xd05
CPU revision    : 0

Hardware        : Forlinx OK3568-C Board
#这个是我们要的
Serial          : b101b2ed7a776de1
```

```java
public static String getCPUSerial() {
            String str = "", strCPU = "", cpuAddress = "0000000000000000";
            try {
                //读取CPU信息
                Process pp = Runtime.getRuntime().exec("cat /proc/cpuinfo");
                InputStreamReader ir = new InputStreamReader(pp.getInputStream());
                LineNumberReader input = new LineNumberReader(ir);
                //查找CPU序列号
                for (int i = 1; i < 100; i++) {
                    str = input.readLine();
                    if (str != null) {
                        //查找到序列号所在行
                        if (str.indexOf("Serial") > -1) {
                            //提取序列号
                            strCPU = str.substring(str.indexOf(":") + 1, str.length());
                            //去空格
                            cpuAddress = strCPU.trim();
                            break;
                        }
                    }else{
                        //文件结尾
                        break;
                    }
                }
            } catch (IOException ex) {
                //赋予默认值
                ex.printStackTrace();
            }
            return cpuAddress;
        }
```

## 2. Setting a Static IP (JDK 30)

For Android 9 and earlier, refer to the following methods:

- [NetUtils.java - staticIp - Gitee.com](https://gitee.com/love_k/staticIp/blob/master/app/src/main/java/com/ys/setstaticip/NetUtils.java)
- [MainActivity.java - staticIp - Gitee.com](https://gitee.com/love_k/staticIp/blob/master/app/src/main/java/com/ys/setstaticip/MainActivity.java)

The RK3568 runs Android 11, so the above methods do not apply.

Approach: create a `StaticIpConfiguration` instance from `iFace`, `address`, `mask`, `gateway`, and `dns`, then create an `IpConfiguration` instance from `StaticIpConfiguration`, and finally use reflection to find the `setConfiguration` interface of `EthernetManager` to configure it.

Note: **on Android 11, reflection access to hidden APIs is restricted**, so after using this method in an app you need to platform-sign the APK; otherwise the configuration will fail. APK signing is not covered here. On Android 12, because the `StaticIpConfiguration` class is a system API, the APK needs to add `sharedUserId`, otherwise it cannot access the class variables.

```xml
<uses-permission android:name="android.permission.WRITE_SECURE_SETTINGS"
  tools:ignore="ProtectedPermissions" />
<uses-permission android:name="android.permission.NETWORK_STACK"
  tools:ignore="ProtectedPermissions" />
<uses-permission android:name="android.permission.MAINLINE_NETWORK_STACK"
  tools:ignore="ProtectedPermissions" />

12的客户自行添加一下：android:sharedUserId="android.uid.system"
```

```java
import android.content.ContentResolver;
import android.content.Context;
import android.provider.Settings;
 
import java.lang.reflect.Constructor;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.net.InetAddress;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Map;   
     /**
     * 设置以太网静态态获取IP
     */  
    @Override
    public boolean setStaticIpConfig(String iFace, String mEthIpAddress, String mEthNetmask, String mEthGateway, 
        String mEthdns1, String mEthdns2) throws RemoteException {
        if(!iFace.equals("eth0") && !iFace.equals("eth1")){
            return false;
        }
      
        int prefixLength = maskStr2InetMask(mEthNetmask);   
        if (mEthIpAddress.isEmpty() || prefixLength ==0 || mEthGateway.isEmpty()
            || mEthdns1.isEmpty()) {    
            return false;
        }
        
        try {
            Class<?> ethernetManagerCls = Class.forName("android.net.EthernetManager");
            //获取EthernetManager实例
            Object ethManager = mContext.getSystemService("ethernet");
            //创建StaticIpConfiguration
            Object staticIpConfiguration = newStaticIpConfiguration(mEthIpAddress, mEthNetmask, mEthGateway, mEthdns1, mEthdns2);
            //创建IpConfiguration
            Object ipConfiguration = newIpConfiguration(staticIpConfiguration);
            //获取EthernetManager的setConfiguration()
            Method setConfigurationMethod = ethernetManagerCls.getDeclaredMethod("setConfiguration", String.class, ipConfiguration.getClass());
            //保存静态ip设置
            saveIpSettings(mContext, mEthIpAddress, mEthNetmask, mEthGateway, mEthdns1, mEthdns2);
            //设置静态IP
            setConfigurationMethod.invoke(ethManager, iFace, ipConfiguration);
            return true;
        } catch (Exception e) {
            e.printStackTrace();
            return false;
        }
    }

    /**
     * 获取长度
     */
    private static int getPrefixLength(String mask) {
        String[] strs = mask.split("\\.");
        int count = 0;
        for (String str : strs) {
            if (str.equals("255")) {
                ++count;
            }
        }
        return count * 8;
    }

    //掩码转整数
    public static int maskStr2InetMask(String maskStr) {
        StringBuffer buffer ;
        String str;
        int inetmask = 0;
        int count = 0;
        /*
    	 * check the subMask format
    	 */
        Pattern pattern = Pattern.compile("(^((\\d|[01]?\\d\\d|2[0-4]\\d|25[0-5])\\.){3}(\\d|[01]?\\d\\d|2[0-4]\\d|25[0-5])$)|^(\\d|[1-2]\\d|3[0-2])$");
        if (pattern.matcher(maskStr).matches() == false) {
            Log.e("33333","subMask is error");
            return 0;
        }

        String[] ipSegment = maskStr.split("\\.");
        for(int n =0; n<ipSegment.length;n++) {
            buffer = new StringBuffer(Integer.toBinaryString(Integer.parseInt(ipSegment[n])));
            str = buffer.reverse().toString();
            count=0;
            for(int i=0; i<str.length();i++) {
                i=str.indexOf("1",i);
                if(i==-1)
                    break;
                count++;
            }
            inetmask+=count;
        }
        return inetmask;
    }

    /**
     * 获取StaticIpConfiguration实例
     */
    private static Object newStaticIpConfiguration(String address, String mask, String gate, String dns1, String dns2) throws Exception {
        Class<?> staticIpConfigurationCls = Class.forName("android.net.StaticIpConfiguration");
        //实例化StaticIpConfiguration
        Object staticIpConfiguration = staticIpConfigurationCls.newInstance();
        Field ipAddress = staticIpConfigurationCls.getField("ipAddress");
        Field gateway = staticIpConfigurationCls.getField("gateway");
        Field domains = staticIpConfigurationCls.getField("domains");
        Field dnsServers = staticIpConfigurationCls.getField("dnsServers");
        //设置ipAddress
        ipAddress.set(staticIpConfiguration, newLinkAddress(address, mask));
        //设置网关
        gateway.set(staticIpConfiguration, InetAddress.getByName(gate));
        //设置掩码
        domains.set(staticIpConfiguration, mask);
        //设置dns
        ArrayList<InetAddress> dnsList = (ArrayList<InetAddress>) dnsServers.get(staticIpConfiguration);
        dnsList.add(InetAddress.getByName(dns1));
        if (!dns2.isEmpty()) {
            dnsList.add(InetAddress.getByName(dns2));
        }
        return staticIpConfiguration;
    }

    /**
     * 获取LinkAddress实例
     */
    private static Object newLinkAddress(String address, String mask) throws Exception {
        Class<?> linkAddressCls = Class.forName("android.net.LinkAddress");
        Constructor<?> linkAddressConstructor = linkAddressCls.getDeclaredConstructor(InetAddress.class, int.class);
        return linkAddressConstructor.newInstance(InetAddress.getByName(address), getPrefixLength(mask));
    }

    /**
     * 获取IpConfiguration实例
     */
    private static Object newIpConfiguration(Object staticIpConfiguration) throws Exception {
        Class<?> ipConfigurationCls = Class.forName("android.net.IpConfiguration");
        Object ipConfiguration = ipConfigurationCls.newInstance();
        //设置StaticIpConfiguration
        Field staticIpConfigurationField = ipConfigurationCls.getField("staticIpConfiguration");
        staticIpConfigurationField.set(ipConfiguration, staticIpConfiguration);
        //获取ipAssignment、proxySettings的枚举值
        Map<String, Object> ipConfigurationEnum = getIpConfigurationEnum(ipConfigurationCls);
        //设置ipAssignment
        Field ipAssignment = ipConfigurationCls.getField("ipAssignment");
        ipAssignment.set(ipConfiguration, ipConfigurationEnum.get("IpAssignment.STATIC"));
        //设置proxySettings
        Field proxySettings = ipConfigurationCls.getField("proxySettings");
        proxySettings.set(ipConfiguration, ipConfigurationEnum.get("ProxySettings.STATIC"));
        return ipConfiguration;
    }

        /**
     * 获取IpConfiguration的枚举值
     */
    private static Map<String, Object> getIpConfigurationEnum(Class<?> ipConfigurationCls) {
        Map<String, Object> enumMap = new HashMap<>();
        Class<?>[] enumClass = ipConfigurationCls.getDeclaredClasses();
        for (Class<?> enumC : enumClass) {
            Object[] enumConstants = enumC.getEnumConstants();
            if (enumConstants == null) continue;
            for (Object enu : enumConstants) {
                enumMap.put(enumC.getSimpleName() + "." + enu.toString(), enu);
            }
        }
        return enumMap;
    }

        /**
     * 保存静态ip设置
     */
    private static void saveIpSettings(Context context, String address, String mask, String gate, String dns1, String dns2) {
        ContentResolver contentResolver = context.getContentResolver();
        Settings.Global.putString(contentResolver, "ethernet_static_ip", address);
        Settings.Global.putString(contentResolver, "ethernet_static_mask", mask);
        Settings.Global.putString(contentResolver, "ethernet_static_gateway", gate);
        Settings.Global.putString(contentResolver, "ethernet_static_dns1", dns1);
        Settings.Global.putString(contentResolver, "ethernet_static_dns2", dns2);
    }
```

## 3. Setting DHCP (JDK 30)

Note: **on Android 11, reflection access to hidden APIs is restricted**, so after using this method in an app you need to platform-sign the APK; otherwise the configuration will fail. APK signing is not covered here.

```java
<uses-permission android:name="android.permission.WRITE_SECURE_SETTINGS"
tools:ignore="ProtectedPermissions" />
<uses-permission android:name="android.permission.NETWORK_STACK"
tools:ignore="ProtectedPermissions" />
<uses-permission android:name="android.permission.MAINLINE_NETWORK_STACK"
tools:ignore="ProtectedPermissions" />
```

```java
    /**
     * 设置以太网动态获取IP
     */
    @Override
    public boolean setDynamicIpConfig(String iFace) {
        if(!iFace.equals("eth0") && !iFace.equals("eth1")){
            return false;
        }
        try {
            Class<?> ethernetManagerCls = Class.forName("android.net.EthernetManager");
            //获取EthernetManager实例
            Object ethManager = mContext.getSystemService("ethernet");
            //创建IpConfiguration
            Class<?> ipConfigurationCls = Class.forName("android.net.IpConfiguration");
            Object ipConfiguration = ipConfigurationCls.newInstance();
            //获取ipAssignment、proxySettings的枚举值
            Map<String, Object> ipConfigurationEnum = getIpConfigurationEnum(ipConfigurationCls);
            //设置ipAssignment
            Field ipAssignment = ipConfigurationCls.getField("ipAssignment");
            ipAssignment.set(ipConfiguration, ipConfigurationEnum.get("IpAssignment.DHCP"));
            //设置proxySettings
            Field proxySettings = ipConfigurationCls.getField("proxySettings");
            proxySettings.set(ipConfiguration, ipConfigurationEnum.get("ProxySettings.NONE"));
            //获取EthernetManager的setConfiguration()
            Method setConfigurationMethod = ethernetManagerCls.getDeclaredMethod("setConfiguration", String.class, ipConfiguration.getClass());
            //设置动态IP
            setConfigurationMethod.invoke(ethManager, iFace, ipConfiguration);
            return true;
        } catch (Exception e) {
            e.printStackTrace();
            return false;
        }
    }
```

## 4. Running Shell Commands from an Android App

```java
import java.io.DataOutputStream;
import java.io.IOException;
/*一般情况当Runtime.getRuntime().exec("su");后
* Runtime.getRuntime().exec("ifconfig eth0 192.168.1.222");即可生效。
* 无效时可以试试下面的方法，
* 前提是系统已经为了你的shell命令的执行为你的app配置了足够的权限，例如root以及selinux
*/
// 1、不需要返回值
public static void forlinxShellExec(String cmd){
try {
    Process suProcess = Runtime.getRuntime().exec("su");
    DataOutputStream os = new DataOutputStream(suProcess.getOutputStream());
    os.writeBytes(cmd + "\n");
    os.writeBytes("exit\n");
    os.flush();
    os.close();
    suProcess.waitFor();
} catch (IOException | InterruptedException e) {
        e.printStackTrace();
    }
}
// 2、需要返回值
public static String getCPUSerial() {
    String str = "", strCPU = "", cpuAddress = "0000000000000000";
    try {
        Process pp = Runtime.getRuntime().exec("cat /proc/cpuinfo");
        InputStreamReader ir = new InputStreamReader(pp.getInputStream());
        LineNumberReader input = new LineNumberReader(ir);
        for (int i = 1; i < 100; i++) {
            str = input.readLine();
            if (str != null) {
                if (str.indexOf("Serial") > -1) {
                    strCPU = str.substring(str.indexOf(":") + 1, str.length());
                    cpuAddress = strCPU.trim();
                    break;
                }
            }else{
                break;
            }
        }
    } catch (IOException ex) {
        ex.printStackTrace();
    }
    return cpuAddress;
}
```
