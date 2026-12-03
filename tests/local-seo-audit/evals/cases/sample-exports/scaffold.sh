#!/usr/bin/env bash
# Scaffold for `claude plugin eval --scaffold`. Copies only the inputs into the temporary workspace, so the agent never
# gets a path into this repository, where expected.md sits next to the inputs.
# Not verified: that the harness runs this script with its own location reachable via $0.
set -euo pipefail
src="$(cd "$(dirname "$0")/../../../input" && pwd)"
mkdir -p input
cp "$src/home.html" input/
cp "$src/oak-street.html" input/
cp "$src/river-road.html" input/
cp "$src/pages.txt" input/
cp "$src/sample-listing.csv" input/
