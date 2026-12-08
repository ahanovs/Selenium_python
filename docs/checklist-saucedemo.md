# Чеклист — SauceDemo (Swag Labs)

> **Принято автором 2026-12-08.** Ручной прогон и отчёт — 2026-11-23, 7/7 PASSED
> ([saucedemo-qa.md](saucedemo-qa.md)). Приёмка с запозданием на две недели: пакет
> остался не закоммиченным после сессии. Независимое ревью агента — 2026-12-08
> (13 замечаний, внесены: состав каталога в SD-001, новые кейсы SD-008/SD-009,
> маршруты и статусы). Приоритеты подтверждены.
> Нумерация кейсов: SD-NNN (сквозная TC-NNN занята блоками ThreadQA).
>
> Приложение под тест: **SauceDemo** — https://www.saucedemo.com/
> Файл отдельный, чтобы не смешивать с принятыми блоками ThreadQA в
> [checklist.md](checklist.md); конвенция та же: `- [ ] Проверка (P1|P2|P3)`,
> маршруты «→ кейс» / «→ ручной ориентир». Набор ручной, автоматизация не
> планируется — трассировка на имена автотестов не применяется; кейсы нумеруются
> SD-NNN (сквозная TC-NNN занята блоками ThreadQA).
>
> **Основа:** разведка в браузере 2026-11-23, чёрный ящик (реальные клики и
> ввод с клавиатуры). Учётные данные выведены на странице логина:
> standard_user, locked_out_user, problem_user, performance_glitch_user,
> error_user, visual_user; пароль для всех — secret_sauce.

## Блок SD-A — Авторизация и сессия

- [ ] Логин standard_user / secret_sauce открывает каталог «Products» по адресу /inventory.html (P1) → SD-001
- [ ] Пустая форма логина: оба поля пустые → «Epic sadface: Username is required»; заполнено только имя → «Epic sadface: Password is required»; ошибку закрывает кнопка Dismiss error (P1) → ручной ориентир
- [ ] Неверный пароль → «Epic sadface: Username and password do not match any user in this service», вход не выполняется (P1) → SD-002
- [ ] locked_out_user / secret_sauce → «Epic sadface: Sorry, this user has been locked out.», вход не выполняется (P2) → SD-008
- [ ] Прямой заход на /inventory.html без сессии → редирект на страницу логина и «Epic sadface: You can only access '/inventory.html' when you are logged in.» (P2) → покрыт шагами 5–6 SD-007

## Блок SD-B — Каталог товаров

- [ ] Каталог показывает ровно 6 товаров, у каждого название, описание и цена в формате $X.XX (P1) → SD-001 (шаг 5)
- [ ] Сортировка: по умолчанию Name (A to Z); варианты Name (Z to A), Price (low to high), Price (high to low) дают правильный порядок (замер low→high: $7.99 → $49.99) (P2) → SD-009 (таблица решений)
- [ ] Add to cart: бейдж корзины показывает количество товаров, кнопка товара становится Remove (P1) → SD-003
- [ ] Клик по названию товара открывает карточку: фото, название, описание, цена, Add to cart, кнопка Back to products (P2) → ручной ориентир

## Блок SD-C — Корзина

- [ ] Корзина показывает добавленные товары с количеством (QTY 1), названием и ценой; бейдж совпадает с составом (P1) → SD-004
- [ ] Remove убирает товар из корзины, бейдж возвращается к «Cart, empty» (P2) → ручной ориентир
- [ ] Continue Shopping возвращает в каталог, состав корзины сохраняется (замер 2026-11-23: бейдж «Cart, 1 items» после возврата) (P3) → ручной ориентир

## Блок SD-D — Оформление заказа

- [ ] Валидация формы checkout: пустые поля дают свои ошибки последовательно — «Error: First Name is required» → «Error: Last Name is required» → «Error: Postal Code is required» (P1) → ручной ориентир
- [ ] Заполненная форма ведёт на Checkout: Overview (/checkout-step-two.html): товар с количеством и ценой, оплата SauceCard #31337, доставка Free Pony Express Delivery! (P1) → SD-005
- [ ] Итоги на Overview: Total = Item total + Tax (замер: $29.99 + $2.40 = $32.39) (P2) → SD-005 (сумма проверяется в шагах кейса)
- [ ] Finish → страница «Checkout: Complete!» с заголовком «Thank you for your order!», корзина очищается до «Cart, empty» (P1) → SD-006

## Блок SD-E — Меню и выход

- [ ] Reset App State очищает корзину — бейдж «Cart, empty» (замер 2026-11-23: «Cart, 1 items» → «Cart, empty») (P2) → ручной ориентир
- [ ] Logout через меню возвращает на страницу логина (P1) → SD-007

### Примечания для автоматизации (факты разведки)

- Сайт стабильно размечен data-test: shopping-cart-link, open-menu, close-menu,
  logout-sidebar-link, reset-sidebar-link, inventory-item, inventory-item-name,
  inventory-item-price, add-to-cart-\<slug\>, remove-\<slug\>,
  product-sort-container, item-N-title-link — основа локаторов по правилам
  AGENTS.md (data-testid — высший приоритет).
- Бейдж корзины — aria-label «Cart, empty» / «Cart, N items»; грамматика «1 items»
  — так на стенде, сравнивать по aria-label, не по видимому числу.
- Ошибки логина и checkout — alert с кнопкой Dismiss error; на замере ошибка
  оставалась до закрытия, сама не исчезала.
- Текущий состав каталога (данные стенда, факт для регрессии): Backpack $29.99,
  Bike Light $9.99, Bolt T-Shirt $15.99, Fleece Jacket $49.99, Onesie $7.99,
  Test.allTheThings() T-Shirt (Red) $15.99.
- Cancel на шаге Overview возвращает в каталог /inventory.html (замер
  2026-11-23); в кейс обзора входит как шаг, отдельного пункта не даёт.

### Открытые вопросы (замерить до дизайна кейсов)

- Кнопка «Dynamic Catalog» в меню — поведение не замерено; в чеклист не входит
  до замера.
- Cancel на шаге формы checkout (шаг 1) — не замерен.
- About (href https://saucelabs.com/) — внешняя ссылка; открывается ли в новой
  вкладке — не замерено.
- «Generate PDF order» на финальной странице — поведение не замерено.
- Пользователи problem_user, error_user, visual_user, performance_glitch_user —
  поведение не разведено; включать ли в чеклист — решение автора (может стать
  отдельным блоком).
- Краевые значения полей checkout (спецсимволы, длинные строки, пробелы) —
  класс не разведён; в 18 пунктов основного пути не входит.
- Визуальная часть ошибок (красная рамка полей) — замерен только текст ошибки.
- Zip/Postal Code принимает любые непустые строки («ABCD» доходит до Overview,
  замер 2026-11-23) — формат-валидация отсутствует; в чеклист не включён до
  решения аналитика (вопрос из отчёта [saucedemo-qa.md](saucedemo-qa.md)).
- Решение автора 2026-12-08: пользователи problem_user / error_user /
  visual_user / performance_glitch_user — отдельный блок после приёмки
  основного пакета; заложенное поведение подтверждено ревью по коду стенда.
