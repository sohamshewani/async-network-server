all:
	make test


test:
	python -m pytest tests/


clean:
	rm -rf __pycache__

clean-build:
	rm -rf build/

clean-pyc:
	rm -rf *.pyc

clean-all: clean clean-build clean-pyc
