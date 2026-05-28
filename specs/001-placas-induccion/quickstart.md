# Quickstart

Deploy the `001_placas_induccion.yaml` package which includes wifi, time, and ble_client configurations.

1. Include the package in your main ESPHome YAML file:
```yaml
packages:
  001_placas_induccion: !include packages/001_placas_induccion.yaml
```
2. Compile and run: `esphome run main.yaml`
