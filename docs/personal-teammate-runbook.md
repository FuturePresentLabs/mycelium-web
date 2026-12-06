# Personal teammate MCP runbook

Status: **personal-first demo path. Live SSO/OAuth allow testing is blocked on a disposable identity; no FPL membership is required by the target demo.**

## Verified live endpoints

- MCP endpoint: `https://mcp.fpl.dev/mcp`
- Resource metadata: `https://mcp.fpl.dev/.well-known/oauth-protected-resource`
- Authorization server: `https://mcp.fpl.dev/.well-known/oauth-authorization-server`
- SSO: `https://sso.fpl.dev`
- Health: `https://mcp.fpl.dev/health` → `{"ok":true,"service":"mycelium-mcp-oauth","version":"0.1.0","origin":"agora-one"}`
- Unauthenticated `/mcp` → HTTP 401 with `WWW-Authenticate` resource metadata
- Unauthenticated `tools/list` → HTTP 401
- RFC 7009 revoke with an unknown token → HTTP 200 `{}`

## Supported client contract

Use an MCP client that supports:

- Streamable HTTP MCP;
- OAuth 2 Authorization Code + PKCE (`S256`);
- loopback redirect;
- dynamic client registration or a pre-registered client;
- explicit consent selection.

Canonical setup:

```text
Server: https://mcp.fpl.dev/mcp
Issuer: https://mcp.fpl.dev
SSO:    https://sso.fpl.dev
```

## Personal-only flow

1. Add the MCP server URL.
2. Complete SSO.
3. Select **Personal** explicitly. Do not rely on a default or hostname.
4. Consent to read-only tools first.
5. Call `auth_whoami`; confirm the Personal Desktop id, principal, scopes and consent.
6. Use only the disposable personal Desktop and the test project.

Do not request FPL/Work Desktop access for this demo. FPL must be a separate explicit grant.

## Available personal workflows

| Workflow | Tool | Status |
|---|---|---|
| Identity | `auth_whoami` | Contract-tested; live SSO blocked |
| List Desktops | `desktops_list` | Contract-tested |
| Select Personal | `desktops_select` | Contract-tested |
| Personal tasks | `tasks_list`, `tasks_get` | Contract-tested |
| Scoped task write | `tasks_create`, `tasks_update` | Contract-tested; needs disposable write grant |
| Personal files | `vfs_list`, `vfs_stat`, `vfs_read` | Contract-tested |
| Personal file write | `vfs_write`, `vfs_mkdir` | Contract-tested; needs disposable write grant |
| Personal Spores | `spores_list`, `spores_inspect` | Shows installed/activated catalog only; no activation via MCP |

Tested evidence at `singularity` `7ba9429`:

```sh
node --test integrations/mcp/test/mycelium-desktop-boundary.test.mjs \
  integrations/mcp/test/mycelium-mcp.test.mjs
```

Observed: **6 passed, 0 failed**, including Personal Desktop isolation, cross-Desktop write denial, bounded tasks, and task-project ACL denial.

## Consent and revoke

- Read and write are separate consent selections.
- Reconnect after a catalog revision; old tokens do not gain new tools.
- Revoke from the client or `POST https://mcp.fpl.dev/revoke` with the issued token.
- After revoke, a new `tools/list` must fail with 401; a stale session must reauthorize.
- Do not put tokens in chat, prompts, logs, or checked-in files.

## Exact blocker

The live backend currently has `MYCELIUM_MCP_REQUIRE_TENANT=1` and every allowed principal has tenant `fpl`. A personal-only disposable identity without FPL membership cannot pass the current live gate.

One owner action is required:

> Provision/authorize a disposable FPL Auth personal identity, then add it to the MCP allowlist and principal policy with `tenant` absent or a personal tenant, `desktops: ["personal-<name>"]`, no FPL Desktop, read-only test project by default, optional editor grant only on a disposable subtree, and `sensitive: false`.

Until that lands, this runbook is **contract-tested only** for the personal path and live allow/deny remains unverified. No production invite, grant, secret, or FPL membership was created.
