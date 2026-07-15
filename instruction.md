Analyze the Apache-style access log located at `/app/access.log` and save the results as a JSON report to `/app/report.json`. The output JSON file must match these criteria:
1. The JSON must contain the key "total_requests" set to the total number of requests in the access log.
2. The JSON must contain the key "unique_ips" set to the count of unique client IP addresses.
3. The JSON must contain the key "top_path" set to the most requested path (URI) in the log.
