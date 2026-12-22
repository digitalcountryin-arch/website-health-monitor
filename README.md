# website-health-monitor

[![Tests](https://github.com/digitalcountryin-arch/website-health-monitor/actions/workflows/tests.yml/badge.svg)](https://github.com/digitalcountryin-arch/website-health-monitor/actions/workflows/tests.yml)

Inspect HTTP status and response latency for multiple URLs.

## Status
Early experimental prototype by Digital Country.

## Usage
Run python monitor.py https://example.com. Trusted local CLI only. Scheduled checks, SSL expiry and console alerts are available.

## Tests
Run `python -m unittest discover -v` from the repository root.

## Contributing
Submit reproducible issues and tested pull requests. Never include client data or secrets.

## License
See LICENSE.

## Additional commands

- `python3 ssl_check.py example.com`
- `python3 scheduled_monitor.py https://example.com --cycles 2 --interval 60`
- `python3 summary.py history.jsonl`

Alerts are console-only. Observed success percentage is not continuous uptime. See SCHEDULING.md.
