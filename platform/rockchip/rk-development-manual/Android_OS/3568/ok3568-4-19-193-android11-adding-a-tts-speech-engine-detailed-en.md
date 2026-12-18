# OK3568 4.19.193 Android 11 Adding a TTS Speech Engine on Android 11

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/07/2025 | V1.0 | Initial release |

## Overview

This guide describes how to add a TTS speech engine on Android 11.

Related links:

- [Android native TextToSpeech TTS Chinese text-to-speech (speech synthesis) - CSDN blog](https://blog.csdn.net/niyuxiao/article/details/134015329)
- [Android 9.0 setting iFlytek speech engine as the default TTS engine - CSDN blog](https://blog.csdn.net/baidu_41666295/article/details/129756712)

Requirement: add a TTS speech engine for the customer's app.

## 1. Installing and Debugging the Speech Engine

Third-party TTS engine APK: [Baidu Netdisk](https://pan.baidu.com/share/init?surl=fSU2SG4j9K-glxZm9KaEbA), extraction code: `xdrb`

- `com.svox.pico`: built into the system, does not support Chinese speech
- `com.svox.classic`: similar to the above, does not support Chinese speech
- `com.google.android.tts`: Google text-to-speech engine, does not support systems below 5.0, size 17.98 MB
- `com.iflytek.speechcloud`: iFlytek speech engine 3.0, supports systems 4.0 and above, size 27.27 MB
- `com.iflytek.speechsuite`: newer iFlytek speech engine, built into most phones since 2018 such as OPPO, vivo, and Huawei
- `com.baidu.duersdk.opensdk`: Duer speech engine 3.0, does not support systems below 5.0, size 11.95 MB
- `com.iflytek.tts`: older iFlytek speech synthesis, does not support systems above 7.0, size 9 MB

```shell
# Set tts_default_synth to the package name of the currently used speech engine
adb shell settings put secure tts_default_synth "com.iflytek.speechcloud"
adb install -r iFlytek Speech Engine APK
```

## 2. Testing in Android Studio

1. Add permissions (read and write permissions)

```xml
<uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE"/>
<uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE"/>
```

2. Layout

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
  xmlns:tools="http://schemas.android.com/tools"
  android:layout_width="match_parent"
  android:layout_height="match_parent"
  android:orientation="vertical"
  tools:context="com.xwr.ndktest.TTSActivity">
  <EditText
    android:id="@+id/et_input"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:hint="Text Input" />

  <Button
    android:id="@+id/btn_speech"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:text="speech" />
</LinearLayout>
```

### TextToSpeech Introduction

1. Constructor:

```java
// Use the default engine
TextToSpeech(Context context, TextToSpeech.OnInitListener listener)
// Use a specified engine
TextToSpeech(Context context, TextToSpeech.OnInitListener listener, String engine)
```

2. `textToSpeech.setLanguage()`: sets the speech language
3. `textToSpeech.speak()`: plays the speech
4. `textToSpeech.setPitch()`: sets the pitch; a larger value makes the voice sharper, a smaller value deeper
5. `textToSpeech.setSpeechRate()`: sets the speech rate; a lower value slows the speech (0.5 is half the normal rate), a higher value speeds it up (2.0 is twice the normal rate)

First initialize `TextToSpeech`, then convert (this example uses the default TTS engine).

```java
public class TTSActivity extends AppCompatActivity implements TextToSpeech.OnInitListener {
    private static final String TAG = "TTSActivity";
private TextToSpeech textToSpeech;
 
private EditText inputEt;
 
private Button speechBtn;
 
@Override
protected void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    setContentView(R.layout.activity_tts);
    speechBtn = findViewById(R.id.btn_speech);
    inputEt = findViewById(R.id.et_input);
    init();
}
 
private void init() {
    textToSpeech = new TextToSpeech(this, this);
    // Set the target language for TTS
    int result = textToSpeech.setLanguage(Locale.ENGLISH);
    if (result != TextToSpeech.LANG_COUNTRY_AVAILABLE
            && result != TextToSpeech.LANG_AVAILABLE) {
        Toast.makeText(TTSActivity.this, "The TTS engine does not support reading this language for now!",
                Toast.LENGTH_SHORT).show();
    }
    // Set the voice pitch: a higher value results in a sharper (female-like) voice,
    // a lower value produces a deeper (male-like) voice, 1.0 is the standard pitch
    textToSpeech.setPitch(1.0f);
    // Set the speech rate: 1.0 represents the normal speaking speed
    textToSpeech.setSpeechRate(0.9f);
    // Set click listener for the speech button
    speechBtn.setOnClickListener(new View.OnClickListener() {
        @Override
        public void onClick(View v) {
            // Play the input text via TTS
            textToSpeech.speak(inputEt.getText().toString(),
                    TextToSpeech.QUEUE_ADD, null);
        }
    });
}
 
@Override
public void onInit(int status) {
    // TTS initialization completed successfully
    if (status == TextToSpeech.SUCCESS) {
        Log.d(TAG, "init success");
    } else {
        Log.d(TAG, "init fail");
    }
}
 
@Override
protected void onDestroy() {
    super.onDestroy();
    // Interrupt the ongoing TTS utterance
    textToSpeech.stop();
    // Release all TTS engine resources
    textToSpeech.shutdown();

}
    }
```

## 3. Apps That Use Text-to-Speech on Android 11 Should Declare INTENT_ACTION_TTS_SERVICE in AndroidManifest.xml

```xml
<queries>
  <intent>
    <action android:name="android.intent.action.TTS_SERVICE" />
  </intent>
</queries>
```

## 4. Preinstall Once the Speech Engine Works

Preinstalling the APK is not covered here.

## 5. Obtaining the Default Engine in the System

Source path: `frameworks/base/core/java/android/speech/tts/TtsEngines.java`

```java
 public TtsEngines(Context ctx) {
          mContext = ctx;
      }
  
      /**
       * @return the default TTS engine. If the user has set a default, and the engine
       *         is available on the device, the default is returned. Otherwise,
       *         the highest ranked engine is returned as per {@link EngineInfoComparator}.
       */
      public String getDefaultEngine() {
          String engine = getString(mContext.getContentResolver(),
                  Settings.Secure.TTS_DEFAULT_SYNTH);
          return isEngineInstalled(engine) ? engine : getHighestRankedEngineName();
      }
 ...
```

`Settings.Secure.TTS_DEFAULT_SYNTH` is the package name of the default engine.

## 6. Initializing and Loading the Variable in the Database

Source path: `frameworks/base/packages/SettingsProvider/res/values/defaults.xml`

```xml
<resources>
  <bool name="def_dim_screen">true</bool>
  <integer name="def_screen_off_timeout">60000</integer>
  <integer name="def_sleep_timeout">-1</integer>
  <bool name="def_airplane_mode_on">false</bool>
  <bool name="def_theater_mode_on">false</bool>
  <!-- Comma-separated list of bluetooth, wifi, and cell. -->
  <string name="def_airplane_mode_radios" translatable="false">cell,bluetooth,wifi,nfc,wimax</string>
  <string name="airplane_mode_toggleable_radios" translatable="false">bluetooth,wifi,nfc</string>
  <string name="def_bluetooth_disabled_profiles" translatable="false">0</string>
  +    <string name="default_tts_engine" translatable="false">com.iflytek.speechcloud</string>
```

Source path: `frameworks/base/packages/SettingsProvider/src/com/android/providers/settings/DatabaseHelper.java`

```java
  private void loadSecureSettings(SQLiteDatabase db) {
          SQLiteStatement stmt = null;
...
              loadIntegerSetting(stmt, Settings.Secure.SLEEP_TIMEOUT,
                      R.integer.def_sleep_timeout);
  +            loadStringSetting(stmt, Settings.Secure.TTS_DEFAULT_SYNTH,R.string.default_tts_engine);
              /*
               * IMPORTANT: Do not add any more upgrade steps here as the global,
               * secure, and system settings are no longer stored in a database
               * but are kept in memory and persisted to XML.
               *
               * See: SettingsProvider.UpgradeController#onUpgradeLocked
               */
          } finally {
              if (stmt != null) stmt.close();
          }
      }
```

## 7. Problems Encountered

### 7.1 The App Plays No Sound

Try a different engine.
