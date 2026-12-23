# Plasma's on-screen keyboard

Raye's `plasma-keyboard 6.6.6-0ubuntu0.1+raye2`: Ubuntu's source of
`6.6.6-0ubuntu0.1` with the patch of `patches/`. `build.sh` does not build
it: it has its own version number. KDE has the change from 6.7 on, then
this package is not needed any more.

It is built like [KDE Connect](../kdeconnect/README.md), with
`apt-get source plasma-keyboard=6.6.6-0ubuntu0.1`. The full source package
is also in Raye's package archive (`apt source plasma-keyboard`).
