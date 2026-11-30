all: valid.txt

# Always refetch: Shiller updates the workbook in place.
archive/shiller.xls: FORCE
	python scripts/fetch_shiller.py

data/data.csv: archive/shiller.xls scripts/process.py
	python scripts/process.py

valid.txt: data/data.csv datapackage.json scripts/test_data.py
	python -m unittest discover -s scripts -p "test_process.py"
	python scripts/test_data.py
	echo "Datapackage is valid" > valid.txt

FORCE:

.PHONY: all FORCE
