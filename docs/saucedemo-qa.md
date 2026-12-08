# SauceDemo (www.saucedemo.com) — QA-документ

Замеры и прогон: 2026-11-23, Chrome, вручную. Пароль всех тестовых пользователей: secret_sauce.

## 1. Список страниц

| Страница | URL | Содержимое |
|---|---|---|
| Логин | https://www.saucedemo.com/ | форма Username / Password / Login; ошибки с кнопкой Dismiss error; выведен список тестовых пользователей |
| Каталог | /inventory.html | 6 товаров (название, описание, цена), сортировка 4 варианта, Add to cart / Remove, бейдж корзины (видимый числовой — только когда в корзине есть товары), гамбургер-меню |
| Карточка товара | /inventory-item.html?id=N | фото, название, описание, цена, Add to cart, Back to products |
| Корзина | /cart.html | строки товара (QTY, название, цена), Remove, Continue Shopping, Checkout |
| Checkout шаг 1 | /checkout-step-one.html | форма First Name / Last Name / Zip/Postal Code, Continue, Cancel, валидация пустых полей |
| Checkout шаг 2 | /checkout-step-two.html | Overview: состав заказа, оплата SauceCard #31337, доставка Free Pony Express Delivery!, итоги, Cancel, Finish |
| Checkout финал | /checkout-complete.html | «Thank you for your order!», Back Home, Generate PDF order |
| Гамбургер-меню | на всех страницах приложения | All Items, Dynamic Catalog (подменю: Lazy Load, Spinner, Slider), About → saucelabs.com, Logout, Reset App State |
| Футер | на всех страницах | ссылки X / Facebook / LinkedIn, Terms of Service, Privacy Policy |

Тестовые пользователи: standard_user, locked_out_user, problem_user, performance_glitch_user, error_user, visual_user. Поведение последних четырёх не разведено.

Перепроверка по итогам внешнего ревью (2026-11-23, скриншотами с живого сайта): меню Dynamic Catalog с подменю Lazy Load / Spinner / Slider подтверждено. Уточнение по бейджу: при пустой корзине видимого бейджа нет вовсе — «Cart, empty» это aria-имя (доступное имя) ссылки корзины; при наличии товаров виден числовой бейдж (1, 2, …), aria-имя — «Cart, N items».

## 2. Чек-лист

**Авторизация и сессия**

- [ ] Логин standard_user / secret_sauce открывает каталог «Products» по адресу /inventory.html (P1)
- [ ] Пустая форма логина: оба поля пустые → «Epic sadface: Username is required»; заполнено только имя → «Epic sadface: Password is required»; ошибку закрывает кнопка Dismiss error (P1)
- [ ] Неверный пароль → «Epic sadface: Username and password do not match any user in this service», вход не выполняется (P1)
- [ ] locked_out_user / secret_sauce → «Epic sadface: Sorry, this user has been locked out.», вход не выполняется (P2)
- [ ] Прямой заход на /inventory.html без сессии → редирект на логин и «Epic sadface: You can only access '/inventory.html' when you are logged in.» (P2)

**Каталог товаров**

- [ ] Каталог показывает ровно 6 товаров, у каждого название, описание и цена в формате $X.XX (P1)
- [ ] Сортировка: по умолчанию Name (A to Z); Name (Z to A), Price (low to high), Price (high to low) дают правильный порядок (P2)
- [ ] Add to cart: бейдж корзины показывает количество товаров, кнопка товара становится Remove (P1)
- [ ] Клик по названию товара открывает карточку: фото, название, описание, цена, Add to cart, Back to products (P2)

**Корзина**

- [ ] Корзина показывает добавленные товары с количеством (QTY 1), названием и ценой; бейдж совпадает с составом (P1)
- [ ] Remove убирает товар из корзины: видимый числовой бейдж исчезает, aria-имя ссылки корзины становится «Cart, empty» (P2)
- [ ] Continue Shopping возвращает в каталог, состав корзины сохраняется (P3)

**Оформление заказа**

- [ ] Валидация формы: пустые поля дают ошибки последовательно — «Error: First Name is required» → «Error: Last Name is required» → «Error: Postal Code is required» (P1)
- [ ] Заполненная форма ведёт на Checkout: Overview: товар с количеством и ценой, оплата SauceCard #31337, доставка Free Pony Express Delivery! (P1)
- [ ] Итоги на Overview: Total = Item total + Tax (замер: $29.99 + $2.40 = $32.39) (P2)
- [ ] Finish → страница «Checkout: Complete!» с заголовком «Thank you for your order!», корзина очищается: видимый бейдж исчезает, aria-имя ссылки корзины — «Cart, empty» (P1)
- [ ] Текущее поведение стенда: Zip/Postal Code принимает любые непустые строки — «ABCD» проходит к Overview без ошибки валидации (замер 2026-11-23) (P3)

**Меню и выход**

- [ ] Reset App State очищает корзину — бейдж «Cart, empty» (P2)
- [ ] Logout через меню возвращает на страницу логина (P1)

## 3. Тест-кейсы

### SD-001. Успешный логин открывает каталог — High
**Предусловия:** открыта страница логина, поля пустые.
**Шаги:** 1) ввести standard_user в Username; 2) ввести secret_sauce в Password; 3) клик Login; 4) проверить адрес, заголовок раздела, бейдж.
**Ожидаемый результат:** переход на /inventory.html, раздел «Products», бейдж «Cart, empty», сообщений об ошибке нет.
**Статус:** Passed

### SD-002. Логин с неверным паролем отклоняется — High
**Предусловия:** открыта страница логина, поля пустые.
**Шаги:** 1) ввести standard_user в Username; 2) ввести wrong_password в Password; 3) клик Login; 4) прочитать ошибку, проверить адрес; 5) клик Dismiss error; 6) проверить форму после закрытия.
**Ожидаемый результат:** остаёмся на логине; ошибка ровно «Epic sadface: Username and password do not match any user in this service»; после Dismiss ошибка исчезла, поля редактируемы.
**Статус:** Passed

### SD-003. Add to cart обновляет бейдж и кнопку — High
**Предусловия:** SD-001 выполнен, открыт каталог, корзина пустая.
**Шаги:** 1) найти карточку «Sauce Labs Backpack»; 2) клик её Add to cart; 3) проверить бейдж; 4) проверить кнопку карточки; 5) проверить кнопки остальных карточек.
**Ожидаемый результат:** бейдж «1»; кнопка Backpack стала Remove; у остальных пяти — Add to cart; без ухода со страницы.
**Статус:** Passed

### SD-004. Корзина показывает добавленные товары — High
**Предусловия:** SD-003 выполнен (Backpack в корзине), открыт каталог.
**Шаги:** 1) клик по иконке корзины; 2) проверить заголовок; 3) проверить строку товара; 4) проверить бейдж; 5) проверить кнопки.
**Ожидаемый результат:** «Your Cart»; одна строка: QTY 1, «Sauce Labs Backpack», описание, $29.99; бейдж = числу строк; есть Remove, Continue Shopping, Checkout.
**Статус:** Passed

### SD-005. Checkout ведёт на Overview с итогами — High
**Предусловия:** SD-004 выполнен, открыта корзина.
**Шаги:** 1) клик Checkout; 2) убедиться в форме с полями First Name, Last Name, Zip/Postal Code; 3) First Name = Maria; 4) Last Name = Testova; 5) Zip = 12345; 6) клик Continue; 7) проверить адрес и заголовок; 8) проверить состав заказа; 9) проверить оплату и доставку; 10) проверить итоги.
**Ожидаемый результат:** /checkout-step-two.html, «Checkout: Overview»; Backpack QTY 1 $29.99; SauceCard #31337; Free Pony Express Delivery!; Item total $29.99, Tax $2.40, Total $32.39, Total = Item total + Tax; есть Cancel и Finish.
**Статус:** Passed

### SD-006. Finish завершает заказ и очищает корзину — High
**Предусловия:** SD-005 выполнен, открыт Overview.
**Шаги:** 1) клик Finish; 2) проверить заголовок и текст подтверждения; 3) проверить бейдж; 4) проверить кнопки.
**Ожидаемый результат:** «Checkout: Complete!», заголовок «Thank you for your order!»; бейдж «Cart, empty»; есть Back Home и Generate PDF order; списка товаров нет.
**Статус:** Passed

### SD-007. Logout закрывает сессию — High
**Предусловия:** SD-001 выполнен, открыт каталог.
**Шаги:** 1) клик Open Menu; 2) убедиться, что меню содержит Logout; 3) клик Logout; 4) проверить страницу; 5) открыть /inventory.html напрямую; 6) проверить результат.
**Ожидаемый результат:** возврат на страницу логина с формой; прямой заход на /inventory.html — редирект на логин с ошибкой «Epic sadface: You can only access '/inventory.html' when you are logged in.»
**Статус:** Passed

## 4. Результаты прогона

Прогон: 2026-11-23, вручную, Chrome, порядок SD-001 → SD-002 → повторный логин → SD-003 → SD-004 → SD-005 → SD-006 → SD-007.

| ID | Кейс | Результат | Фактические результаты |
|---|---|---|---|
| SD-001 | Логин | PASS | /inventory.html, «Products», бейдж «Cart, empty» |
| SD-002 | Неверный пароль | PASS | текст ошибки точный, Dismiss error работает, каталог не открылся |
| SD-003 | Add to cart | PASS | бейдж «1», Backpack → Remove, остальные 5 карточек — Add to cart |
| SD-004 | Корзина | PASS | QTY 1, «Sauce Labs Backpack», $29.99, бейдж совпадает |
| SD-005 | Checkout → Overview | PASS | SauceCard #31337, Free Pony Express Delivery!, 29.99 + 2.40 = 32.39 |
| SD-006 | Finish | PASS | «Checkout: Complete!», «Thank you for your order!», корзина очищена |
| SD-007 | Logout | PASS | возврат на логин; прямой URL → редирект с точным текстом ошибки |

**Итог: 7 из 7 PASSED. Дефектов не найдено, баг-репортов нет.**

Примечание к прогону: контроль шага 2 в SD-007 (кнопка Logout в меню) спорил с анимацией выезда меню — клик по кнопке при этом сработал; при ручном прогоне проверять пункт меню после полного раскрытия. Дефектом не подтверждено.

**Вопросы аналитику** (не баги, требуют решения):

- Нужна ли валидация формата Zip/Postal Code? Любая непустая строка проходит: «ABCD» достигает Overview без ошибки (замер 2026-11-23).
