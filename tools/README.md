# tools

## build_apk.py — update an APK without the Android SDK

Replaces `assets/eyecare.html` inside an existing APK with the current `index.html` and signs the result with **APK Signature Scheme v2** (required for Android 11+ / target SDK 30+).

```bash
pip install cryptography
python3 tools/build_apk.py <base.apk> index.html <output.apk> <key-folder>
```

- `<base.apk>` — a previous release APK (bump `versionCode` in its manifest first if you want it to install as an update).
- `<key-folder>` — folder holding `eyecare-key.pem` and `eyecare-cert.der`. If empty, a new key is generated there (new identity: users must uninstall the old app first).
- Keep the key folder **outside** the repository.

Verify the signature with any v2 verifier, e.g. `apksigner verify --verbose out.apk` or `pip install apksigtool && apksigtool verify out.apk`.
