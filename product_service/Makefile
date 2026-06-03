.PHONY: install run

PRODUCT_SERVICE_PORT ?= 8001

install:
	poetry install

run:
	poetry run uvicorn src.main:app --host 0.0.0.0 --port $(PRODUCT_SERVICE_PORT)
