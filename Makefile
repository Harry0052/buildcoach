.PHONY: demo verify
demo:
	python scripts/build_gallery.py
	python -m http.server --bind 127.0.0.1 --directory out/site 8000

verify:
	python -m ruff check src tests scripts
	python -m ruff format --check src tests scripts
	python -m coverage run --source=buildcoach -m pytest -q
	python -m coverage report
	python scripts/build_gallery.py
