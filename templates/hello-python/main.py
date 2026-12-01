"""Example OFMS integration.

Shows the contract between worker and integration without any library:
- settings arrive as JSON in OFMS_SETTINGS;
- each secret from the manifest arrives as an environment variable with its own name
  (here DEMO_TOKEN). Never print a secret: everything on stdout ends up in the logs;
- output on stdout and stderr becomes the integration's log in the worker;
- the worker stops the process with SIGTERM and gives it 10 seconds to finish.

Reading and writing RabbitMQ messages (OFMS_AMQP_URL) is added with the Python SDK.
"""

import json
import os
import signal
import sys
import time

running = True


def stop(signum, frame):
    global running
    running = False


def main() -> int:
    settings = json.loads(os.environ.get("OFMS_SETTINGS", "{}"))
    greeting = settings.get("greeting", "Hello")
    interval = settings.get("intervalSeconds", 10)
    signal.signal(signal.SIGTERM, stop)

    token = os.environ.get("DEMO_TOKEN", "")
    print(f"hello-python started, greeting every {interval} s", flush=True)
    print(f"DEMO_TOKEN is {'set' if token else 'missing'} ({len(token)} characters)", flush=True)
    count = 0
    while running:
        count += 1
        print(f"{greeting} #{count}", flush=True)
        # Sleep in small steps so SIGTERM is handled quickly.
        deadline = time.monotonic() + interval
        while running and time.monotonic() < deadline:
            time.sleep(0.2)

    print("hello-python stopped", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
