# Configuration, trust, and privacy

This page is the operator contract for `owncast-agent`. Package-specific endpoint,
authentication, tool-toggle, and model settings remain documented in the
repository README and the installed command's `--help` output. Runtime values
must be injected by the launcher; they do not belong in source, packaged skill
content, traces, or generated reports.

## Capability configuration

The current capability surface is defined by three versioned artifacts:

- the action-routed MCP tools described in the README and `docs/usage.md`;
- the compact canonical skill plus any specialist `WORKFLOW.md` procedures;
- `connector_manifest.yml` and its ontology, mappings, shapes, fixtures,
  migrations, tool-schema fingerprints, and certification metadata.

Treat those artifacts as a unit during release and deployment. Do not enable a
skill whose certification or tool-schema fingerprint does not match the
installed package. Use the compact/intent-oriented tool surface for delegated
agents; expose verbose per-operation tools only for compatibility or debugging.

## Runtime values and secrets

- Supply service endpoints, tenant identifiers, credentials, and model keys
  through environment variables or a mounted secret provider.
- Use non-personal agent aliases and opaque tenant/correlation identifiers.
- Keep developer directories, workstation names, and deployment hostnames out
  of checked-in configuration.
- Bind network transports to an explicitly chosen interface and require the
  deployment's MCP authentication policy before accepting remote traffic.
- Enable optional agent, embedding, evolution, or observability features only
  when their dependencies and backends are configured and healthy.

The checked-in examples use `localhost` for loopback-only development and
`example.invalid` for replaceable network endpoints. Neither value is a
production default.

## TLS trust

Certificate verification is required. For a private certificate authority,
mount a PEM bundle containing the required intermediate and root certificates,
then configure the client environment with `SSL_CERT_FILE` and, for
Requests-compatible clients, `REQUESTS_CA_BUNDLE`. When `uvx` must use the
native platform trust store while resolving packages, set `UV_NATIVE_TLS=true`.

Do not disable verification to work around an incomplete server chain. Keep CA
bundle locations environment-configured and stable for the runtime; never embed
a workstation path or certificate material in MCP configuration.

## Privacy and data governance

The default observability posture is metadata-only. Do not persist prompts,
message bodies, tool inputs/results, document content, raw traces, credentials,
local paths, hostnames, or personal identity unless an approved data contract
explicitly requires it. Keep Langfuse or OTLP content capture disabled unless a
reviewed retention and access policy authorizes it.

When connector ingestion is enabled, each change must carry tenant, ACL,
classification, retention, provenance, and checkpoint/delta metadata. Reject or
quarantine records that cannot satisfy that contract; never silently widen a
tenant scope. Logs and reports should contain counts, status, and opaque
references only.

## Deployment verification

1. Validate the capability bundle and skill metadata against the installed tool
   schemas.
2. Confirm required secrets are present without printing their values.
3. Check the complete TLS chain with certificate verification enabled.
4. Exercise health/readiness and one least-privilege read operation.
5. Confirm traces arrive under the expected opaque tenant/run identifiers and
   contain no captured content.
6. Record only sanitized pass/fail evidence and version identifiers.

## Optional settings

Beyond the required `OWNCAST_URL` and `OWNCAST_TOKEN` (see
[Deployment](deployment.md#configuration-environment)), these settings are
read from the environment. [`.env.example`](https://github.com/Knuckles-Team/owncast-agent/blob/main/.env.example)
is a copy-paste starting point.

| Variable | Meaning | Default |
|---|---|---|
| `OWNCAST_SESSION_FILE` | JSON file where past broadcasts (start, end, peak viewers) are kept for `owncast_get_stream_history`. | `owncast-agent/sessions.json` under the user state directory (`$XDG_STATE_HOME`) |
| `ENABLE_OTEL` | Enable OpenTelemetry export. | `True` in `.env.example` |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | OTLP collector endpoint. | unset |
| `OTEL_EXPORTER_OTLP_PROTOCOL` | OTLP protocol, for example `http/protobuf`. | unset |
| `EUNOMIA_TYPE` | Tool authorization mode: `none`, `embedded` or `remote`. | `none` |
| `EUNOMIA_POLICY_FILE` | Policy file for `embedded` mode. | `mcp_policies.json` |
| `EUNOMIA_REMOTE_URL` | Policy server for `remote` mode. | unset |

## Limiting which tools are exposed

A delegated agent rarely needs every tool. The
tool-visibility policy comes from the shared `scion-sdk` server and applies
the same way to every connector.

- **Server policy.** Set `MCP_ENABLED_TOOLS` / `MCP_DISABLED_TOOLS` (comma-separated
  tool names) and `MCP_ENABLED_TAGS` / `MCP_DISABLED_TAGS` (comma-separated tags),
  or pass `--tools` / `--toolsets` and `--disabled-tools` / `--disabled-toolsets`
  at startup. The command-line flags replace the matching environment list.
- **Per-client narrowing (HTTP transports).** A client may narrow, never widen,
  the server policy with the headers `x-mcp-enabled-tools`, `x-mcp-disabled-tools`,
  `x-mcp-enabled-tags` and `x-mcp-disabled-tags`, or the equivalent query
  parameters `?tools=a,b`, `?disabled_tools=a,b`, `?tags=x` and `?disabled_tags=x`.
- A malformed client filter exposes nothing rather than everything.
