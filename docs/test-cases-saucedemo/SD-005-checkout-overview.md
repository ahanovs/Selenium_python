---
**ID:** SD-005
**Название тест-кейса:** Заполненная форма checkout ведёт на Overview с составом и итогами
**Связанные требования:** чеклист saucedemo (docs/checklist-saucedemo.md), блок SD-D, пункт дословно: «Заполненная форма ведёт на Checkout: Overview (/checkout-step-two.html): товар с количеством и ценой, оплата SauceCard #31337, доставка Free Pony Express Delivery! (P1)»
**Предусловия:** Выполнены SD-001–SD-004 (standard_user залогинен, в корзине «Sauce Labs Backpack», открыта страница корзины)
**Шаги:**
1. Кликнуть кнопку Checkout
2. Убедиться, что открылась форма «Checkout: Your Information» с полями First Name, Last Name, Zip/Postal Code
3. Заполнить First Name значением Maria
4. Заполнить Last Name значением Testova
5. Заполнить Zip/Postal Code значением 12345
6. Кликнуть кнопку Continue
7. Проверить адрес и заголовок страницы
8. Проверить состав заказа: товар, количество, цену
9. Проверить блоки Payment Information и Shipping Information
10. Проверить итоги: Item total, Tax, Total
**Ожидаемый результат:**
Открыта страница «Checkout: Overview» по адресу /checkout-step-two.html. В составе заказа «Sauce Labs Backpack», QTY 1, цена $29.99. Payment Information: «SauceCard #31337». Shipping Information: «Free Pony Express Delivery!». Итоги: Item total: $29.99, Tax: $2.40, Total: $32.39 — Total равен сумме Item total и Tax. Доступны кнопки Cancel и Finish.
**Приоритет:** High
**Статус:** Passed (2026-11-23, прогон и результаты — saucedemo-qa.md)
**Примечания:** Ручной кейс — автоматизация не планируется (saucedemo — отдельная задача). Суммы — замер 2026-11-23 при корзине из одного Backpack; налог на замере составил 8% от Item total. Проверка «Total = Item total + Tax» не привязана к конкретным ценам: при другом составе корзины ожидаемые суммы пересчитать, равенство должно сохраняться. Шаг 2 — контроль перехода на нужную форму, самозамена шага при другом содержимом — стоп и фиксация дефекта.
---
