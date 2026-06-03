# order-service

Принимает заказ, запрашивает цену у `product-service` и скидку у `discount-service`, возвращает итоговую стоимость.

## Запуск локально

```bash
make install
make run
```

## Переменные окружения

| Переменная | По умолчанию | Описание |
|---|---|---|
| `PRODUCT_SERVICE_URL` | `http://localhost:8001` | Адрес product-service |
| `DISCOUNT_SERVICE_URL` | `http://localhost:8003` | Адрес discount-service |

## Пример запроса

```bash
curl -X POST http://localhost:8002/orders \
  -H "Content-Type: application/json" \
  -d '{"product_id": "notebook", "quantity": 2, "promo_code": "STUDENT10"}'
```
