
**Source:** RemoteOK public API — real jobs, no login needed, no ToS risk.

**1. Why this over the obvious alternative?**
A real browser automating LinkedIn is higher effort and risks getting an
account banned. A direct API call with retries and delays shows the same
pacing/resilience pattern without that risk.

**2. Trade-off made under time pressure:**
Only one User-Agent, no proxy rotation, minimal error handling. With more
time I'd rotate headers and add a second source as a backup.

**3. Where I used AI:**
Used Claude to scaffold the retry loop and DB insert. Verified it actually
retries on failure and doesn't crash on missing fields before submitting.
