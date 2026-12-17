.PHONY: build test demo grafico serve assets check clean

build:
	python3 -m compileall -q src

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara1026 demo

grafico:
	./bin/ara1026 grafico assets/grafico.svg

serve:
	./bin/ara1026 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara1026 demo > /dev/null
	./bin/ara1026 guide exemplo/campo.json > /dev/null
	./bin/ara1026 grafico /tmp/grafico-1026.svg
	diff assets/grafico.svg /tmp/grafico-1026.svg

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
