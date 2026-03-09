import requests
import time
import subprocess

PROM_URL = "http://prometheus-service:9090/api/v1/query"

def get_error_rate():
    query = 'up'
    try:
        r = requests.get(PROM_URL, params={'query': query})
        return len(r.json()['data']['result'])
    except:
        return 0

def rollback():
    print("Error detected! Rolling back to v1...")
    subprocess.run([
        "kubectl",
        "scale",
        "deployment",
        "hello-v2",
        "--replicas=0"
    ])

while True:
    metric = get_error_rate()

    if metric == 0:
        rollback()

    time.sleep(10)