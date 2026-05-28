# Quickstart

No new physical entity is created in ESPHome, but the proxy service is automatically discovered by Home Assistant's Bluetooth integration.

1. Include the package in your main ESPHome YAML file:
```yaml
packages:
  011_ble_proxy: !include packages/011_ble_proxy.yaml
```
2. Compile and run: `esphome run main.yaml`
