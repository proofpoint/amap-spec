# draft/Makefile: build and check the two Internet-Drafts.
#
# Two drafts, each a CANONICAL source: xml2rfc v3 XML, hand-edited by the
# standards editor and generated from nothing. draft/draft-amap.xml is the core;
# draft/peer/draft-ammp-peer.xml is the companion (the peer-origin profile, the
# Peer Directory and the Fleet Roster).
# The only part of either a tool writes is the body of each JSON <sourcecode>
# block, which draft/tools/sync_sources.py keeps byte-identical to schemas/,
# fixtures/ and the draft's own examples/ (`make sync`). Every other byte is
# the editor's. Each draft's coverage.toml, fixtures.toml and examples/ sit
# beside its XML (draft/tools/drafts.py).
#
# dist/ holds the committed renderings: for each draft, a copy of the canonical
# XML and its plain-text rendering. `all` builds exactly those four files, then
# runs every gate on both drafts.
#
# Plain `xml2rfc` from PATH, and nothing else. kramdown-rfc and Ruby left the
# toolchain when the XML became canonical. draft/tools/preflight.sh checks the
# artifact, never the mechanism.
REPO := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/..)

CORE_NAME := draft-rapp-ammp-01
CORE_SRC  := $(REPO)/draft/draft-amap.xml
CORE_OUT  := $(REPO)/dist/$(CORE_NAME)

PEER_NAME := draft-rapp-ammp-peer-00
PEER_SRC  := $(REPO)/draft/peer/draft-ammp-peer.xml
PEER_OUT  := $(REPO)/dist/$(PEER_NAME)

# The only renderings dist/ may hold. `check` fails on any other .xml or .txt.
DIST_EXPECTED := $(CORE_NAME).txt $(CORE_NAME).xml $(PEER_NAME).txt $(PEER_NAME).xml

X2R := xml2rfc --v3 --no-network

.PHONY: all preflight sync check normdiff reproducible diff clean html pdf formats

all: preflight $(CORE_OUT).xml $(CORE_OUT).txt $(PEER_OUT).xml $(PEER_OUT).txt check

preflight:
	bash $(REPO)/draft/tools/preflight.sh

# Rewrite the JSON blocks in both canonical sources from the files on disk. Run
# it after changing a schema, a fixture listed in a fixtures.toml, or an
# example, and commit the source change and the rewritten XML together.
sync:
	cd $(REPO) && python3 draft/tools/sync_sources.py --write

$(REPO)/dist/:
	mkdir -p $@

# Each committed .xml in dist/ is its draft's canonical source, byte for byte. It is kept
# there so dist/ stays the one place a reader finds the submission artifacts.
#
# It is also the easiest file in the repository to edit by mistake: it looks
# exactly like the source. A direct edit there makes the copy newer than the
# source, so make treats it as up to date and leaves it alone; `check` then
# fails on the mismatch and says where the edit belongs. (A guard inside this
# recipe could never fire for that case: the recipe only runs when the source
# is the newer file.)
$(CORE_OUT).xml: $(CORE_SRC) | $(REPO)/dist/
	cp $(CORE_SRC) $(CORE_OUT).xml

$(PEER_OUT).xml: $(PEER_SRC) | $(REPO)/dist/
	cp $(PEER_SRC) $(PEER_OUT).xml

$(REPO)/dist/%.txt: $(REPO)/dist/%.xml
	cd $(REPO) && $(X2R) --text $< -o $@

# Neither .html nor .pdf is part of `all`: `all` builds exactly the committed
# artifacts. PDF needs weasyprint and its fonts, which a verification run has
# no business requiring. IETF takes XML and renders the rest itself.
formats: $(CORE_OUT).txt $(PEER_OUT).txt html pdf

pdf: $(CORE_OUT).pdf $(PEER_OUT).pdf

$(REPO)/dist/%.pdf: $(REPO)/dist/%.xml
	cd $(REPO) && $(X2R) --pdf $< -o $@

html: $(CORE_OUT).html $(PEER_OUT).html

$(REPO)/dist/%.html: $(REPO)/dist/%.xml
	cd $(REPO) && $(X2R) --html $< -o $@

# The gates, run on both drafts. Each one guards a different way a draft can
# drift:
#   sync_sources.py  a JSON block differs from its file, a block has no file, or
#                    a listed fixture has no block in its draft, or a schema
#                    has no block in either draft (a missing block is the
#                    omission a comparison can't see)
#   check_render.py  the same equality re-derived from the XML, plus roster
#                    counts (each draft, by prefix), the companion's section
#                    numbers for the core, the section names the schema
#                    descriptions cite, the docName, and no host paths or
#                    personal identifiers
#   check_coverage.py every normative sentence is classified in the draft's
#                    own coverage.toml: covered by a fixture,
#                    operational-only, or unclassified (core baseline)
#   validate.py      the conformance suite itself
# Before them, each dist/ copy must equal its source, and dist/ must hold no
# rendering the build does not produce: implementations read dist/ as the
# current text, so a stale rendering left there would be read as current.
check: $(CORE_OUT).xml $(PEER_OUT).xml
	@cmp -s $(CORE_SRC) $(CORE_OUT).xml || { echo "check: dist/$(CORE_NAME).xml differs from draft/draft-amap.xml. dist/ is generated: edit draft/draft-amap.xml and run make." >&2; exit 1; }
	@cmp -s $(PEER_SRC) $(PEER_OUT).xml || { echo "check: dist/$(PEER_NAME).xml differs from draft/peer/draft-ammp-peer.xml. dist/ is generated: edit draft/peer/draft-ammp-peer.xml and run make." >&2; exit 1; }
	@cd $(REPO)/dist && for f in *.xml *.txt; do \
	  [ -e "$$f" ] || continue; \
	  case " $(DIST_EXPECTED) " in *" $$f "*) ;; *) \
	    echo "check: dist/$$f is a rendering the build does not produce. Remove it with git rm." >&2; exit 1;; \
	  esac; \
	done
	cd $(REPO) && python3 draft/tools/sync_sources.py $(CORE_SRC) $(PEER_SRC)
	cd $(REPO) && python3 draft/tools/check_render.py $(CORE_SRC) --docname $(CORE_NAME) --roster
	cd $(REPO) && python3 draft/tools/check_render.py $(PEER_SRC) --docname $(PEER_NAME) --roster --core $(CORE_SRC)
	cd $(REPO) && python3 draft/tools/check_coverage.py $(CORE_SRC)
	cd $(REPO) && python3 draft/tools/check_coverage.py $(PEER_SRC)
	cd $(REPO) && out=$$(python3 fixtures/validate.py) || { echo "$$out"; exit 1; }; echo "$$out" | grep ' checked'

# The normative diff: every RFC 2119 sentence added, removed or changed in
# each draft between BASE (a git ref, default origin/main) and the working
# tree. CI posts it on every pull request. A reviewer reads this rather than
# the XML diff.
normdiff:
	cd $(REPO) && python3 draft/tools/normdiff.py $(or $(BASE),origin/main)

# Render each source twice and compare the two renderings.
reproducible: preflight
	@set -e; cd $(REPO); \
	for pair in "$(CORE_NAME):$(CORE_SRC)" "$(PEER_NAME):$(PEER_SRC)"; do \
	  name=$${pair%%:*}; src=$${pair#*:}; \
	  d1=$$(mktemp -d); d2=$$(mktemp -d); \
	  $(X2R) --text $$src -o $$d1/out.txt; \
	  $(X2R) --text $$src -o $$d2/out.txt; \
	  cmp $$d1/out.txt $$d2/out.txt; \
	  echo "reproducible: identical ($$name)"; rm -rf $$d1 $$d2; \
	done

# Local diff of the core draft against another xml2rfc v3 XML (for example a
# reviewer's copy): normalise both with --prep, strip prepTime and <?line?>,
# diff -u; also render both to text and diff those. It covers the core only.
# Nothing is uploaded: never kdrfc, and never Author Tools from here.
diff: preflight
	@test -n "$(OTHER)" || { echo "usage: make -C draft diff OTHER=/path/to/theirs.xml" >&2; exit 2; }
	@set -e; \
	a=$$(mktemp); b=$$(mktemp); \
	$(X2R) --prep $(CORE_SRC) -o $$a.prepped.xml >/dev/null 2>&1 || cp $(CORE_SRC) $$a.prepped.xml; \
	$(X2R) --prep $(OTHER) -o $$b.prepped.xml >/dev/null 2>&1 || cp $(OTHER) $$b.prepped.xml; \
	sed -E 's/ prepTime="[^"]*"//; /<\?line [0-9]+\?>/d' $$a.prepped.xml > $$a.norm.xml; \
	sed -E 's/ prepTime="[^"]*"//; /<\?line [0-9]+\?>/d' $$b.prepped.xml > $$b.norm.xml; \
	diff -u $$a.norm.xml $$b.norm.xml || true; \
	$(X2R) --text $$a.prepped.xml -o $$a.txt >/dev/null 2>&1; \
	$(X2R) --text $$b.prepped.xml -o $$b.txt >/dev/null 2>&1; \
	diff -u $$a.txt $$b.txt || true; \
	rm -f $$a $$b $$a.prepped.xml $$b.prepped.xml $$a.norm.xml $$b.norm.xml $$a.txt $$b.txt

clean:
	rm -f $(CORE_OUT).html $(CORE_OUT).pdf $(PEER_OUT).html $(PEER_OUT).pdf
