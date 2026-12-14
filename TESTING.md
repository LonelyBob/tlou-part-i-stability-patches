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