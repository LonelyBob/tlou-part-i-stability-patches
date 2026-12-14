# The Last of Us Part I — Community Stability Patcher

Version 0.1.0 beta · LonelyBob

Supports only the clean `tlou-i-l.exe` v1.1.5.0, build 4169145, 60,494,464 bytes. The standard `tlou-i.exe` is not supported. Storefront is not relevant Steam and Epic Games distribute the same exe but with different library files for their store features. Original SHA-256: `3c9284ff5beddebbdec2d127ffb42ad3c488c8eea38c9a29718c32a09cdfbea3`.

## Web / Android / Windows / Linux / macOS

Open `tlou-patcher.html` in a modern browser (Tested in Firefox and Chrome), choose the original executable, select Recommended or Custom and optionally Developer Mode, then download the patched copy. No network requests are made by the patcher. The single HTML file contains all code and definitions. SHA-256 uses Web Crypto; if unavailable when opening a local file, try another browser or host the HTML on HTTPS (e.g. GitHub Pages). Android file picker access depends on storage permissions; copy your executable to accessible storage (such as your Downloads folder) if necessary. Browser download naming/duplicate handling is browser-controlled.

## Python (3.8+)

Keep `tlou_patcher.py` and `patches.json` together. No packages needed.

```sh
python3 tlou_patcher.py /path/to/tlou-i-l.exe
python3 tlou_patcher.py /path/to/tlou-i-l.exe --devmode
python3 tlou_patcher.py /path/to/tlou-i-l.exe --custom --pcf --lut8
python3 tlou_patcher.py /path/to/tlou-i-l.exe --custom --devmode
python3 tlou_patcher.py /path/to/tlou-i-l.exe --verify
```

Default output: `tlou-i-l-patched.exe`; with DevMode: `tlou-i-l-patched-DevMode.exe`. Custom outputs list selected identifiers in fixed order. Python saves beside the source and refuses to overwrite existing files. Both tools require a clean original and verify the input hash, each original patch range and the output hash. Close the game, back up the original outside the game directory, then install the copy under the original executable name as required by your launcher. Restore the original to undo. Storefront file verification may replace patched files.

## Included patches

These workarounds were developed through crash dump analysis, executable analysis and gameplay testing. All three stability fixes are enabled by default; Developer Mode is optional.

### Package Context Fix (PCF)

Addresses a startup crash or freeze that can prevent the game from reaching the main menu, particularly in ARM-based Windows compatibility environments. The observed failure is a null pointer dereference (`0xC0000005`) in the package manager when accessing a missing package processing context.

PCF recovers and validates the existing package's processing context before resuming engine processing. It does not increase the package limit or create a duplicate package. Previously known as the experimental 84B fix (113 changed bytes).

### Static PSARC Memory Expansion (PSARC24)

Addresses internal archive memory allocation failures when starting gameplay or returning to the main menu, and aims to improve stability during save loading and level transitions. The original dedicated Static PSARC pool can run out of space even when system RAM remains available.

The patch expands Static PSARC from 9.25 to 24 MiB, reduces CPU Unaccounted from approximately 8.207 to 1.457 MiB, and increases the parent CPU allocation from 1,092 to 1,100 MiB. The aggregate configured memory budget increases by only 8 MiB (5 changed bytes).

### LUT Memory Expansion (LUT8)

Addresses a graphics-related Look-Up Table (LUT) allocation failure observed at the end of Chapter 4, Bill's Town, after pushing the vehicle. The original 4 MiB pool becomes exhausted and the engine fails to allocate another 256 KiB.

The patch doubles the LUT pool from 4 to 8 MiB and reduces the Render Buffer budget from 1,216 to 1,212 MiB, preserving the overall configured GPU memory budget (3 changed bytes). The same allocator failure has been independently documented on Armada OS.

### Developer Mode (optional)

Enables built-in developer menus for additional engine settings, rendering controls and diagnostics. Intended for advanced users, troubleshooting and performance tuning. Disabled by default; this is an optional feature, not a stability fix (2 changed bytes).

## Related crash reports

- [Armada OS — Issue #1025](https://github.com/armada-os/armada/issues/1025): independently reported Bill's Town crash on ARM Linux/Proton with the same LUT allocation failure targeted by LUT8.
- [Reddit — TLOU Part 1 PC crashing](https://www.reddit.com/r/thelastofus/comments/16onymn): repeated PC crashes during Bill's Town, including pushing the vehicle down the hill.
- [Steam Community — Please fix this crashing issue in your next update](https://steamcommunity.com/app/1888930/discussions/0/6045572169619965492/): recurring gameplay crashes, including in Bill's Town.


These reports illustrate the types of stability issues this project aims to address. Similar symptoms do not necessarily indicate identical causes, and the patches are not guaranteed to resolve every reported crash.

## Testing and compatibility

### Gameplay testing

- AYN Odin 3 Portal (16 GB RAM, Adreno 830), GameNative, Epic Games Store version 1.1.5.0, VKD3D-Proton 3.1 and 3.2.
- AYN Odin 2 Max (16 GB RAM, Adreno 740): initial compatibility testing in developing the patch builds.
- The patched builds addressed the observed startup crash, initial world loading failure and Bill's Town LUT allocation crash. Extended testing of PCF + PSARC24 + LUT8 with Developer Mode on Odin 3 included multiple chapters, game completion, saving and loading different save slots, level changes and repeated returns to the main menu.

### Patching tool validation

Python on macOS and the standalone browser patcher on macOS (including Firefox) and Chrome on Android have produced matching default outputs. All four individual patch selections and the combined configuration with Developer Mode have also passed Python-versus-browser binary comparison.

Reference SHA-256 values:

| Configuration | SHA-256 |
| --- | --- |
| Default | `f838348986cccf429122b9486beafc7aee27fc53deea0c890f817832ac247b14` |
| Default + Developer Mode (gameplay-tested reference) | `ed2ff011967d40bb28a6634f0fe161bfb97697f91bab04b9d664b50fed431c02` |

### Current limitations

- Only the supported clean `tlou-i-l.exe` is accepted; `tlou-i.exe`, other builds and previously modified executables are not supported.
- Matching Steam and Epic executables are accepted by hash; gameplay testing has been performed with the Epic version.
- Native Windows gameplay, full-game stability, lower-RAM devices and individual patch combinations require further testing. The default configuration without Developer Mode has passed binary verification but still requires runtime validation.
- These are targeted stability workarounds, not FPS improvements. The underlying causes of resource retention have not been conclusively established.
- No game executable is distributed with the patcher.

## Source

`patches.json` is the shared manifest. `patcher.js` is the browser implementation. Run `python3 build_web.py` to regenerate the standalone HTML from the manifest and JS. No external dependencies.

## Disclaimer

This is an unofficial, community-developed patch created by LonelyBob. It is not affiliated with, endorsed by, or supported by Naughty Dog, Nixxes Software, or Sony Interactive Entertainment.

The patches are provided as-is, without warranty. Use at your own discretion.

All patching is performed locally on your device. No game files are uploaded, distributed, or modified in place by this tool.


## License

Copyright © 2026 LonelyBob.

The patching tools and original project code are licensed under the GNU General Public License v3.0 (GPL-3.0). See the [LICENSE](LICENSE) file for details.

This license does not extend to the original game executable, game assets, or other copyrighted material belonging to their respective owners.

The Last of Us Part I is the property of its respective rights holders.
