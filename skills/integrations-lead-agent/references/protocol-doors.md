# Protocol doors

One core holds the rules, limits and record. Each protocol (tool server, agent-to-agent, REST, inbound
webhooks, JSON-RPC) is one thin adapter: one folder, one route, one registry entry and one conformance driver.

Rules for every door:

1. Credentials resolve through the same call, whatever the door.
2. Every door shares one rate-limit bucket per caller (key `rate_limit`), so a caller cannot multiply its limit by
   switching protocols.
3. Only adapters may build the caller identity. A source-level boundary test fails the build if core code builds one.
4. Every action is a named core action, so the secret scan, caps, metering and the audit row are identical on every
   door.

Adding a door: write the adapter, register it, run the shared conformance cases through its driver and show the
audit rows match an existing door for the same action.
