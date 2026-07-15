import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json does not exist"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_exists():
    """Verifies the criterion: 'write a JSON summary report to `/app/report.json`'"""
    assert REPORT_PATH.exists(), "no report.json found"


def test_total_requests():
    """Verifies the criterion: 'total_requests: The total number of requests (integer)'"""
    data = load_report()
    assert "total_requests" in data, "missing 'total_requests' key in report"
    assert isinstance(data["total_requests"], int), "'total_requests' must be an integer"
    assert data["total_requests"] == 6, f"Expected total_requests to be 6, got {data['total_requests']}"


def test_unique_ips():
    """Verifies the criterion: 'unique_ips: The number of unique client IP addresses (integer)'"""
    data = load_report()
    assert "unique_ips" in data, "missing 'unique_ips' key in report"
    assert isinstance(data["unique_ips"], int), "'unique_ips' must be an integer"
    assert data["unique_ips"] == 3, f"Expected unique_ips to be 3, got {data['unique_ips']}"


def test_top_path():
    """Verifies the criterion: 'top_path: The most frequently requested path (string)'"""
    data = load_report()
    assert "top_path" in data, "missing 'top_path' key in report"
    assert isinstance(data["top_path"], str), "'top_path' must be a string"
    assert data["top_path"] == "/index.html", f"Expected top_path to be '/index.html', got {data['top_path']}"
