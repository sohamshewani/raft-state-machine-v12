all:
	make build

build:
	python3 -m venv venv
	. venv/bin/activate
	pip install -r requirements.txt
	make test

clean:
	rm -rf venv

unit_tests:
	python3 -m unittest discover -s tests -p '*_test.py'

integration_tests:
	python3 -m unittest discover -s tests -p '*_test.py'