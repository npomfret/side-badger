# Narrow the trusted edge-proxy range to the pinned edge

Requested by snowmonkey-proxy-common, 2026-12-11.

The Snowmonkey edge proxy now has a fixed address, **`172.23.128.2`**, on `snowmonkey-proxy-network` on staging
(`root@109.228.39.174`) and production (`root@77.68.112.97`). The network hands out dynamic addresses only from
`172.23.0.0/17`, and both edge deploys refuse a network that does not reserve the edge's address
(snowmonkey-proxy-common `scripts/check-proxy-network.py`). Its `docs/PATTERNS.md` realip step now says to trust
`172.23.128.2/32` alone.

This app trusts forwarded client addresses from `172.16.0.0/12`, the whole Docker private range. Roughly ten
unrelated projects' front containers share `snowmonkey-proxy-network` on each host, and any of them can send a
forged `X-Real-IP` to this app and choose the visitor address it sees. That address feeds `$remote_addr` in the site's nginx: its logs and any limits.

The edge proxy belongs to snowmonkey-proxy-common; change only this repository here.

## Change

- `nginx/default.conf`: `set_real_ip_from 172.16.0.0/12;` becomes `set_real_ip_from 172.23.128.2/32;`, and
  the comment above it says why (the edge is pinned; the range let any container on the shared network forge it).

## Done when

- After deploying, real visitor addresses (not `172.23.128.2`, and not one address for everyone) still reach
  the app's logs on production (`side-badger-website-me`). If they show `172.23.128.2` for every request, the trust setting does not match the
  edge: fix it before leaving it deployed, because every visitor then shares one rate-limit bucket.
- Comments that justify the wide range ("a recreated network gets a new subnet") are updated: the edge's address
  is now pinned and guarded.
