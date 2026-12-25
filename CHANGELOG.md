# Changelog

## 0.0.2

**New**
- Settings › Unlock system files (off by default): change, move and delete PS5 system files and game saves,
  for example moving a save between two versions of a game. `/dev` and the console's own top folders stay
  locked, and a "System files unlocked" badge shows at the top while it's on
- Web UI: upload whole folders, by dragging them in or with Upload folder. If the folder is already there,
  choose to replace its files or keep both
- L2 / R2 jump to the previous / next letter; hold them for the first / last item (idea from
  [hsniq007](https://github.com/darkxex/ps5-homebrew-catalog/discussions/1127))
- Settings in sections (General, Browsing, Display, Storage, About; L1 / R1 move between them), with new ones:
  Open in (the last folder, Internal or Favourites), Hide IP address, and Storage to see and clear the picture
  previews and the remembered game icons and names
- Shortcuts under the favourites to the folders games, homebrew and saves are in, with each user's saves by
  name; only folders that exist are listed (Settings > Browsing > Show shortcuts turns them off)
- The left stick works everywhere the d-pad does
- Pick a theme from a list that shows each one on the whole screen as you move through it
- The theme now colours FileDen's icon too: in the app, in the web UI and on the home screen (there after the
  PS5 restarts), and the start-up screen has a new background in the theme's colours

**Better**
- The on-screen keyboard is laid out like a real one: punctuation has its own row at the bottom, with a Space key,
  so `-` and `_` aren't next to the letters any more
- Shorter menu: Select, Select all, view and sort are left to their own buttons, and the menu always fits on
  screen (idea from hsniq007)
- One favourites entry in the menu instead of two (the folder itself is offered when it's empty)
- Minimising a job says the touchpad brings it back, with a touchpad icon under the small progress card
  (idea from hsniq007)

**Fixed**
- Back returns to Favourites from a folder you opened there, and Settings closes to the screen it was opened from;
  both used to land in the file list
- After an update the old background service could keep running, so new features did nothing until the PS5 was
  restarted. The app now replaces it when it opens
- Works on firmware 14.40 and 14.42: built with the payload SDK that knows them (the background service
  stopped straight away, "The background service didn't start")
- Dropping a folder into the web UI failed with "Connection lost"
  ([#1](https://github.com/realLesiedd/FileDen/issues/1), reported by CorpseSlayer), and an upload that misses anything now says what and how many
- The menu ran off the bottom of the screen when it had a lot in it

## 0.0.1

First release.

**Files**
- Browse every drive with a controller, or from a phone or PC at `http://<PS5-IP>:9923/`
- Favourites tab and Favourites row, shared by the app and the web UI
- Copy, cut, paste, Copy to / Move to, rename, delete, new folder, new text file, multi-select (hold △ to select everything in a folder)
- Tabs only for the drives that are plugged in
- Open any file as text from the menu; files over 4 MB (8 MB in the browser) get a clear message instead
- Big jobs run in the background service with progress, speed, time left and Cancel; Minimise keeps them going
  while you browse, rename, view and edit, with a small progress card beside the status
- A job queue: start more while one runs; the progress card shows a write-speed graph, time left and run time;
  the Touchpad brings a minimised job back
- Undo for the last rename or move (TV menu, web UI button or Ctrl+Z)
- PS5 system files and folders locked against changes, with an error naming the item

**Details and permissions**
- Info: size, SHA-256, created / modified / last opened, owner, link target
- Permissions: read / write / run for owner, group and everyone, set user ID / set group ID / sticky,
  or any mode typed as a number from 0000 to 7777; folders can apply it to everything inside

**Archives**
- Extract ZIP, ZIPX, 7z, RAR and RAR5 (multi-part sets too), TAR and its gz / bz2 / xz / zst / lzma / Z forms,
  CAB, LHA, CPIO, ISO, AR / DEB, split `.001` sets and single compressed files
- Compress to ZIP, 7z, TAR, TAR.GZ, TAR.XZ, TAR.BZ2 or TAR.ZST
- Passwords: ZIP and 7z with AES-256 (7z hides the names too); extract ZIP, 7z, RAR5 and RAR 3.x / 4.x
  archives with a password, with a prompt that says when it's wrong

**View and edit**
- Image viewer with full screen and details: JPEG, PNG, GIF, BMP, TGA, PSD, HDR, WebP
  and PS5 HDR `.jxr` screenshots
- Grid view with picture previews (L3), sort by name, size, date or type (R3), Refresh in the menu
- Game, app and package icons and names in lists and grids (sce_sys/icon0.png, param.json / param.sfo, .pkg),
  installed apps too (/user/app and /user/appmeta); icons are kept, so a folder opened again shows them at once
- Text editor in the app and in the browser

**App and settings**
- The app never freezes waiting for the background service: requests and picture previews run on their own
  threads, with a small "Working" sign when one takes a moment
- A controls card on first start (gone once you press X, back any time from Settings › About and controls)
- Web server switch, menu sounds (on / off), show hidden files, ask before deleting
- Five themes (Montane Mint, Classic, Slate, Ember, Ocean), shared by the app and the web UI
- Everything FileDen writes, and every file in the release zip, is 0777

**Safety**
- Archives can't write outside their folder ("../" and absolute names stay inside, links are never made)
- The web server answers only to the console's IP address or a local name (no DNS rebinding), keeps the
  app's own connection open when many others connect, and drops clients that stall
- The web UI can't be put inside another site's frame, and files opened in the browser can't run scripts
- An archive password goes with its own job and is cleared when the job ends
