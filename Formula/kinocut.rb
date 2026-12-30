class Kinocut < Formula
  desc "Guardrailed local video editing CLI and MCP server for AI agents"
  homepage "https://kinocut.dev/"
  url "https://files.pythonhosted.org/packages/29/2b/4fecc2c4b8aa8d13a02a849a55bf92fdec43ab81af29e25dbbd5ac3acdc3/kinocut-2.6.1.tar.gz"
  sha256 "7aa93b8ff194e9c541685ebe089e325733204fe4563fe1c3ce68e6950626d11a"
  license "Apache-2.0"

  depends_on "ffmpeg"
  depends_on "uv"

  def install
    libexec.install "pyproject.toml", "README.md", "LICENSE"

    %w[kino kinocut mcp-video].each do |cmd|
      (bin/cmd).write <<~EOS
        #!/bin/sh
        exec "#{formula_opt_bin("uv")}/uvx" --from "kinocut==#{version}" #{cmd} "$@"
      EOS
      chmod 0755, bin/cmd
    end
  end

  test do
    %w[kino kinocut mcp-video].each do |cmd|
      content = (bin/cmd).read
      assert_match "kinocut==#{version}", content
    end
    assert_match %Q(version = "#{version}"), (libexec/"pyproject.toml").read
    assert_match "uv", shell_output("#{formula_opt_bin("uv")}/uv --version")
    assert_match "ffmpeg version", shell_output("#{formula_opt_bin("ffmpeg")}/ffmpeg -version")
  end
end
