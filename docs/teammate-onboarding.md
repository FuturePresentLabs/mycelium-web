# Teammate onboarding: Mycelium Web, Desktops, sharing, and MCP

Status: **runbook draft for the Mycelium Web epic. Verified surfaces are marked; everything else is explicitly unavailable.**

Pinned evidence:

- Mycelium website repo: `FuturePresentLabs/mycelium-web` at `4269d4c6229aa05904c76eb44b11bcc9527e0c15`
- MCP source under review: `FuturePresentLabs/singularity` at `7ba9429cfb2f1bf4cee193519df1395cb419d54c`
- Live MCP OAuth health: `https://mcp.fpl.dev/health` returns `{"ok":true,"service":"mycelium-mcp-oauth","version":"0.1.0","origin":"agora-one"}`
- Live MCP resource metadata: `https://mcp.fpl.dev/.well-known/oauth-protected-resource`
- Live MCP authorization-server metadata: `https://mcp.fpl.dev/.well-known/oauth-authorization-server`
- Marketing site: `https://mycelium.fpl.dev/` returns HTTP 200
- Hosted login entry: `https://m.fpl.dev/` returns HTTP 303 to the FPL Auth flow

Do not duplicate the identity system. Canonical ownership and deeper detail:

- [FPL Auth / Mycelium login](https://github.com/FuturePresentLabs/mycelium-control-plane/blob/main/docs/AUTH.md)
- [local-first UX and sync model](https://github.com/FuturePresentLabs/mycelium-control-plane/blob/main/docs/UX.md)
- [Desktop segmentation](https://github.com/mycelium-linux/mycelium/blob/master/docs/desktop-segmentation.md)
- [Unified MCP architecture](https://github.com/ajmwagar/theseus/blob/master/docs/mcp-unified-architecture.md)
- [MCP operator reference](https://github.com/ajmwagar/theseus/blob/master/integrations/mcp/README.md)
- [Marbles: scoped MCP deployment](https://github.com/fungOS/mycelium) — `docsrepl-deploy-p0`
- [Marbles: per-principal Desktop data and share tickets](https://github.com/mycelium-linux/mycelium) — `mycelium-edtf`
- [Marbles: grants/consent/sharing contract](https://github.com/mycelium-linux/mycelium) — `mycelium-pux2`

## 1. What is verified now

| Surface | Status | Evidence |
|---|---|---|
| Marketing site | Live | HTTP 200 |
| Hosted login entry | Live; delegates to FPL Auth | HTTP 303 |
| FPL SSO OIDC login | Live | `m.fpl.dev` is an OIDC client of `https://sso.fpl.dev`; PKCE, state, nonce, `/userinfo` |
| MCP OAuth discovery | Live | protected-resource and authorization-server metadata above |
| MCP OAuth endpoint | Live | `/health` version `0.1.0` |
| Scoped MCP tools | Source-tested | 38/38 integration tests passed |
| Personal vs FPL Desktop isolation | Source-tested with disposable identities | Desktop-boundary tests |
| Shared Desktop visibility | Source-tested | shared resources visible; private agent not visible |
| Cross-device sync | **Not production-verified** | local-first model documented; do not promise turnkey sync |
| Hosted team/SSO/SCIM | **Not available for self-serve** | FPL Auth currently admits a single allowed domain; Better Auth/SSO work remains |
| Child-agent delegation | **Disabled** | Desktop-scoped child delegation is not enforced yet |

## 2. Account and Desktop model

- **FPL Auth owns the account.** Mycelium does not create a second IdP.
- **Personal Desktop** is private to its principal.
- **FPL Desktop** is a shared Work Desktop. Selecting it must be explicit; a Personal request must not silently cross into FPL.
- **No Neo GUI is part of this runbook.**
- A missing or ambiguous Desktop selection fails closed. Do not invent a default from a hostname or email.

## 3. Ordinary teammate setup

1. Open `https://mycelium.fpl.dev/`.
2. Use **Log in** and complete the FPL Auth passkey/magic-link flow at `https://sso.fpl.dev`.
3. The browser returns to `m.fpl.dev`; confirm the account and active Desktop.
4. Keep Personal and Work separate. A shared Work Desktop is a separate selection, not a rename of Personal.
5. Connect a model key or use the hosted credit path only when the plan and consent screen say it is available.
6. For team work, use the shared Desktop and only the files/records explicitly shared there. Copied data cannot be clawed back by revocation.

**Unavailable:** self-serve hosted signup for non-`fpl.dev` domains, automatic team provisioning, SCIM, and turnkey cross-device sync. Do not tell a teammate these work until the owner ships them.

## 4. MCP client setup

### Remote OAuth client

Use this for clients that support remote MCP servers with OAuth.

```text
Server URL: https://mcp.fpl.dev/mcp
```

1. Add the server URL in the client.
2. The client discovers `https://mcp.fpl.dev/.well-known/oauth-protected-resource` and the authorization server metadata.
3. Complete FPL SSO.
4. Review the consent screen. Select only the resource/operation families you need. Read and write are separate choices.
5. Reconnect after a consent catalog revision. An old token does not silently widen.
6. First call:

```text
Call auth_whoami and summarize my principal, issuer, subject, scopes, consent, and effective Desktop/project scope. Do not make any changes.
```

Expected: the client sees only the scopes and project/task scope granted to that principal. A different subject, issuer, tenant, or expired delegation is denied.

### Local stdio client

Use only on the operator's own machine, with a disposable or local principal during testing.

```sh
MYCELIUM_MCP_ALLOW_WRITE=0 \
MYCELIUM_MCP_LOCAL_SCOPES='mcp:read' \
node integrations/mcp/mycelium-mcp.mjs --stdio
```

Do not put tokens or secrets in command arguments, checked-in config, prompts, or logs. For remote HTTP tests, keep the bearer in an environment variable or the client's protected credential store.

## 5. Scoped agent delegation

- The OAuth gateway signs a **short-lived subject/tenant delegation**. The backend verifies it and ignores caller-supplied identity headers.
- The SSO token is not forwarded to providers.
- Provider access uses an exact subject/tenant Geode lease for one declared operation.
- Read, routine write, and sensitive operations are separate grants.
- Child-agent/Desktop delegation is **not** enabled. Do not use it in this onboarding.

## 6. Tested copyable prompts

These are copyable prompts for a connected MCP client. They are **tool-contract tested with disposable identities**, not proof that every prompt has been run against a live production account. Start read-only.

1. **Identity**
   > Call `auth_whoami` and summarize my principal, issuer, subject, scopes, consent, and effective project/task/Desktop scope. Do not change anything.
   Tested by: `issuer/subject binding denies a same-email identity from a different IdP`; `auth_whoami` contract.

2. **Desktop boundary**
   > Call `desktops_list` and show only the Desktops I can access. Mark which one is Personal and which is shared. Do not read files.
   Tested by: `desktops_list returns only authorized Desktops and their books`; `an explicit Personal request does not silently cross into the FPL book`.

3. **Shared versus private agents**
   > List the agents visible in the shared FPL Desktop. Do not show another member's private agent.
   Tested by: `shared Desktop members see shared resources but never each other's private agent`.

4. **Bounded task read**
   > Call `tasks_list` with `project: "mycelium"`, `limit: 5`, and no status filter. Report the lineage, cursor, and that the total is not known.
   Tested by: `tasks_list stays bounded and reports the selected lineage`; `reads label store-wide scope, cursor, and exact lineage without inventing a total`.

5. **Cross-project denial**
   > Try to read one task from a project outside my granted task scope. Report the exact denial and do not retry against another project.
   Tested by: `a restricted principal cannot read another principal's task project or inventory`; `a task outside the project ACL is refused before it is returned`.

6. **Dry-run write**
   > Use `tasks_propose` to draft one routine task update. Do not apply it. Show the before/after diff and the approval needed.
   Tested by: `a dry-run bulk plan diffs without writing; apply is idempotent`.

7. **Revision safety**
   > Read one task, then call `tasks_update` with a stale `expect_revision`. Report the current revision; do not overwrite.
   Tested by: `a stale revision is refused and an update with the current revision succeeds`.

8. **Consent scope**
   > List my current MCP tool consent. Explain which write or sensitive tools are absent because I did not grant them.
   Tested by: `consent filters tools/list and denies an unselected operation`; `consent selection is explicit and a revision bump does not broaden authority`.

9. **Marbles activation**
   > List the activated read-only Spore operations and inspect one manifest digest. Do not activate or invoke anything.
   Tested by: `Marbles activation is explicit and invocation is consent-scoped`.

10. **Provider inspection**
    > Call `providers_list` and `providers_inspect` for the providers my tenant allows. Show operations and installed Spore identity; do not invoke one.
    Tested by: provider registry/bridge tests; `a signed delegation carries subject and tenant without a bearer token`.

11. **Expired delegation**
    > Reuse an expired signed delegation against a provider and report the denial. Do not request a new credential or token.
    Tested by: `a delegation cannot be replayed after its short expiry`; `the gateway forwards signed subject/tenant delegation and revoke is immediate`.

12. **History scope**
    > Search my own recent sessions for a synthetic phrase, limited to my allowed roots. Do not accept a filesystem path from me.
    Tested by: `history search forwards only the principal's roots and denies an unknown principal`.

For any prompt where the client reports an unavailable tool, stop. Do not ask the agent to work around a missing grant, call a provider directly, or manufacture a token.

## 7. Troubleshooting

| Symptom | Check | Do not do |
|---|---|---|
| Login loops or returns to the wrong origin | Use the exact registered redirect `https://m.fpl.dev/v1/auth/callback`; confirm FPL Auth domain admission | Do not add an ad-hoc redirect or a second auth service |
| MCP client cannot discover the server | Fetch the two `.well-known` documents above; confirm `/mcp` health | Do not paste a static bearer into a public client |
| `auth_whoami` shows the wrong tenant | Check signed `companies[]` membership and explicit Desktop selection | Do not add a hand-maintained tenant table |
| Personal data appears in FPL | Stop; report a Desktop-boundary bug | Do not copy it back or broaden the share |
| Write tool absent | Check `mcp:tasks:write`, `MYCELIUM_MCP_ALLOW_WRITE`, and the project write grant | Do not use direct `mb` or shell access as a workaround |
| Sensitive tool absent | Sensitive operations require a separate approval and `mcp:tasks:sensitive` | Do not retry with a narrower-looking routine tool |
| Delegation denied | Check the 60-second expiry, audience, issuer, subject, and revocation | Do not forward the SSO token |
| Old tools still appear | Reauthorize after the consent catalog revision | Do not assume an old token carries new authority |

## 8. Evidence

Run:

```sh
node --test integrations/mcp/test/*.test.mjs \
  tests/mcp-delegation.test.mjs \
  tests/mcp-oauth-delegation.test.mjs
```

Observed on 2026-12-06 at `singularity` `7ba9429`: **38 tests passed, 0 failed**. The suite uses synthetic subjects, tenants, credentials, a synthetic provider sidecar, and a synthetic Geode socket. No live SSO, Geode, customer, or production credential is used.

The live checks above are metadata/health only. No live provider write, customer send, team provisioning, or destructive operation was performed.
