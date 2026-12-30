PYTHON ?= python3
NODE ?= node
.PHONY: verify
verify:
	$(PYTHON) -B -m unittest discover -s lab -p 'test_*.py'
	$(PYTHON) -B -m unittest discover -s tools/map_inventory -p 'test_*.py'
	$(PYTHON) -B -m unittest discover -s tools/lua_structure -p 'test_*.py'
	$(NODE) lab/verify_probe.js
	$(NODE) lab/probe/verify_probe.js
