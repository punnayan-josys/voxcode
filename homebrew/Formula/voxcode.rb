# Template: copy this to your homebrew-voxcode repo and set url + sha256.
# See homebrew/README.md in the voxcode repo.

class Voxcode < Formula
  desc "Simple voice transcription: record, transcribe once, send/edit/retry, pipe-friendly"
  homepage "https://github.com/YOUR_USERNAME/voxcode"
  url "https://github.com/YOUR_USERNAME/voxcode/releases/download/v0.1.0/voxcode-macos"
  sha256 "REPLACE_WITH_SHASUM_A_256_OUTPUT"
  version "0.1.0"

  def install
    bin.install "voxcode-macos" => "vox"
  end
end
