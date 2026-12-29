#!/bin/sh
set -eu
cd "$(dirname "$0")"
chmod 755 pkg/DEBIAN pkg/usr/bin/power-timer
deb=power-timer-gnome_1.0.0_all.deb
dpkg-deb --root-owner-group --build pkg "$deb"
