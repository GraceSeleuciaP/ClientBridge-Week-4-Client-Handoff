# Support investigations (evidence-based examples)

These are reproducible training cases. Each conclusion is tied to the event fields written to `app.log`; do not infer causes that are not present in the evidence.

## Ticket 1 — Temporary rate limit
**Symptom:** A refresh took longer than usual but completed.

**Evidence to locate:** Consecutive JSON events for the same request/city: a `WARNING` with `outcome=rate_limited`, `status_code=429`, followed by an `INFO` event with `outcome=success` and a higher `attempt`.

**Root cause:** The provider returned HTTP 429 and the client retried successfully.

**Resolution:** No client data repair is required. Reduce refresh frequency if this repeats; keep the bounded retry policy.

## Ticket 2 — One destination unavailable
**Symptom:** One row shows a stale warning while other destinations remain live.

**Evidence to locate:** `ERROR` events whose `city` matches the row, with `error` indicating the deterministic simulated outage; other city entries show `outcome=success`.

**Root cause:** The selected destination's request failed while other item requests succeeded. The dashboard retained its last successful value for that city.

**Resolution:** Verify provider reachability and city configuration. Disable the simulation after the exercise, then refresh.

## Ticket 3 — Unknown city
**Symptom:** A configured destination has no weather value.

**Evidence to locate:** The row-level error says no matching location was found. The geocoding request event for that city is visible; no successful forecast request follows.

**Root cause:** The configured city did not resolve in the geocoding service. This is a bad tracked-item value, not evidence of a provider-wide outage.

**Resolution:** Correct the city spelling in `config.json` and refresh.
