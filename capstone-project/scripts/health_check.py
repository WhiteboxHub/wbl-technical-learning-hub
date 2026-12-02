"""
Friday AM & Exit Check: Pre-flight and post-deployment health check script.
Verifies liveness, readiness, and dependencies before live audience demos.
"""
import sys
import os
import json
import urllib.request
import urllib.error

BASE_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

def check_endpoint(name: str, path: str, expected_status: int = 200) -> bool:
    url = f"{BASE_URL}{path}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "HealthCheckScript/1.0"})
        with urllib.request.urlopen(req, timeout=3) as resp:
            status_code = resp.getcode()
            body = json.loads(resp.read().decode("utf-8"))
            if status_code == expected_status:
                print(f" [PASS] {name} ({url}) -> Status: {status_code}")
                if "story_anchor" in body:
                    print(f"        Anchor: {body['story_anchor']}")
                return True
            else:
                print(f" [FAIL] {name} ({url}) -> Unexpected Status: {status_code}")
                return False
    except urllib.error.URLError as e:
        print(f" [FAIL] {name} ({url}) -> Connection error: {e}")
        return False
    except Exception as e:
        print(f" [FAIL] {name} ({url}) -> Error: {e}")
        return False

def main():
    print("=" * 65)
    print("  CAPSTONE PRE-DEMO HEALTH CHECK")
    print(f"  Target: {BASE_URL}")
    print("=" * 65)

    checks = [
        ("Liveness Probe (Chef Breathing)", "/healthz/live"),
        ("Readiness Probe (Kitchen Prepped)", "/healthz/ready"),
        ("System Diagnostics", "/healthz"),
        ("Menu Cache Retrieval", "/api/v1/menu"),
        ("Live Kitchen Stats", "/api/v1/stats"),
    ]

    results = [check_endpoint(name, path) for name, path in checks]

    print("-" * 65)
    if all(results):
        print("  [SUCCESS] All health checks passed. Environment is STABLE.")
        print("=" * 65)
        sys.exit(0)
    else:
        print("  [ALERT] Some checks failed! Calm diagnosis required.")
        print("=" * 65)
        sys.exit(1)

if __name__ == "__main__":
    main()
