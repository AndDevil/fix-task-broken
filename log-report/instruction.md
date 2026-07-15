Analyze the web server access log located at `/app/access.log` and write a JSON summary report to `/app/report.json`.

The JSON object must contain the following keys:
- `total_requests`: The total number of requests (integer).
- `unique_ips`: The number of unique client IP addresses (integer).
- `top_path`: The most frequently requested path (string).
