# KIconThemes, the icon library

Raye's `kf6-kiconthemes 6.24.0-0ubuntu2+raye1`: Ubuntu's source of
`6.24.0-0ubuntu2` with the patch of `patches/`. `build.sh` does not build
it: it has its own version number.

It is built like [KDE Connect](../kdeconnect/README.md), with
`apt-get source kf6-kiconthemes=6.24.0-0ubuntu2`. Raye's patch goes after
Ubuntu's own: add its name to the end of `debian/patches/series` instead of
copying `series` over it.

When Ubuntu brings a newer version, computers take that one and programs
start as before; nothing breaks. Whoever builds the packages of this
repository then builds the patch on the new version again.
