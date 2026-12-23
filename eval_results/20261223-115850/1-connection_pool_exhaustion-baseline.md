# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool timeout

Category: connection_pool_exhaustion

- The service experienced 42 errors related to database connection pool timeouts, specifically timing out waiting 3 seconds for an orders database connection across both /orders and /checkout endpoints. (evidence: E1; supported)
- This resulted in 42 HTTP 503 errors (32 on /orders and 10 on /checkout). (evidence: E1; supported)
