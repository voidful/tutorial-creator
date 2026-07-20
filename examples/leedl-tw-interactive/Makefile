PYTHON ?= python3
SOURCE ?= content

.PHONY: install audit build serve check browser-smoke clean package

install:
	$(PYTHON) -m pip install -r requirements.txt

audit:
	$(PYTHON) scripts/editorial_audit.py --content $(SOURCE) --reports reports

build: audit
	$(PYTHON) scripts/build.py --source $(SOURCE)

serve: build
	$(PYTHON) -m http.server 8000 --directory site

check: build
	$(PYTHON) tests/check_build.py

browser-smoke: check
	$(PYTHON) tests/browser_smoke.py

clean:
	rm -rf site/read site/data site/index.html site/research.html build-report.json

package: check
	$(PYTHON) scripts/package.py
