# Phase 0: Research

## Investigation
Use ESPHome `wifi`, `time` (sntp), and `ble_client` components. The MAC address will be parameterized using ESPHome `substitutions` block.

## ESPHome Implementation Details
All logic will be strictly defined in standard ESPHome YAML using standard components. We will use substitutions to parameterize critical values such as MAC addresses and PINs.

## Validation
Ensure that `esphome config` passes without errors on the generated package.
