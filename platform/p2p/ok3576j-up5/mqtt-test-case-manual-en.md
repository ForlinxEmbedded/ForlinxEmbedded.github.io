# MQTT Test Manual

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/10/2026 | V1.0 | Initial version of the MQTT communication case manual |

## Overview

This manual describes MQTT communication examples for the evaluation board, including a Mosquitto broker and C and Python MQTT clients.

## Intended Readers

This manual is intended for software developers.

## Application Scope

This manual applies to Linux on the Forlinx OK3576 platform. Adapt the examples as necessary for other platforms.

## Preparation

### Development Environment

Host development environment: VMware 17.0.0, Ubuntu 22.04.3 LTS

U-Boot version: U-Boot 2017.09-g643df32e

Kernel version: Linux 6.1.141

Board operating system: Linux 6.1.141 + buildroot

### MQTT Source Path

Path: `User Materials/5-Examples and Patches/mqtt_demos`

## 1. MQTT Overview

### 1.1 Protocol Overview

MQTT is a lightweight publish/subscribe messaging protocol designed for resource-constrained devices and unreliable networks.

Message Queuing Telemetry Transport (MQTT) was proposed in 1999 by engineers from IBM and Eurotech for satellite monitoring of oil pipelines. It uses a compact message structure to reduce bandwidth and power requirements while supporting reliable communication. Adopted as an international standard in 2016, MQTT is widely used in smart homes, industrial control, vehicle networks, and remote healthcare.

### 1.2 Architecture and Principles

MQTT uses a client-broker architecture with three roles:

- **Publisher**: A client that sends messages to the broker.
- **Broker**: A server responsible for receiving messages, filtering topics, and distributing messages to subscribers.
- **Subscriber**: A client that subscribes to specific topics on the broker to receive messages.

Topic-based routing decouples publishers from subscribers and supports one-to-many delivery.

### 1.3 Technical Features

1. **Lightweight and efficient**: The minimum fixed header of the protocol is only 2 bytes, significantly reducing network overhead.
2. **Quality of Service levels**: Three levels of message delivery assurance are provided:
    - **QoS 0**: At most once, messages may be lost.
    - **QoS 1**: At least once, delivery is guaranteed but duplicates may occur.
    - **QoS 2**: Exactly once, ensuring a message is delivered precisely once through a four-way handshake.
3. **Robustness mechanisms**:
    - **Last Will and Testament**: When a client disconnects unexpectedly, the broker automatically publishes a preset message to the relevant topic.
    - **Keep-alive heartbeat**: PINGREQ/PINGRESP packets maintain a long connection and detect connection status.
4. **Data transparency**: The protocol imposes no restrictions on the message payload format and can carry any type of binary data.

### 1.4 Typical Applications

Typical IoT applications include:

- **Industrial IoT**: Used for command and data exchange between PLCs and servers, such as irrigation gate control.
- **Smart homes**: Connects various sensors and controllers to enable device coordination.
- **Vehicle networks and telemedicine**: Supports low-latency bidirectional communication such as vehicle data reporting and remote device monitoring.
- **Emerging fields**: The protocol is expanding into AI data streams, digital twins, and software-defined vehicles.

## 2. MQTT Communication Example

### 2.1 Test Architecture

The test comprises three components:

- **Broker:** mosquitto, which relays messages between clients.
- **C client:** c_mqtt, based on the Eclipse Paho MQTT C library.
- **Python client:** python_mqtt, based on the paho-mqtt v2 library.

Both clients follow the same test sequence: connect to the broker → subscribe to a topic → publish a message → receive the published message for loopback verification → exit. The test architecture is shown below:

```bash
c_mqtt / python_mqtt ──── publish ──→ mosquitto broker ──→ subscribe ──── c_mqtt / python_mqtt
                        (test/topic)  (127.0.0.1:1883)  (test/topic)
```

### 2.2 MQTT Broker (Mosquitto)

**Note: This section covers broker startup and shutdown only. For details, refer to `mosquitto/Readme.md`.**

The Mosquitto broker listens on port 1883 and permits anonymous connections without authentication in this test configuration. Start the broker before launching either client.

**Start:**

```bash
cd /forlinx_demo/mosquitto
./run.sh
```

**Stop:**

```bash
killall mosquitto
```

### 2.3 C MQTT Client (c_mqtt)

#### 2.3.1 Program Overview

c_mqtt uses the synchronous Eclipse Paho MQTT C client library (libpaho-mqtt3c) to test publication and subscription.

Execution workflow: create client → register message callback → connect to the broker → subscribe to topic → publish message → wait for receive callback → disconnect and exit

#### 2.3.2 Key Code Analysis

1. Create the MQTT client

```c
if ((rc = MQTTClient_create(&client, broker_url, client_id,
        MQTTCLIENT_PERSISTENCE_NONE, NULL)) != MQTTCLIENT_SUCCESS) {
    fprintf(stderr, COLOR_RED "Error: MQTTClient_create failed (rc=%d).\n" COLOR_RESET, rc);
    exit(-1);
}
```

2. Register the message callback (on_message_arrived)

```c
static int on_message_arrived(void *context, char *topic_name, int topic_len, MQTTClient_message *msg)
{
    (void)context;
    (void)topic_len;

    printf("[*] Message received:\n");
    printf("    Topic:   %s\n", topic_name);
    printf("    Payload: %.*s\n", (int)msg->payloadlen, (char *)msg->payload);
    printf("    QoS:     %d\n", msg->qos);

    MQTTClient_freeMessage(&msg);
    MQTTClient_free(topic_name);

    msg_received = 1;
    return 1;
}

if ((rc = MQTTClient_setCallbacks(client, NULL, NULL, on_message_arrived, NULL)) != MQTTCLIENT_SUCCESS) {
    fprintf(stderr, COLOR_RED "Error: MQTTClient_setCallbacks failed (rc=%d).\n" COLOR_RESET, rc);
    MQTTClient_destroy(&client);
    exit(-1);
}
```

3. Configure connection options and connect to the Broker

```c
conn_opts.keepAliveInterval = 20;
conn_opts.cleansession      = 1;

if ((rc = MQTTClient_connect(client, &conn_opts)) != MQTTCLIENT_SUCCESS) {
    fprintf(stderr, COLOR_RED "Error: cannot connect to broker %s (rc=%d, %s).\n" COLOR_RESET,
        broker_url, rc, MQTTClient_strerror(rc));
    MQTTClient_destroy(&client);
    exit(-1);
}
printf(COLOR_GREEN "[√] Connected to broker: %s\n" COLOR_RESET, broker_url);
```

4. Subscribe to a topic

```c
if ((rc = MQTTClient_subscribe(client, topic, qos)) != MQTTCLIENT_SUCCESS) {
    fprintf(stderr, COLOR_RED "Error: subscribe failed (rc=%d).\n" COLOR_RESET, rc);
    MQTTClient_disconnect(client, TIMEOUT_MS);
    MQTTClient_destroy(&client);
    exit(-1);
}
printf("[*] Subscribed to topic: %s\n", topic);
```

5. Publish a message and wait for confirmation

```c
pubmsg.payload    = (void *)payload;
pubmsg.payloadlen = (int)strlen(payload);
pubmsg.qos        = qos;
pubmsg.retained   = 0;

if ((rc = MQTTClient_publishMessage(client, topic, &pubmsg, &token)) != MQTTCLIENT_SUCCESS) {
    fprintf(stderr, COLOR_RED "Error: publish failed (rc=%d).\n" COLOR_RESET, rc);
} else {
    printf("[*] Published to %s: '%s'\n", topic, payload);
    if (MQTTClient_waitForCompletion(client, token, TIMEOUT_MS) == MQTTCLIENT_SUCCESS)
        printf("[*] Delivery confirmed (QoS %d).\n", qos);
}
```

6. Wait for the received message (poll a flag, wait up to 1 s)

```c
printf("[*] Waiting for received message (max 1s)...\n");
for (count = 0; !msg_received && count < RECV_WAIT_LOOPS; count++)
    usleep(10000);

if (!msg_received)
    printf(COLOR_YELLOW "[!] No message received within timeout.\n" COLOR_RESET);
else
    printf(COLOR_GREEN "[√] MQTT publish/subscribe test passed.\n" COLOR_RESET);
```

7. Disconnect and clean up resources

```c
MQTTClient_disconnect(client, TIMEOUT_MS);
MQTTClient_destroy(&client);
printf("[*] Disconnected from broker.\n");
```

#### 2.3.3 Program Compilation

```bash
# Cross compilation
export PATH=$PATH:/home/forlinx/aarch64-buildroot-linux-gnu_sdk-buildroot/bin
make

# Clean
make clean
```

The build generates `c_mqtt/mqtt`.

#### 2.3.4 Program Test

**Prerequisite:** Start the Mosquitto broker on the development board.

**Command-Line Options:**

| **Short Option** | **Long Option** | **Default Value** | **Description** |
| :---: | --- | --- | --- |
| `-b` | `--broker` | `tcp://127.0.0.1:1883` | Broker address |
| `-i` | `--id` | `forlinx_mqtt_test` | Client ID |
| `-t` | `--topic` | `test/topic` | Topic for subscribing and publishing |
| `-m` | `--message` | `Hello from Forlinx MQTT!` | Message content to publish |
| `-q` | `--qos` | `1` | QoS level (0 / 1 / 2) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# Run with default parameters
Target# ./mqtt

# Connect to a remote Broker
Target# ./mqtt --broker tcp://192.168.1.100:1883

# Custom topic and message
Target# ./mqtt --topic sensors/temp --message "25.3"

# Specify QoS=2
Target# ./mqtt --qos 2
```

**Expected Terminal Output (Default Parameters):**

```bash
Target# ./mqtt
mqtt version: 1.0.0                                             # print program version
[*] Initializing MQTT test...                                   # initialization begins
[*] Broker: tcp://127.0.0.1:1883 | Topic: test/topic | QoS: 1  # display current connection parameters
[!] Note: an MQTT broker (e.g. mosquitto) must be running at tcp://127.0.0.1:1883.
                                                                # note: the Broker must be running in advance
[√] Connected to broker: tcp://127.0.0.1:1883                   # successfully connected to the Broker
[*] Subscribed to topic: test/topic                             # subscribed to the topic and can receive its messages
[*] Published to test/topic: 'Hello from Forlinx MQTT!'         # published a message to the same topic
[*] Delivery confirmed (QoS 1).                                 # the Broker confirmed receipt (QoS 1 handshake complete)
[*] Waiting for received message (max 1s)...                    # waiting for the Broker to send the message back to the subscriber
[*] Message received:                                           # received the forwarded message (loopback verification succeeded)
    Topic:   test/topic                                         #   message topic
    Payload: Hello from Forlinx MQTT!                           #   message content (same as published content)
    QoS:     1                                                  #   actual delivery QoS level
[√] MQTT publish/subscribe test passed.                         # the full publish/subscribe flow passed verification
[*] Disconnected from broker.                                   # disconnected and the program exited
```

### 2.4 Python MQTT Client (python_mqtt)

#### 2.4.1 Program Overview

python_mqtt uses paho-mqtt v2 (Callback API v2) to test publication and subscription. The library is included in `python_mqtt/paho/`; no additional installation is required.

Execution workflow: create client → connect to the broker → subscribe to topic in the `on_connect` callback → publish message → wait for receive callback → disconnect and exit

#### 2.4.2 Key Code Analysis

1. Check the paho-mqtt library version

```python
def init_func():
    print(f"[*] Initializing MQTT test...")
    print(f"[*] Broker: {broker} | Topic: {topic} | QoS: {qos}")
    try:
        import paho.mqtt.client as mqtt
        if not hasattr(mqtt, "CallbackAPIVersion"):
            print(f"{COLOR_YELLOW}[!] Warning: paho-mqtt < 2.0.0 detected. Upgrade: pip3 install --upgrade paho-mqtt{COLOR_RESET}")
    except ImportError:
        print(f"{COLOR_RED}Error: paho-mqtt not installed. Run: pip3 install paho-mqtt{COLOR_RESET}",
              file=sys.stderr)
        sys.exit(1)
    print(f"{COLOR_YELLOW}[!] Note: an MQTT broker (e.g. mosquitto) must be running at {broker}.{COLOR_RESET}")
```

2. Create the MQTT client (Callback API v2)

```bash
client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id=client_id,
    protocol=mqtt.MQTTv311
)
client.on_connect = on_connect
client.on_message = on_message
```

3. Connection callback (on_connect) — subscribe to topic after a successful connection

```python
def on_connect(client, userdata, flags, reason_code, properties=None):
    if reason_code == 0:
        print(f"[*] Connected to broker: {broker}.")
        client.subscribe(topic, qos=qos)
        print(f"[*] Subscribed to topic: {topic}")
    else:
        print(f"{COLOR_RED}Error: connection failed, reason_code={reason_code}{COLOR_RESET}",
              file=sys.stderr)
        sys.exit(1)
```

4. Message receive callback (on_message)

```python
def on_message(client, userdata, msg):
    global received
    content = msg.payload.decode("utf-8", errors="replace")
    print(f"[*] Message received:")
    print(f"    Topic:   {msg.topic}")
    print(f"    Payload: {content}")
    print(f"    QoS:     {msg.qos}")
    received = True
```

5. Publish a message and wait for confirmation

```bash
result = client.publish(topic=topic, payload=payload, qos=qos)
if result.rc == mqtt.MQTT_ERR_SUCCESS:
    print(f"[*] Published to '{topic}': '{payload}'")
    if qos > 0:
        result.wait_for_publish(timeout=10)
        print(f"[*] Delivery confirmed (QoS {qos}).")
else:
    print(f"{COLOR_RED}Error: publish failed, rc={result.rc}{COLOR_RESET}", file=sys.stderr)
    client.loop_stop()
    client.disconnect()
    sys.exit(1)
```

6. Wait for the received message (poll a flag, wait up to timeout seconds)

```bash
print(f"[*] Waiting for received message (max {timeout}s)...")
t0 = time.time()
while not received:
    if time.time() - t0 >= timeout:
        print(f"{COLOR_YELLOW}[!] No message received within timeout.{COLOR_RESET}")
        break
    time.sleep(0.01)

if received:
    print(f"{COLOR_GREEN}[√] MQTT publish/subscribe test passed.{COLOR_RESET}")
```

#### 2.4.3 Program Test

**Prerequisite:** Start the Mosquitto broker on the development board.

**Command-Line Options:**

| **Short Option** | **Long Option** | **Default Value** | **Description** |
| :---: | --- | --- | --- |
| `-b` | `--broker` | `tcp://127.0.0.1:1883` | Broker address |
| `-i` | `--id` | `forlinx_mqtt_test` | Client ID |
| `-t` | `--topic` | `test/topic` | Topic for subscribing and publishing |
| `-m` | `--message` | `Hello from Forlinx MQTT!` | Message content to publish |
| `-q` | `--qos` | `1` | QoS level (0 / 1 / 2) |
| — | `--timeout` | `10` | Maximum time to wait for a message (seconds) |
| `-v` | `--version` | — | Print version and exit |
| `-h` | `--help` | — | Print help and exit |

Test Commands:

```bash
# Run with default parameters
Target# python3 mqtt_client.py

# Connect to a remote Broker and increase the timeout
Target# python3 mqtt_client.py --broker tcp://192.168.1.100:1883 --timeout 20

# Custom topic and message
Target# python3 mqtt_client.py --topic sensors/temp --message "25.3"
```

**Expected Terminal Output (Default Parameters):**

```bash
Target# python3 mqtt_client.py
mqtt_client.py version: 1.0.0                                   # print program version
[*] Initializing MQTT test...                                   # initialization begins; check the paho-mqtt library version
[*] Broker: tcp://127.0.0.1:1883 | Topic: test/topic | QoS: 1  # display current connection parameters
[!] Note: an MQTT broker (e.g. mosquitto) must be running at tcp://127.0.0.1:1883.
                                                                # note: the Broker must be running in advance
[*] Connected to broker: tcp://127.0.0.1:1883.                  # the on_connect callback triggered and connected to the Broker
[*] Subscribed to topic: test/topic                             # subscription completed in on_connect and can receive the topic's messages
[*] Published to 'test/topic': 'Hello from Forlinx MQTT!'       # published a message to the same topic
[*] Delivery confirmed (QoS 1).                                 # the Broker confirmed receipt (wait_for_publish returned)
[*] Waiting for received message (max 10s)...                   # waiting for the Broker to send the message back to the subscriber
[*] Message received:                                           # the on_message callback triggered (loopback verification succeeded)
    Topic:   test/topic                                         #   message topic
    Payload: Hello from Forlinx MQTT!                           #   message content (same as published content)
    QoS:     1                                                  #   actual delivery QoS level
[√] MQTT publish/subscribe test passed.                         # the full publish/subscribe flow passed verification
[*] Disconnected from broker.                                   # disconnected and the program exited
```
