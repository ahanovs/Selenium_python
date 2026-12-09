"""Ожидание готовности Selenium Grid до старта тестов (docker-compose).

depends_on в compose ждёт только старта контейнера, а не готовности сервиса:
Chrome внутри selenium/standalone-chrome отдаёт /status через несколько секунд
после запуска. Таймаут — exit 1, compose с --abort-on-container-exit остановит
прогон с внятной причиной вместо россыпи ошибок коннекта.
"""

import os
import sys
import time
import urllib.request

remote_url = os.environ.get("SELENIUM_REMOTE_URL", "http://chrome:4444/wd/hub")
status_url = remote_url.split("/wd/hub")[0] + "/status"
deadline = time.time() + 60

while time.time() < deadline:
    try:
        with urllib.request.urlopen(status_url, timeout=2) as response:
            if response.status == 200:
                print(f"Grid готов: {status_url}")
                sys.exit(0)
    except Exception as error:  # noqa: BLE001 — любая ошибка коннекта = «ещё не готов»
        print(f"Жду Grid ({error.__class__.__name__})...")
    time.sleep(1)

print(f"Grid не ответил за 60 с: {status_url}")
sys.exit(1)
