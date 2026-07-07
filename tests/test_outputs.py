import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Ground truth derived from the shipped environment/access.log:
# 6 non-empty lines; IPs {192.168.0.1, 192.168.0.2, 10.0.0.5}; /index.html requested 3x.
EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def test_report_exists():
    """The agent produced a report file."""
    assert REPORT.exists(), "no report.json found"


def test_report_is_valid_json_with_expected_keys():
    """The report is valid JSON and contains exactly the required keys."""
    data = json.loads(REPORT.read_text())
    assert set(data.keys()) == set(EXPECTED.keys()), (
        f"expected keys {sorted(EXPECTED)}, got {sorted(data.keys())}"
    )


def test_report_values_are_correct():
    """The report contains the correct statistics for the shipped access.log."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == EXPECTED["total_requests"], "wrong total_requests"
    assert data["unique_ips"] == EXPECTED["unique_ips"], "wrong unique_ips"
    assert data["top_path"] == EXPECTED["top_path"], "wrong top_path"
