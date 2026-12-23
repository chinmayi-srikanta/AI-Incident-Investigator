# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Bad deployment of orders service version v1.1.0 causing database errors

Category: bad_deploy

- The orders service was recently deployed with version v1.1.0. (evidence: E4; supported)
- Logs show frequent errors during checkout due to a missing database column 'inventory_reserved' in version v1.1.0. (evidence: E8; supported)
