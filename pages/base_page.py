"""Базовый класс страниц: драйвер, общие ожидания и приёмы защиты от флаков.

Страница-наследник описывает только своё: локаторы и действия экрана. Здесь
живёт то, что повторялось в нескольких Page Object'ах: ожидание элемента,
поворот по stale, клик с повтором по эффекту, гидратация React, перезагрузка.
Ассертов здесь нет — страница выполняет действия, проверяют тесты (CODEX.md).
"""

import time
import warnings

from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Лимит попыток обращения к элементу со свежей ссылкой (см. _retried).
STALE_ATTEMPTS = 3

# Стенд отдаёт HTML до гидратации React: клик по кнопке-submit в это время
# вызывает нативную перезагрузку страницы. Capture-слушатель гасит нативную
# отправку; на работу прогидратированных обработчиков кнопки он не влияет.
BLOCK_NATIVE_SUBMIT = (
    "window.addEventListener('submit', e => e.preventDefault(), true);"
)


class BasePage:
    URL = None
    # Таймаут общего ожидания self.wait; страница может задать своё.
    TIMEOUT = 10
    # Прокручивать найденный элемент в центр вьюпорта (см. _element).
    CENTER_IN_VIEW = False
    # JS-предикат гидратации React: возвращает true, когда обработчики
    # навешаны. Страницы без него (None) открываются без ожидания гидратации.
    HYDRATED_SCRIPT = None

    def __init__(self, driver):
        self.driver = driver
        # Stale-игнор на уровне всех ожиданий PO: после refresh/ререндера
        # React вторая волна может убрать элемент между find и проверкой
        # видимости — это «перечитай», а не падение (TC-016, прогон #49:
        # точечный stale-игнор в reload() оказался недостаточным).
        self.wait = WebDriverWait(
            self.driver, self.TIMEOUT,
            ignored_exceptions=(StaleElementReferenceException,),
        )

    def open(self):
        self.driver.get(self.URL)
        if self.HYDRATED_SCRIPT is not None:
            self.driver.execute_script(BLOCK_NATIVE_SUBMIT)
            self.wait_hydrated()

    def reload(self):
        """F5 с ожиданием готовности страницы.

        После refresh React пере-монтирует дерево: состояние не читают, пока
        страница не готова (CI-флейки TC-016 и TC-026).
        """
        self.driver.refresh()
        self.wait_ready()

    def wait_ready(self):
        """Условие «после перезагрузки странице можно действовать».

        По умолчанию — гидратация React для страниц с HYDRATED_SCRIPT; страница
        с другим маркером готовности переопределяет метод (BasicElementsPage).
        """
        if self.HYDRATED_SCRIPT is not None:
            self.wait_hydrated()

    def wait_hydrated(self, timeout=20):
        """Ждёт, пока React навесит обработчики (маркер __reactProps$ на кнопке).

        До гидратации клики и send_keys не срабатывают — обработчиков ещё нет.
        В момент ререндера элемент может временно исчезать из DOM — отсутствие
        кнопки означает «ещё не готово», опрос продолжается. Скрипт-предикат
        задаёт страница: маркером служит её главная кнопка.
        """
        return WebDriverWait(self.driver, timeout).until(
            lambda d: d.execute_script(self.HYDRATED_SCRIPT)
        )

    def _element(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        if self.CENTER_IN_VIEW:
            # Eager-загрузка возвращает управление до монтирования JS-компонентов,
            # поэтому любое обращение к элементу ждёт его видимости. Центрируем
            # прокруткой: вьюпорт на CI ~578px, а липкая шапка сайта перехватывает
            # клики по элементам, оставшимся у верхнего края.
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", element
            )
        return element

    def _retried(self, label, action):
        """Исполняет действие по свежим ссылкам; при stale — ищет элементы заново.

        WebDriverWait игнорирует stale только ВНУТРИ until(): после возврата
        ссылки ререндер React может подменить узел до исполнения команды —
        scrollIntoView в _element, клик, чтение атрибута. Именно в этом окне
        упал TC-016 в Stability #5 (country_button_text, между until и
        scrollIntoView). Каждая попытка ищет элементы заново; повтор помечен
        warning'ом (молчаливые ретраи запрещены — CODEX.md, раздел 8),
        после лимита — честное падение.
        """
        for attempt in range(1, STALE_ATTEMPTS + 1):
            try:
                return action()
            except StaleElementReferenceException:
                if attempt == STALE_ATTEMPTS:
                    raise
                warnings.warn(
                    f"[stale-повтор] {label}: ссылка устарела, ищу заново "
                    f"({attempt}/{STALE_ATTEMPTS})",
                    stacklevel=3,
                )

    def _click_with_effect(self, locator, effect, timeout=15):
        """Клик с повтором по эффекту для непрогретого стенда.

        Первый клик может уйти до гидратации React (обработчиков ещё нет,
        элемент виден, но не отвечает). Оракул — появление эффекта; клик
        повторяется, пока не выйдет общий таймаут, после чего исключение
        уходит тесту (CODEX.md, раздел 8). Повтор помечается warning'ом:
        ретраи не должны быть молчаливыми — частые повторы, попавшие в лог
        прогона, сигнал разбирать стенд (решение автора 2026-10-26).
        """
        deadline = time.monotonic() + timeout
        clicks = 0
        while True:
            self._retried(locator[1], lambda: self._element(locator).click())
            clicks += 1
            try:
                return WebDriverWait(self.driver, 3).until(effect)
            except TimeoutException:
                if time.monotonic() >= deadline:
                    raise
                warnings.warn(
                    f"[эффект-клик] {locator[1]}: клик {clicks} не дал "
                    "эффекта, повторяю",
                    stacklevel=2,
                )
