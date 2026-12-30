# KyaniteLabs Homebrew Tap

Official Homebrew tap for KyaniteLabs tools:

- **Kinocut** — Guardrailed local video editing CLI and MCP server for AI agents
- **SandRunes** — Cross-vendor local LLM inference engine

## Install Kinocut

```bash
brew install kyanitelabs/tap/kinocut
kino doctor
```

Current Kinocut formula version: `2.6.0` (depends on `ffmpeg` and `uv`; invokes `uvx --from kinocut==2.6.0`).

`Formula/kinocut.rb` syncs automatically from PyPI via `.github/workflows/sync-kinocut.yml`.

## Install SandRunes

```bash
brew install kyanitelabs/tap/sandrunes
sandrunes --help
sandrunes doctor
```

On Linux hosts with NVIDIA GPUs, use the one-line installer instead so you get the CUDA archive rather than Vulkan:

```bash
curl -fsSL https://raw.githubusercontent.com/KyaniteLabs/SandRunes/main/tools/sandrune/packaging/install.sh | sh
```

Current SandRunes formula version: `v0.10.3`

Release artifacts and checksums:
https://github.com/KyaniteLabs/SandRunes/releases/tag/v0.10.3
