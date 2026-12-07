from datetime import datetime, timezone

utc_now = datetime.now(timezone.utc).date()
print(utc_now)