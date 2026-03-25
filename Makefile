PYTHON ?= python
PIP ?= $(PYTHON) -m pip

.PHONY: help install dev-install compile smoke-test generate-test-key

help:
	@echo "Targets:"
	@echo "  install            Install runtime dependencies and the package"
	@echo "  dev-install        Install test tooling as well"
	@echo "  compile            Byte-compile Python sources"
	@echo "  smoke-test         Run a local no-cloud CLI smoke test"
	@echo "  generate-test-key  Create an ephemeral SSH key for functional tests"

install:
	$(PIP) install -r requirements.txt
	$(PIP) install -e .

dev-install:
	$(PIP) install -r requirements-dev.txt
	$(PIP) install -e .

compile:
	$(PYTHON) -m compileall edbdeploy scripts

smoke-test:
	$(PYTHON) scripts/smoke_test.py

generate-test-key:
	$(PYTHON) scripts/generate_test_ssh_key.py --force
