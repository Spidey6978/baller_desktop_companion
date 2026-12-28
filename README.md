# Baller Desktop Companion

A real-time 3D Windows desktop companion powered by **Godot 4 (.NET 8 / C# + GDScript)** with native Win32 desktop integration.

## Repo Layout

- `assets/` — Runtime-ready `.glb` 3D model, textures, and audio
- `scenes/` — Godot `.tscn` scenes (`Main.tscn`, `Baller.tscn`)
- `scripts/overlay/` — Transparent always-on-top window + dynamic mouse passthrough
- `scripts/brain/` — World Model, Finite State Machine (`BallerBrain`), and `CommandEmitter` safety gate
- `scripts/platform/` — `PlatformWin32.cs` (`user32.dll` P/Invoke bridge)
- `scripts/fx/` — Screen shatter decal, viewport shake, particles
- `art_src/` — Source `.blend` files & Blender automation scripts (`.gdignore`d by Godot)
- `build/` — Local Windows `.exe` export target (gitignored; distribute zips via GitHub Releases)
- `config.toml` — User-editable chaos, audio, and safety gates

## Prerequisites (Dev & Build)

1. **.NET 8 SDK** (`Microsoft.DotNet.SDK.8`)
2. **Godot 4 .NET (Mono)**
3. Windows 10/11 (x64)

## Safety Defaults

Destructive OS actions (`allow_window_close`) are **disabled by default** in `config.toml`, and system/editor windows (`Taskmgr.exe`, `LockApp.exe`, `Code.exe`, `devenv.exe`) are blacklisted.
