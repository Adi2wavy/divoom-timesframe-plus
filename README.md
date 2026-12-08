# Divoom TimesFrame Plus

Experimental local Home Assistant custom integration for Divoom TimesFrame (HTTP port 9000). No cloud credentials required.

## Installation
Add this repository to HACS as a custom Integration repository, install, restart Home Assistant, then add Divoom TimesFrame Plus under Devices & services. Enter your device IPv4 address. Alternatively copy the integration directory into custom_components and restart.

## Features
Brightness and clock ID sensors, refreshed every 60 seconds; send_text action for a single configured device.

```yaml
action: divoom_timesframe_plus.send_text
data:
  text: "Hello from Home Assistant"
  color: "#00FF00"
```

Keep the device API on a trusted local network. Do not expose port 9000 to the internet. This version has not been runtime-tested in Home Assistant.


## 0.2.0 experimental controls
Adds display power buttons, brightness slider, numeric clock selection and a text input. Commands are not hardware-tested. Existing sensor IDs are unchanged. RGB and image/dashboard transport are not implemented. The text action can be used in HA automations to send sensor values; visual delivery depends on the active clock and firmware.
