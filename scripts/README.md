These scripts run with [github-actions](https://github.com/features/actions)

# Run the scripts yourself

## Install the dependencies
The scripts work with some python and shell scripts glued together with a Makefile.

Install the required python libraries :

    cd scripts
    pip install -r requirements.txt

You can also work on a [virtualenv](http://docs.python-guide.org/en/latest/dev/virtualenvs/) .

## Build the package
The purpose of the project is to compute the datapackage and to test it:

	make

## Run only the checks
The unit tests for the parser, without fetching the workbook:

	cd scripts && python -m unittest test_process
