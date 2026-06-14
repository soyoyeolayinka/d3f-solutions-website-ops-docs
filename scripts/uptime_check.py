import json
import sys
import time
import urllib.request

url = sys.argv[1] if len(sys.argv) > 1 else 'https://d3fsolutions.com.ng'
started = time.time()
try:
    with urllib.request.urlopen(url, timeout=10) as response:
        status = response.getcode()
        ok = 200 <= status < 400
except Exception as exc:
    result = {'url': url, 'ok': False, 'error': str(exc)}
else:
    result = {'url': url, 'ok': ok, 'status_code': status, 'latency_ms': round((time.time() - started) * 1000, 2)}
print(json.dumps(result, indent=2))
