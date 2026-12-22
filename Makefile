.PHONY: test train lint demo
test:
	python -m unittest discover -s tests -v
train:
	python -m training.train
	sed 's/^export //' web/zsdrs.js > web/bundle.js
lint:
	ruff check .
demo:
	python -m zsdrs analyze examples/answers.json
experiment:
	python -m training.experiment
