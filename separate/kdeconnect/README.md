# KDE Connect

Raye's `kdeconnect 25.12.3-0ubuntu1+raye1`: Ubuntu's source of
`25.12.3-0ubuntu1` with the two patches of `patches/`. `build.sh` does not
build it: it has its own version number. KDE has both changes from 26.12.0
on, then this package is not needed any more.

In an Ubuntu resolute system with deb-src, from this folder:

    apt-get source kdeconnect=25.12.3-0ubuntu1
    mkdir -p kdeconnect-25.12.3/debian/patches
    cp patches/* kdeconnect-25.12.3/debian/patches/
    cat changelog kdeconnect-25.12.3/debian/changelog > new && mv new kdeconnect-25.12.3/debian/changelog
    cd kdeconnect-25.12.3 && apt-get build-dep . && dpkg-buildpackage -b -us -uc

The full source package is also in Raye's package archive (`apt source kdeconnect`).
