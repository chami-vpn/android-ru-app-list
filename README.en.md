<p align="center"><img src="assets/banner.svg" width="100%" alt="Android RU App List"></p>

<p align="center">Package names and SHA-256 signing certificate fingerprints<br>for routing and filtering traffic from Russian Android apps.</p>

<p align="center"><a href="https://github.com/chami-vpn/android-ru-app-list/releases/latest"><img src="assets/download-en.svg" width="202" alt="Download catalog"></a></p>

<!-- snapshot -->
<p align="center"><a href="https://github.com/chami-vpn/android-ru-app-list/releases/tag/v1.0.0"><kbd>v1.0.0</kbd></a> <a href="https://github.com/chami-vpn/android-ru-app-list/releases/download/v1.0.0/2026121303.tsv"><kbd>TSV</kbd></a> <a href="https://github.com/chami-vpn/android-ru-app-list/releases/download/v1.0.0/manifest.json"><kbd>manifest.json</kbd></a> <a href="LICENSE"><kbd>CC0 1.0</kbd></a><br><b>728</b> packages · <b>750</b> package–fingerprint pairs</p>
<!-- /snapshot -->

<p align="center"><a href="README.md">Русский</a> · <a href="VERIFY.md#verify-a-release">Verification</a> · <a href="https://github.com/chami-vpn/android-ru-app-list/releases">All releases</a></p>

## How to use the catalog

1. Download the `.tsv` file and `manifest.json` from **Assets** in the same release. The **Source code** archives do not include these files.
2. [Verify the signature and checksum](VERIFY.md#verify-a-release). Look up the exact, case-sensitive package name.
3. Compute the SHA-256 digest of the DER-encoded signing certificate. Compare it with each fingerprint in the row. Treat the app as unverified if none match.

## TSV format

UTF-8 without a header. Each row contains a package name, a tab and one or more space-separated fingerprints. Each fingerprint consists of 64 lowercase hexadecimal characters without colons.

```text
aero.pobeda.twa	ed46409ab4b1edc1bda94283ea464a6057181e6bb73fdcee55a7ede4df6bd027
```

Different packages can share a certificate, and different stores can distribute the same app with different signatures. The catalog does not cover every distribution channel or guarantee that an app is safe.

## Terms of use

The TSV data and snapshot metadata are available under [CC0 1.0](LICENSE) to the extent of the publisher’s rights. You can copy, modify and use the data commercially. Attribution to the [source](https://github.com/chami-vpn/android-ru-app-list) is optional.

CC0 applies only to catalog data. It does not cover code, apps or trademarks.
