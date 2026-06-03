.PHONY: install run

PRODUCT_SERVICE_URL  ?= http://localhost:8001
DISCOUNT_SERVICE_URL ?= http://localhost:8003

install:
	poetry install

run:
	PRODUCT_SERVICE_URL=$(PRODUCT_SERVICE_URL) \
	DISCOUNT_SERVICE_URL=$(DISCOUNT_SERVICE_URL) \
	poetry run uvicorn src.app.main:app --host 0.0.0.0 --port 8002
