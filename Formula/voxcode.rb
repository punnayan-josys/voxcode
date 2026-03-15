class Voxcode < Formula
  desc "Simple voice transcription CLI: record, transcribe once, send/edit/retry"
  homepage "https://github.com/YOUR_GITHUB_USERNAME/voxcode"
  url "https://github.com/YOUR_GITHUB_USERNAME/voxcode/releases/download/v0.1.0/voxcode-macos"
  sha256 "REPLACE_WITH_SHA256"
  license "MIT"
  version "0.1.0"

  def install
    bin.install "voxcode-macos" => "vox"
  end

  test do
    system "#{bin}/vox", "--help"
  end
end
