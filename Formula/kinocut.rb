class Kinocut < Formula
  desc "Guardrailed local video editing CLI and MCP server for AI agents"
  homepage "https://kinocut.dev/"
  url "https://files.pythonhosted.org/packages/source/k/kinocut/kinocut-2.6.0.tar.gz"
  sha256 "d2fe69553429f08b8fdd18acce0682664cf8183a8c1a565c0f4e553b5aa7a097"
  license "Apache-2.0"

  depends_on "ffmpeg"
  depends_on "uv"

  def install
    libexec.install "pyproject.toml", "README.md", "LICENSE"

    %w[kino kinocut mcp-video].each do |cmd|
      (bin/cmd).write <<~EOS
        #!/bin/sh
        exec "#{Formula["uv"].opt_bin}/uvx" --from "kinocut==#{version}" #{cmd} "$@"
      EOS
      chmod 0755, bin/cmd
    end
  end

  test do
    %w[kino kinocut mcp-video].each do |cmd|
      content = (bin/cmd).read
      assert_match "kinocut==#{version}", content
    end
    assert_match %(version = "#{version}"), (libexec/"pyproject.toml").read
    assert_match "uv", shell_output("#{Formula["uv"].opt_bin}/uv --version")
    assert_match "ffmpeg version", shell_output("#{Formula["ffmpeg"].opt_bin}/ffmpeg -version")
  end
end
