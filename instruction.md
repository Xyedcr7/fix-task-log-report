An Apache-style access log is located at `/app/access.log`.

Analyze it and write a JSON summary report to `/app/report.json`.

Success criteria:

1. `/app/report.json` exists and is valid JSON containing exactly these three keys: `total_requests`, `unique_ips`, `top_path`.
2. `total_requests` (integer) — the number of non-empty lines in `/app/access.log`.
3. `unique_ips` (integer) — the number of distinct client IP addresses (the first field of each log line).
4. `top_path` (string) — the single most frequently requested path across GET/POST/PUT/DELETE/HEAD/PATCH requests (e.g. `/index.html`).
