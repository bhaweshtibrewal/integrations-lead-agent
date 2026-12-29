# Worked example: adding OAuth and a new client at Company A

Invented company, invented numbers. Company A sells a project tracker. It has a REST API, a key-only MCP server with
12 tools and outbound webhooks. Goal: let Client A, Client B and Client C connect, with OAuth.

## 1. Connection surface (from the code)

| Way in | Path | Auth | Finding |
|---|---|---|---|
| MCP endpoint | `/mcp` | key | no OAuth yet |
| REST API | `/api/v1/` | key | rate limited per IP only |
| Webhooks | outbound | HMAC, no timestamp | replay possible |
| Protected resource metadata | missing | n/a | needed for OAuth clients |

## 2. Plan (task briefs for Integrations Engineer Agent)

1. Add `/.well-known/oauth-protected-resource` and a 401 with `WWW-Authenticate` on `/mcp`. Done when an
   unauthenticated call returns 401 with `resource_metadata`.
2. Add authorization server metadata, PKCE and exact redirect matching. Done when the OAuth tests pass.
3. Add a timestamp to the webhook signature. Done when a replayed delivery older than 5 minutes is rejected.
4. Add per-key and per-tool limits (60 calls a minute, 10 for `export_report`). Done when the 61st call gets 429.

Route changes for limits go to Platform Engineering Lead Agent as a request.

## 3. Review of brief 1

```text
src/mcp/auth.ts:42, Major, 401 has no WWW-Authenticate header, add resource_metadata pointing to the metadata URL
src/mcp/tools/search.ts:18, Minor, query input has no max length, cap at 500 characters
```

One fix round. Approved with Minors on the second pass. OAuth diff sent to Security Engineer Agent with the code only.

## 4. Compatibility table after proof runs

| Client | Auth | Label | Evidence |
|---|---|---|---|
| Client A | OAuth | Proven | proof run by QA Engineer Agent, 12 of 12 tools called, 2026-03-02 |
| Client B | key | Documented | vendor docs read 2026-02-20 |
| Client C | key | Untested | none |

## 5. Hand-back

Public words go to Product Marketing Manager Agent: "Works with Client A. Should work with Client B." Client C stays
out of public copy. Listing drafts wait for the owner to submit.
