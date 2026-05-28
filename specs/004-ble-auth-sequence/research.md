# Phase 0: Research

## Investigation
Use ESPHome `on_connect` automation within `ble_client`. Step 1: `ble_write` PIN to `0000b004-...`. Delay or wait for response, Step 2: `ble_write` 0x01 to `0000b002-...`.

## ESPHome Implementation Details
All logic will be strictly defined in standard ESPHome YAML using standard components. We will use substitutions to parameterize critical values such as MAC addresses and PINs.

## Validation
Ensure that `esphome config` passes without errors on the generated package.
