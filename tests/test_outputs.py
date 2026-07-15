import json
from pathlib import Path

# Success Criterion 1: The JSON must contain the key "total_requests" set to the total number of requests in the access log.
def test_total_requests():
    """Verify Success Criterion 1: "total_requests" count is correct in /app/report.json."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json does not exist"
    data = json.loads(report_path.read_text())
    assert data.get("total_requests") == 6, f"Expected 6 requests, got {data.get('total_requests')}"

# Success Criterion 2: The JSON must contain the key "unique_ips" set to the count of unique client IP addresses.
def test_unique_ips():
    """Verify Success Criterion 2: "unique_ips" count is correct in /app/report.json."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json does not exist"
    data = json.loads(report_path.read_text())
    assert data.get("unique_ips") == 3, f"Expected 3 unique IPs, got {data.get('unique_ips')}"

# Success Criterion 3: The JSON must contain the key "top_path" set to the most requested path (URI) in the log.
def test_top_path():
    """Verify Success Criterion 3: "top_path" is correct in /app/report.json."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json does not exist"
    data = json.loads(report_path.read_text())
    assert data.get("top_path") == "/index.html", f"Expected '/index.html', got {data.get('top_path')}"
