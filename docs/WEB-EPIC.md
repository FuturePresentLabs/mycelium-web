# Mycelium Web — content and publishing epic

Status: **first reviewable content increment**
Canonical route: `https://mycelium.fpl.dev/`
Repository: `https://github.com/FuturePresentLabs/mycelium-web`
Epic: `theseus-docs-sheets-mcp-ue4f`
Goal: `theseus-docs-sheets-mcp-a48s`

## 1. Scope

This is a **content and publishing** epic, not a visual redesign.

The existing brand, palette, typography, layout, components, and interaction
patterns stay in place. New material uses the existing section, step, panel,
feature, checklist, code-block, and note patterns. No design-token changes, no
new component system, and no competing site.

The content problem is narrower: the live marketing site does not yet inventory
what the canonical repositories actually support, and it does not carry practical
sync, desktop, sharing, MCP, Spore, fleet, release, or onboarding notes into the
public surface. The fix is to publish verified content and mark the rest.

## 2. Content alternatives considered

### A. Keep the current pages and add only more homepage copy

Good: smallest diff and lowest publishing risk.
Bad: sync, desktop contexts, Spore packaging, fleet behavior, and sharing
boundaries have no durable destination; the homepage becomes a long summary and
the same claims are duplicated.

### B. Create a separate docs site

Good: docs could have their own cadence.
Bad: competing canonical surfaces, two publishing workflows, duplicated claims,
and a second route/auth surface. Rejected.

### C. Add content pages under the canonical site, using existing patterns

Good: one canonical route, one publishing workflow, one review gate, and a clear
home for practical content. Homepage copy stays a summary and links to the
detailed page.
Bad: content ownership and freshness must be explicit.

**Decision: C. Preserve the current visual direction and publish the verified
feature inventory and practical notes in the canonical site.**

## 3. Verified feature inventory

The content below comes from canonical repository docs and tested surfaces. Status
is part of the copy.

| Surface | Verified status | Content source | Public treatment |
|---|---|---|---|
| Shared peer sync | Live Iroh cutover, 2026-11-05 | `docs/peer-sync.md`, `soil-sync-host` tests | Explain local-first commit, durable outbox, anti-entropy, one `unibus/peer/1` session, Mycelium grant, no silent fallback |
| Desktop contexts | Design, 2026-11-07 | `docs/desktop.md` | Explain Desktop/Project/Thread/Worktree/Checkout, declares vs reveals, placeholder/fetch rule; label design |
| Sharing / ACL | Share dialog component is presentation-only; host owns grants | `docs/share-dialog.md`, `docs/principal.md` | Explain intent events, roles, targets, host-owned grants/revocation/audit; no customer ACL UI claim |
| MCP | Wired through Soil config and loopback Operator bridge | `docs/soil-config.md`, `docs/inference.md` | Explain host-selected endpoint, ephemeral token, scrub, `allowed_tools`, `mcp__<server>__<tool>` |
| Live Spores | Early; signed Spore model and capability hosts; Store not shipped | `README.md`, `docs/spore-store.md`, `docs/spore-package.md` | Explain package/grant/launch; no download or full-runtime claim |
| Fleet | Unibus publish/poll wired, 2026-11-07 | `docs/soil-unibus.md` | Explain ordered hub failover, bounded publish/poll, fail closed, no federation claim |
| Releases/downloads | No signed platform artifact published | This repo; release-owner gate | Explicit unavailable states; source install separated from signed binaries |
| Onboarding | Self-host and hosted access request live; hosted provisioning still early access | Current site and `docs/DESIGN.md` | Explain personal/FPL boundary; mark provisioning/SSO/SCIM as pilot or roadmap |

This inventory is the maintenance contract: a status changes only with a source
or test that supports it.

## 4. Information architecture

```text
/                     existing homepage + verified feature summary
/architecture         product boundaries; actual Soil/Spore/sync/fleet vocabulary
/docs                 getting started; sync; desktop contexts; MCP; sharing;
                      live Spores; fleet; prompt patterns
/docs/self-hosting    existing canonical install guide
/releases             channel semantics and honest artifact states
/download             source install + verified signed artifact availability
/security             ACL/sharing boundary and explicit non-claims
```

The only additions to the existing shell are **Docs** in navigation and
Architecture/Releases/Docs links in the footer. Existing `/login`, `/signup`,
Worker name, route, and authentication behavior are untouched.

## 5. Claim boundary

- **Live:** public site, source/self-host guide, hosted access request, existing
  auth routes, shared peer sync (per canonical note), Unibus bus contracts.
- **Wired / early:** MCP loopback bridge, Spore capability contracts and first
  hosts, share-dialog component.
- **Design:** Desktop vocabulary and shared Desktop provisioning.
- **Roadmap / unavailable:** signed macOS/Linux/fungOS artifacts, full Spore
  Store/runtime, customer SSO/SCIM, hosted fleet console, certifications.

No screenshots, customer counts, certifications, live integrations, artifact
URLs, or production data are invented.

## 5a. Personal Desktop demo and catalog gate

The docs include a bounded local recipe using the current Mush source:

```sh
mush desktop create personal-demo --name 'Personal demo' --theme deep
mush attach ~/src/mycelium-web --desktop personal-demo
mush desktop show personal-demo
mush projects --desktop personal-demo
mush origin --cwd ~/src/mycelium-web --json
```

The registry/attach/origin path is covered by source tests. This is not a hosted
provisioning demo and it does not create a team, share a Desktop, or sync a second
machine.

No Spore catalog links are published yet. The Spore owner must verify the id,
version, package digest, and public URL before a link is added. A pending
verification is not a catalog entry.

## 5b. FPL dogfood receipt

This website workstream is itself the dogfood candidate:

- tracked as Marbles epic `theseus-docs-sheets-mcp-ue4f` and goal
  `theseus-docs-sheets-mcp-a48s`;
- discussion and decision log in `docs/WEB-EPIC.md`;
- source/build/link checks and PR #4 recorded;
- preview is a Worker version, not production;
- VFS handoff: `artifacts/mycelium-web/20261206/DOGFOOD-HANDOFF.md`.

Known gaps, recorded rather than hidden:

- `mush desktop list` currently fails on the local `personal.toml` because the
  parser rejects existing keys `marbles_book` and `principal`; no config was
  modified.
- The workstream was not attached to an FPL Desktop because the local Desktop
  registry could not be read cleanly.
- Spore catalog links await owner verification.
- Native Director/repository/security/route-owner review and production
  promotion remain pending.

## 6. Decision log

| Decision | Date | Why |
|---|---|---|
| Preserve existing visual system | 2026-12-06 | Founder correction; no redesign, no new component language |
| Revert unmerged custom CSS/hero visual changes | 2026-12-06 | Keep only existing patterns; content is the increment |
| Use canonical content pages for practical docs | 2026-12-06 | One route, one deploy gate, no competing docs site |
| Publish verified feature inventory with status labels | 2026-12-06 | Separate shipped contracts from design/roadmap |
| Keep existing auth/routes/Worker untouched | 2026-12-06 | No auth or production-routing change |
| No signed download until artifact/digest/signature exist | 2026-12-06 | Trust boundary; unavailable is a valid state |
| Source feature claims from canonical repos/tests | 2026-12-06 | Prevent marketing drift and unverifiable claims |

## 7. Ownership and publishing workflow

| Role | Owns |
|---|---|
| Marbles coordinator | Epic, status, dependencies, decision log |
| Native Director | Product narrative, IA, claim boundary, final editorial review |
| Repository owner (`FuturePresentLabs/mycelium-web`) | Soil source, generated HTML, build/link checks, PR |
| Route owner (`mycelium-landing`, `mycelium.fpl.dev/*`) | Worker version preview and approved promotion |
| Security / VFS owner | ACL, sharing, data-boundary wording |
| Release owner | Verified artifact digests, signatures, channel promotion |

Update flow:

1. Confirm the claim against a canonical repo, test, or owner.
2. Update the relevant `site/pages/*.soil` page and this inventory/decision log.
3. Regenerate `public/` with the pinned Soil bootstrap. Do not alter visual
   tokens or the existing shell unless separately approved.
4. Run build, local-route, link/fragment, and responsive checks.
5. Open a PR with exact commit and a Worker version preview.
6. Native Director + repository owner review; security review for ACL claims;
   release owner review for artifact claims.
7. Route owner promotes the approved version. Preview is not production, and a
   local ack is not fleet replication.

## 8. Acceptance for this increment

- Existing homepage visual direction preserved; unmerged custom visual changes
  removed.
- Homepage copy and feature descriptions expanded using existing components.
- Practical content present for sync, desktop contexts, sharing/ACL, MCP, live
  Spores, fleet, releases, and onboarding where verified.
- Roadmap/unverified surfaces clearly labelled.
- Download page contains no unverified artifact link.
- Exact content diff, preview version, and review receipt recorded on the epic/PR.
