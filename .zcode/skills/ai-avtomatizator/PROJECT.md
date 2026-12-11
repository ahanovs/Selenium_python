# Карта проекта Selenium Portfolio

## Основные файлы

- `CODEX.md` — обязательные правила написания и ревью автотестов.
- `requirements.txt` — selenium, pytest, allure-pytest, ruff, pytest-repeat;
  версии закреплены, обновление — отдельным коммитом с прогоном набора.
- `ruff.toml` — правила линтера (`python -m ruff check .`).
- `pages/` — Page Object'ы: общий слой `base_page.py` (`BasePage`)
  и страницы-наследники; `tests/` — тесты и `conftest.py`.
- `docs/checklist.md` и `docs/test-cases/` — дизайн (автор — человек).
- `.github/workflows/ci.yml` — ruff + pytest + Summary & Notify в Telegram.
- `.github/workflows/stability-check.yml` — понедельная охота на флейки (каждый тест ×3).
- `.githooks/pre-push` — гейт перед пушем (линт + тесты). Активация на клоне:
  `git config core.hooksPath .githooks`

## Приложение под тест

ThreadQA XPath Practice Hub — https://lms.threadqa.ru/xpath-practice-hub
Карта страниц, замеры локаторов и грабли стенда:
[PROJECT.md чеклистёра](../ai-cheklistyor/PROJECT.md).

## Команды

```bash
python -m ruff check .
python -m pytest tests/ -q
python -m pytest tests/<файл> --count 10 -q   # проверка на флапы
```

## Состояние на 2026-10-07

- Блок 1 автоматизирован: `tests/test_basic_elements.py` — TC-001…TC-018,
  27 тест-инстансов (TC-008 и TC-014 параметризованы). Page Object:
  `pages/basic_elements_page.py`, фикстура: `tests/conftest.py`
  (Selenium Manager, headless при `HEADLESS=1`, eager, окно 1280×720).
- Чистый ×10 полного набора: 210 прогонов, ноль падений (2026-10-07).
  Инцидент: два параллельных прогона писали в один лог — результаты
  смешались; не запускать два pytest одновременно на этой машине.
- Локаторы модалки/тостов — см. грабли в PROJECT.md ai-cheklistyor
  (видимый оверлей, скрытая копия с modal-title, тосты без role).
- maxlength: при наборе ограничивает до 500; программная установка
  (`arguments[0].value`) обходит — использовано в TC-018.
- Стенд бывает непрогретым (утро/нагрузка): отдаёт HTML до гидратации React —
  первый клик по видимой кнопке не срабатывает (фокус есть, эффекта нет).
  Паттерн: `BasePage._click_with_effect` — клик с повтором по эффекту,
  оракул = появление эффекта, общий лимит 15 с (CODEX.md, раздел 8).
  Поймано ночным регрессом 2026-10-09: 3 падения из 29 (tc004, tc008×2).

## Состояние на 2026-12-11

- Общий слой страниц — `pages/base_page.py` (`BasePage`): драйвер и `self.wait`
  с stale-игнором, `_element`, `_retried`, `_click_with_effect`, `open()` с
  ожиданием гидратации React, `reload()` + `wait_ready()`.
- Страница-наследник задаёт `URL`, локаторы и действия экрана, а поведение —
  тремя атрибутами: `TIMEOUT` (общее ожидание), `CENTER_IN_VIEW` (прокрутка
  найденного элемента в центр — липкая шапка стенда перехватывает клики у
  верхнего края) и `HYDRATED_SCRIPT` (JS-предикат гидратации; `None` — стенд
  открывается без ожидания, как `BasicElementsPage` и `BroFrontPage`).
- Дубли убраны из страниц: `_element` был в четырёх PO; `_click_with_effect`,
  `wait_hydrated` и `open()` со слушателем submit — в двух. Не возвращать
  копии в страницы: класс проблемы чинится в общем слое (SKILL.md, уроки
  CI-флейков).
