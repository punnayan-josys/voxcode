class Voxcode < Formula
  desc "Local streaming voice transcription CLI for developers"
  homepage "https://github.com/punnayan-josys/voxcode"
  url "https://github.com/punnayan-josys/voxcode/releases/download/v0.1.1/voxcode-macos"
  sha256 "33c622e07108641f52c328eb5ea14f5303188dac3e9cdb798d1c2e1b92c47037"
  license "MIT"
  version "0.1.1"

  def install
    bin.install "voxcode-macos" => "vox"
  end

  test do
    system "#{bin}/vox", "--help"
  end
end
