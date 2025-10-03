# Project variables
PYTHON ?= python3
VENV_DIR ?= .venv
PY := $(VENV_DIR)/bin/python
PIP := $(VENV_DIR)/bin/pip
UVICORN := $(VENV_DIR)/bin/uvicorn

.PHONY: help init install test run clean upgrade freeze

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-12s %s\n", $$1, $$2}'

$(VENV_DIR): ## Create a local virtual environment
	$(PYTHON) -m venv $(VENV_DIR)

init: $(VENV_DIR) install ## Create venv and install dependencies

install: $(VENV_DIR) ## Install Python dependencies into the venv
	$(PIP) install -r requirements.txt

upgrade: $(VENV_DIR) ## Upgrade all dependencies from requirements.txt
	$(PIP) install --upgrade -r requirements.txt

freeze: $(VENV_DIR) ## Output a lock file of installed packages
	$(PIP) freeze > requirements.lock

test: $(VENV_DIR) ## Run the test suite
	$(PY) -m pytest -q

run: $(VENV_DIR) ## Start the API locally with reload
	$(UVICORN) backend.app.main:app --reload

clean: ## Remove caches and temporary files
	find . -name "__pycache__" -type d -prune -exec rm -rf {} + || true
	rm -rf .pytest_cache
