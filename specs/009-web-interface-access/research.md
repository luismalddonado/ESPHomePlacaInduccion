# Research: Web Interface Access

## Component Selection
- **Decision**: Use the ESPHome `web_server` component.
- **Rationale**: It is the standard way to provide a local web-based dashboard in ESPHome. It supports real-time updates and is compatible with the `esp-idf` framework.

## Configuration Details
- **Port**: Default is 80, which matches the user requirement.
- **Framework**: `esp-idf` is confirmed compatible, though memory consumption should be monitored.
- **Authentication**: Will use the `auth` block for Basic HTTP Authentication.
- **OTA Integration**: Starting with ESPHome 2025.7.0, an explicit `- platform: web_server` entry is needed under `ota:` to allow firmware updates via the browser.

## Security (Vulnerability Note)
- **Observation**: A security flaw (CVE-2025-09-01) was identified in earlier ESPHome versions using `esp-idf`.
- **Mitigation**: Ensure ESPHome version is 2025.8.1 or later. The project constitution already mandates staying compatible with the latest stable version.

## Design Integration
- **Decision**: Add the `web_server` configuration block directly to `main.yaml`.
- **Secrets**: Username and password will be defined in `secrets.yaml`.
