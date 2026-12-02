# Android wrapper

A minimal WebView app (`in.visionbridge.eyecare.android`, min SDK 29, target SDK 36) that loads `index.html` from the APK assets. The Gradle build copies `../index.html` into `app/src/main/assets/eyecare.html` automatically.

## Build with Android Studio

1. Open the `android/` folder in Android Studio (Ladybug or newer) and let it sync. It will add the Gradle wrapper if prompted.
2. *Build → Build App Bundle(s) / APK(s) → Build APK(s)* for a debug build.
3. For a release build, set up signing (below) and run *Build → Generate Signed App Bundle / APK* or `./gradlew assembleRelease`.

## Keep the same signing identity

Published releases are signed with the Vision Bridge demo key (`eyecare-key.pem` + `eyecare-cert.der`). To sign Android Studio builds with the same identity — so they install as updates — convert it once to a PKCS#12 keystore, **outside the repository**:

```bash
openssl x509 -inform der -in eyecare-cert.der -out eyecare-cert.pem
openssl pkcs12 -export -inkey eyecare-key.pem -in eyecare-cert.pem -name visionbridge -out visionbridge.p12
```

Then create `android/keystore.properties` (git-ignored):

```
storeFile=/absolute/path/to/visionbridge.p12
storePassword=your-password
keyAlias=visionbridge
keyPassword=your-password
```

## Behaviour

- JavaScript and DOM storage enabled (demo data lives in `localStorage`).
- External `http(s)`, `tel:` and `mailto:` links open outside the app.
- Back closes an open dialog first, then exits.
- Blob downloads (e.g. ERPNext JSON export) are not handled by the WebView; use *Copy JSON* or the browser version.

> This source mirrors the published APK (same package, activity and settings) with three additions: launcher icon, external-link handling and back-button handling. It has not been compiled in CI yet — expect Android Studio to suggest plugin version updates.
