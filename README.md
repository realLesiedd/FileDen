<div align="center">

<img src="assets/icon0.png" width="112" alt="FileDen icon">

# FileDen

**A file manager for jailbroken PS5 consoles, with a web UI for your phone.**

![Version](https://img.shields.io/badge/version-0.0.2-b4f0cc?style=flat-square&labelColor=2b2f33)
![Platform](https://img.shields.io/badge/platform-PS5-b4f0cc?style=flat-square&labelColor=2b2f33)
![License](https://img.shields.io/badge/license-GPL--3.0-b4f0cc?style=flat-square&labelColor=2b2f33)

[Download](https://github.com/realLesiedd/FileDen/releases/latest) · [Install](#install) · [Controls](#controls) · [Changelog](CHANGELOG.md)

<img src="docs/screenshots/tv-browse.png" width="820" alt="FileDen">

</div>

## Features

- **Files**: copy, move, rename, delete, create, multi-select, and undo the last rename or move
- **Background jobs**: progress, write speed and time left; minimise and keep browsing, or queue more
- **Archives**: extract ZIP, 7z, RAR, TAR (gz, xz, bz2, zst), ISO and more; compress to ZIP, 7z or TAR; passwords supported
- **Favourites**: your own, plus shortcuts to the game, homebrew and save folders
- **Games and apps**: icons and names for title folders and `.pkg` files
- **Viewers**: images (including PS5 HDR `.jxr` screenshots), text editor, grid view
- **Details**: size, SHA-256, dates, and permissions from `0000` to `7777`
- **Web UI**: `http://<PS5-IP>:9923/` on a phone or PC; drag in files or whole folders, and download
- **Themes**: five, and FileDen's home-screen icon matches the one you pick
- **Safety**: PS5 system files are locked unless you unlock them in Settings

## Screenshots

<img src="docs/screenshots/screens.png" alt="Shortcuts, progress, themes and the web UI">

## Install

Needs a jailbroken PS5 running **kstuff** and **ShadowMountPlus**.
Supports firmware 2.00 to 14.42. Tested on 14.40.

1. Copy the `PPSA99923` folder from [`FileDen-PPSA99923.zip`](https://github.com/realLesiedd/FileDen/releases/latest) to `/data/homebrew/` and add it with ShadowMountPlus.
2. Open **FileDen**.
3. Optional: open `http://<PS5-IP>:9923/` on a phone or PC.

## Controls

- **Move around**: left stick or d-pad, ✕ open, ◯ back (hold to close), L1 / R1 tabs, L2 / R2 jump by letter (hold for first / last)
- **Pick and act**: △ select (hold to select all), □ menu
- **View**: L3 grid or list, R3 sort, Touchpad job progress, Options settings

Settings › About and controls has the full list in the app.

## Build

Needs the [ps5-payload-sdk](https://github.com/ps5-payload-dev/sdk) (December 2026 or newer, for 14.40), `cmake`, `make`, `clang`, `curl` and Python 3.

```sh
export PS5_PAYLOAD_SDK=/opt/ps5-payload-sdk
tools/fetch-deps.sh
${PS5_PAYLOAD_SDK}/bin/prospero-cmake -B build . && make -C build
app/fself/build.sh build/fileden.elf
```

Protected paths, the API and PC testing are in [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md).

## Credits

Built with the [PS5 Payload SDK](https://github.com/ps5-payload-dev/sdk) by John Törnblom. Full list of
third-party code in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md), which also credits the homebrew apps in the
screenshots.

Parts of FileDen were written with the help of AI (Claude).

## Support

FileDen is free. If you'd like to say thanks:

[![Buy me a coffee](https://img.shields.io/badge/buy%20me%20a%20coffee-realleseid-b4f0cc?style=flat-square&logo=buymeacoffee&logoColor=b4f0cc&labelColor=2b2f33)](https://buymeacoffee.com/realleseid)

## License

GPL-3.0, see [LICENSE](LICENSE).

<sub>FileDen is not affiliated with or endorsed by Sony Interactive Entertainment. PlayStation and PS5 are trademarks of Sony Interactive Entertainment Inc.</sub>

---

Copyright © 2026 [realLesiedd](https://github.com/realLesiedd)
