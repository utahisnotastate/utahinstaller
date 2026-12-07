# Security Policy

## Supported versions

| Version | Supported |
|---------|-----------|
| latest (main) | Yes |

## Hardening posture (Golden Master Dec 2026)

- Prefer **Ed25519-signed** topological manifests and SHA-256 delta bundles over unsigned blobs.
- Installer stubs must not fetch over public unauthenticated tunnels; use Tailscale / loopback only for admin endpoints.
- Lazarus / Formon repair paths must verify artifact digests before applying node patches.
- Never embed API keys, cloud tokens, or PII in manifests or example packs.

## Reporting a vulnerability

Email or message the repository owner privately. Do not open a public issue with a working exploit against production firm appliances.

## Scope notes

UtahInstaller reconstructs applications from DAG manifests. Treat untrusted manifests as hostile code: run builds in an isolated workspace with a scrubbed environment.
