## Makefile for iot-ids-benchmark-2025

.PHONY: all clean docs tests bench

# Default target: run everything end-to-end.
all: docs tests bench

## Build the MkDocs documentation locally
docs:
ifeq (,$(shell which mkdocs))
	@echo "mkdocs is not installed. Install with 'pip install mkdocs mkdocs-material'"
	@exit 1
else
	mkdocs build --strict --site-dir site
endif

## Run all unit tests
tests:
ifeq (,$(shell which pytest))
	@echo "pytest is not installed. Install with 'pip install pytest'"
	@exit 1
else
	pytest -q
endif

## Run a small smoke benchmark to verify the evaluation harness
bench:
	python scripts/run_benchmarks.py --smoke

## Remove build artefacts
clean:
	rm -rf .pytest_cache
	rm -rf site
	rm -rf results
	rm -rf build dist *.egg-info