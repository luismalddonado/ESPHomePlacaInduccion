# Phase 0: Research

## Investigation
Use ESPHome `number` components (range 0-9) for each plate. In their `on_value` action, check the corresponding lock global and block ALL adjustments if locked. Otherwise, use `ble_client.ble_write` to send `[x, plate_id]` to `0000b002-...`. Plate IDs: 0x01, 0x02, 0x03.

## ESPHome Implementation Details
All logic will be strictly defined in standard ESPHome YAML using standard components. We will use substitutions to parameterize critical values such as MAC addresses and PINs.

## Validation
Ensure that `esphome config` passes without errors on the generated package.
