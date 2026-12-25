# KyaniteLabs Homebrew Tap

Official Homebrew tap for [SandRunes](https://github.com/KyaniteLabs/SandRunes), a cross-vendor local LLM inference engine.

## Install

```bash
brew install kyanitelabs/tap/sandrunes
```

On Linux hosts with NVIDIA GPUs, use the one-line installer instead so you get the CUDA archive rather than Vulkan:

```bash
curl -fsSL https://raw.githubusercontent.com/KyaniteLabs/SandRunes/main/tools/sandrune/packaging/install.sh | sh
```

Verify the installation:

```bash
sandrunes --help
sandrunes doctor
```

## Release

Current formula version: `v0.10.3`

Release artifacts and checksums:
https://github.com/KyaniteLabs/SandRunes/releases/tag/v0.10.3
