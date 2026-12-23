# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion in orders service

Category: connection_pool_exhaustion

- The orders service experienced database connection pool timeouts and checkout database failures. (evidence: E3; supported)
- The number of 503 errors started increasing as available database connections dropped to zero and requests waited for a connection. (evidence: E1, E4, E5, E6; supported)
