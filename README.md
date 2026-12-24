# Raye desktop

Raye's own builds of the desktop packages: Ubuntu's sources with a short
Raye patch series on top. What Raye changes in how the desktop behaves
lives in the desktop's code here, not in scripts layered over it. How it
looks lives in the theme repository.

- `components` the packages this repo rebuilds, and their versions
- `patches/<package>/` the patch series of each one
- `revisions` the Raye revision of each package
- `separate/` KDE Connect, the on-screen keyboard, Spectacle, KPipeWire and KIconThemes, each with its own version
- `tests/` checks that run without building anything

## Build

    ./fetch-sources.sh            # downloads the sources (needs deb-src)
    ./build.sh                    # every component
    ./build.sh plasma-desktop     # one of them

The build runs in an Ubuntu resolute system and takes a while: only
rebuild what a patch touches.

## Test

    pytest tests/

## Packages and help

Packages: Raye's versions of `plasma-workspace`, `plasma-desktop`, `konsole` and `dolphin`.
Every published file is also in [package-files](https://github.com/Raye-Linux/package-files/releases).

- Where everything is: [the map of Raye's repositories](https://github.com/Raye-Linux)
- Send a change: [CONTRIBUTING.md](CONTRIBUTING.md)
- Ask a question: `#development` on [Discord](https://discord.gg/rayelinux)
- Report a bug: [an issue here](https://github.com/Raye-Linux/desktop/issues)

## License

GPL-2.0, like the desktop it patches (`LICENSE`).

## Links

- Website: https://rayelinux.com
- Discord: https://discord.gg/rayelinux (questions, bug reports, news)
