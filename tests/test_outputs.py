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


def _load_report():
    return json.loads(REPORT.read_text())


def test_report_exists_valid_json_exact_keys():
    """Verifies instruction.md success criterion 1: /app/report.json exists, is
    valid JSON, and contains exactly the keys total_requests, unique_ips, top_path."""
    assert REPORT.exists(), "no report.json found"
    data = _load_report()  # raises if not valid JSON
    assert set(data.keys()) == set(EXPECTED.keys()), (
        f"expected exactly keys {sorted(EXPECTED)}, got {sorted(data.keys())}"
    )


def test_total_requests_correct():
    """Verifies instruction.md success criterion 2: total_requests is the number
    of non-empty lines in /app/access.log (6 for the shipped log)."""
    assert _load_report()["total_requests"] == EXPECTED["total_requests"], "wrong total_requests"


def test_unique_ips_correct():
    """Verifies instruction.md success criterion 3: unique_ips is the number of
    distinct client IPs in /app/access.log (3 for the shipped log)."""
    assert _load_report()["unique_ips"] == EXPECTED["unique_ips"], "wrong unique_ips"


def test_top_path_correct():
    """Verifies instruction.md success criterion 4: top_path is the most
    frequently requested path (/index.html for the shipped log)."""
    assert _load_report()["top_path"] == EXPECTED["top_path"], "wrong top_path"
