#!/usr/bin/env bash
# Build opengrabprofessional_<VERSION>_all.deb from this tree.
# Reproduces the package layout of the original 1.0.0 build:
#   /usr/lib/opengrabprofessional/opengrabprofessional/*.py
#   /usr/bin/opengrab                       (launcher)
#   /usr/share/applications/opengrabprofessional.desktop
set -euo pipefail
cd "$(dirname "$0")/.."

VERSION=$(grep -m1 '^Version:' packaging/DEBIAN/control | awk '{print $2}')
PKG="opengrabprofessional_${VERSION}_all"
STAGE="dist/stage"

rm -rf dist
mkdir -p "$STAGE/usr/lib/opengrabprofessional/opengrabprofessional" \
         "$STAGE/usr/bin" \
         "$STAGE/usr/share/applications" \
         "$STAGE/DEBIAN"

cp src/*.py "$STAGE/usr/lib/opengrabprofessional/opengrabprofessional/"
cp packaging/opengrab "$STAGE/usr/bin/opengrab"
chmod 755 "$STAGE/usr/bin/opengrab"
cp packaging/opengrabprofessional.desktop "$STAGE/usr/share/applications/"
cp packaging/DEBIAN/control "$STAGE/DEBIAN/control"

mkdir -p dist
dpkg-deb --build --root-owner-group "$STAGE" "dist/${PKG}.deb"
echo "Built dist/${PKG}.deb"
