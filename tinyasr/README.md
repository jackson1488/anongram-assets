# TinyASR inference mirror v1

This repository mirrors the Apache-2.0 [TinyASR source](https://github.com/dkaraush/tinyasr/tree/c2e03f26442ab2e4b9e14c3919a85eede2f86d84) and the [official Hugging Face TinyASR inference models](https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/models).

* `manifest.json`: versioned URLs, exact sizes and SHA-256 values from the upstream LFS metadata, the source revision, and supported language codes.
* `MODELS-LICENSE` and `MODELS-README.md`: unmodified official model license and card.
* `source/`: upstream source snapshot excluding the large `models/` folder, verified against each upstream Git blob SHA, with its original LICENSE.
* `tinyasr-source.tar.gz` and `source-files.json`: deterministic source archive and per-file SHA-256.
* [GitHub release tinyasr-v1](https://github.com/jackson1488/anongram-assets/releases/tag/tinyasr-v1): all 41 pinned inference packages and the source archive, plus verification metadata.

The release workflow verifies bytes before uploading and checks metadata before publishing. Model packages stay in GitHub Releases rather than Git history. Existing releases are not mutated: use a new release tag and a new verified manifest for later upstream revisions. All transcription should happen locally in AnonGram; no recordings need to be sent to Hugging Face or the mirror.

The upstream model card declares 74 language codes. Some packs share languages or cover more than one locale (including Norwegian Bokmål and Nynorsk).
