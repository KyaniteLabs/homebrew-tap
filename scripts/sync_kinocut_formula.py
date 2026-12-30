#!/usr/bin/env python3
"""Sync Formula/kinocut.rb and README.md in KyaniteLabs/homebrew-tap from PyPI."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FORMULA_PATH = ROOT / "Formula" / "kinocut.rb"
README_PATH = ROOT / "README.md"
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
README_LINE_RE = re.compile(
    r"Current Kinocut formula version: `[^`]+` \(depends on `ffmpeg` and `uv`; invokes `uvx --from kinocut==[^`]+`\)\."
)


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "kyanitelabs-homebrew-tap-sync/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:  # noqa: S310
        return json.loads(resp.read().decode("utf-8"))


def select_sdist(data: dict, version: str) -> tuple[str, str]:
    candidates = data.get("urls") or data.get("releases", {}).get(version, [])
    for entry in candidates:
        if entry.get("packagetype") != "sdist" or entry.get("yanked"):
            continue
        url = entry.get("url", "")
        sha256 = (entry.get("digests") or {}).get("sha256", "")
        if url.startswith("https://files.pythonhosted.org/packages/") and SHA256_RE.fullmatch(sha256):
            return url, sha256
    raise RuntimeError(f"No valid non-yanked PyPI sdist found for kinocut=={version}")


def render_formula(url: str, sha256: str) -> str:
    return f'''class Kinocut < Formula
  desc "Guardrailed local video editing CLI and MCP server for AI agents"
  homepage "https://kinocut.dev/"
  url "{url}"
  sha256 "{sha256}"
  license "Apache-2.0"

  depends_on "ffmpeg"
  depends_on "uv"

  def install
    libexec.install "pyproject.toml", "README.md", "LICENSE"

    %w[kino kinocut mcp-video].each do |cmd|
      (bin/cmd).write <<~EOS
        #!/bin/sh
        exec "#{{formula_opt_bin("uv")}}/uvx" --from "kinocut==#{{version}}" #{{cmd}} "$@"
      EOS
      chmod 0755, bin/cmd
    end
  end

  test do
    %w[kino kinocut mcp-video].each do |cmd|
      content = (bin/cmd).read
      assert_match "kinocut==#{{version}}", content
    end
    assert_match %Q(version = "#{{version}}"), (libexec/"pyproject.toml").read
    assert_match "uv", shell_output("#{{formula_opt_bin("uv")}}/uv --version")
    assert_match "ffmpeg version", shell_output("#{{formula_opt_bin("ffmpeg")}}/ffmpeg -version")
  end
end
'''


def main() -> int:
    requested = os.environ.get("INPUT_VERSION", "").strip()
    if requested:
        if not VERSION_RE.fullmatch(requested):
            print(f"error: invalid version input {requested!r} (expected X.Y.Z)", file=sys.stderr)
            return 1
        data = fetch_json(f"https://pypi.org/pypi/kinocut/{requested}/json")
        version = requested
    else:
        data = fetch_json("https://pypi.org/pypi/kinocut/json")
        version = str((data.get("info") or {}).get("version", "")).strip()
        if not VERSION_RE.fullmatch(version):
            print(f"Skipping non-stable PyPI version {version!r}")
            return 0

    url, sha256 = select_sdist(data, version)
    FORMULA_PATH.write_text(render_formula(url, sha256), encoding="utf-8")

    readme = README_PATH.read_text(encoding="utf-8")
    replacement = (
        f"Current Kinocut formula version: `{version}` "
        f"(depends on `ffmpeg` and `uv`; invokes `uvx --from kinocut=={version}`)."
    )
    updated, count = README_LINE_RE.subn(replacement, readme, count=1)
    if count != 1:
        print("error: could not find 'Current Kinocut formula version:' line in README.md", file=sys.stderr)
        return 1
    README_PATH.write_text(updated, encoding="utf-8")

    print(f"Synced kinocut {version} ({sha256[:12]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
