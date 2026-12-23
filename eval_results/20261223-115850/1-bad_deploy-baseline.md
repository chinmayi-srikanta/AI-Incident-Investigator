# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database schema mismatch after deployment causing checkout errors

Category: bad_deploy

- There are 181 occurrences of 500 errors on the /checkout endpoint. (evidence: E1; supported)
- Requests are split between versions v1.0.0 and v1.1.0, indicating a deployment is active. (evidence: E1; supported)
- The top error explicitly states 'checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist' appearing 181 times. (evidence: E1; supported)
