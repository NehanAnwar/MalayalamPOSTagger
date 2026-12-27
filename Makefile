SHELL:=/bin/bash
README = readme.txt
VENV := .venv
PYTHON := python
PIP := $(VENV)/bin/pip
PY := $(VENV)/bin/python

.PHONY: readme download train show eval venv


readme:
	cat $(README)

venv:
	$(PYTHON) -m venv $(VENV)
	$(PIP) install --upgrade pip

	@$(PIP) install -r requirements.txt

download: venv
	@curl -o allzip.zip https://lindat.mff.cuni.cz/repository/server/api/core/items/fa8fa382-9feb-4749-894f-8a38042014a9/allzip?handleId=11234/1-1662
	@mkdir -p temp
	@unzip allzip.zip -d temp
	@tar -xf temp/Deltacorpus.tar -C temp
	@cp temp/data/mal.txt.gz mal.txt.gz
	@gunzip -c mal.txt.gz > mal.txt
	@rm -rf allzip.zip temp mal.txt.gz
	@echo 'mal.txt extracted'

	@$(PY) preprocessing.py

train:
	@mkdir output
	@$(PY) -m spacy train config.cfg --output=output

eval:
	@$(PY) -m spacy evaluate ./output/model-best ./test.spacy
show:
	@$(PY) show.py
