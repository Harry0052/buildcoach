.PHONY: demo demo-base verify
demo:
	python scripts/build_gallery.py
	python -m http.server --bind 127.0.0.1 --directory out/site 8000

demo-base:
	python scripts/build_gallery.py
	rm -rf out/pages
	mkdir -p out/pages/buildcoach
	cp -a out/site/. out/pages/buildcoach/
	python -m http.server --bind 127.0.0.1 --directory out/pages 8000

verify:
	python -m ruff check src tests scripts
	python -m ruff format --check src tests scripts
	python -m coverage run --source=buildcoach -m pytest -q
	python -m coverage report
	python scripts/build_gallery.py
