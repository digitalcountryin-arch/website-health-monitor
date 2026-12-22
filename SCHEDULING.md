 # Scheduled monitoring

For authorized sites, run `python3 scheduled_monitor.py https://example.com --interval 300 --cycles 12`. Results append to history.jsonl; failed checks emit stderr alerts. Run under your own scheduler for persistent monitoring. No email or SMS delivery is configured. Trusted local use only; do not expose arbitrary URL inputs to untrusted users. Tests mock network checks and sleep.
