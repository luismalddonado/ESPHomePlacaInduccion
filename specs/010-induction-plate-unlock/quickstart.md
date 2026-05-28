# Quickstart

Toggle the Unlock switches in the dashboard before increasing intensity. Toggling a switch or leaving intensity at 0 for 30s immediately stops/locks the plate.

1. Include the package in your main ESPHome YAML file:
```yaml
packages:
  010_induction_plate_unlock: !include packages/010_induction_plate_unlock.yaml
```
2. Compile and run: `esphome run main.yaml`
