# Phase 0: Research

## Investigation
Use ESPHome `globals` (bool, init: true) and template switches for Unlock status. Intercept `set_action` in `number` components. Both `turn_on_action` and `turn_off_action` on switches reset intensity to 0 and send BLE command. ESPHome scripts handle the 30s auto-lock timeout.

## ESPHome Implementation Details
All logic will be strictly defined in standard ESPHome YAML using standard components. We will use substitutions to parameterize critical values such as MAC addresses and PINs.

## Validation
Ensure that `esphome config` passes without errors on the generated package.
