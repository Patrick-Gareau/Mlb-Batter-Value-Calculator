PYTHON = venv/bin/python

run:
	$(PYTHON) src/demo.py

test:
	$(PYTHON) -m unittest discover -s tests -v

charts:
	$(PYTHON) src/visualize.py

clean:
	find . -type d -name "__pycache__" -exec rm -r {} +
	rm -f output/*.png
