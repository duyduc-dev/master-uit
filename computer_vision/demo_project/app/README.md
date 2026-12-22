# RepViT Studio (phone app)

The web demo (`../frontend` + `../backend`) as an Expo / React Native app. The model, RepViT-M0.9 (authors' ImageNet-1K weights, reparameterized, 20 MB TensorFlow Lite file), is **inside the app and runs on the phone's CPU**: no backend, no network. Same groups, 50% threshold and top 20 list as the web demo.

## Status

| Checked on 2026-11-27 | Result |
|---|---|
| Converted model against PyTorch (3 random inputs, 5 ImageNet images) | same top-1, probabilities differ by at most 0.000001 |
| `npm run typecheck`, JavaScript bundle for iOS and Android, `expo-doctor`, `expo prebuild` | pass (`react-native-fast-tflite` excluded from the doctor's directory check) |
| iOS Release build on the iPhone 18 Pro simulator (iOS 27.2, Xcode 27.2) | builds; app opens and loads the model (2026-11-27 evening). Picking a photo and predicting: not yet checked |
| **Running on a real phone, Android build** | **not done** |

## Build and install

**Expo Go cannot run this app** (it has a native model library). Build it with `expo run`, in the **Release** configuration: a debug build loads its code from the computer, so it is not offline.

```sh
cd demo_project/app
npm install
```

iPhone (needs a Mac with Xcode from the App Store and CocoaPods, `brew install cocoapods`, both installed here since 2026-11-27; if `xcode-select -p` still shows the command line tools, set `DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer`; on the phone turn on Developer Mode and connect it):

```sh
npx expo run:ios --device --configuration Release
```

If the build fails with `EPERM ... main.jsbundle`, set `ENABLE_USER_SCRIPT_SANDBOXING = NO` in `ios/*.xcodeproj/project.pbxproj`. After installing, trust the developer on the phone (Settings, General, VPN & Device Management; needs a network).

The first time, signing must be set up: open `ios/*.xcworkspace` in Xcode and choose your team. With a free Apple ID the installed app stops opening after 7 days.

Android (needs Android Studio with the SDK, and USB debugging on the phone):

```sh
npx expo run:android --variant release
```

Expo's cloud build (EAS) is the other way; it needs an account and, for an iPhone, a paid Apple Developer membership. It is not set up here.

Do not build while `../training` is training: the Mac has 18 GB of memory.

## Files

| Path | Content |
|---|---|
| `App.tsx`, `src/components/` | the page, following `../frontend/src` |
| `src/model/preprocess.ts` | image to 224 × 224 input (resize 256, center crop) |
| `src/model/classifier.ts` | loads the bundled model, groups and top 20 |
| `assets/model/` | `repvit_m0_9.tflite`, `classes.json` (generated) |
| `scripts/export_model.sh` | regenerates `assets/model/` from `../backend/classifier.py`; run it after changing the groups there |

## Differences from the web demo

- The phone resizes with its own filter (not Python's bicubic) and the image passes through a JPEG step, so scores can differ a little.
- The time shown is the model alone on the phone; do not compare it with the web demo or the paper (Core ML on an iPhone 12).
- No drag and drop. An image comes from the photo library or is taken with the camera ("Chụp ảnh"; the iOS simulator has no camera). Not a live video classifier.
- The paper link and GitHub link open the browser and need a network; recognition does not.
- iOS 27 requires the UIScene lifecycle: without `ios.enableSceneSupport` (`expo-build-properties` in `app.json`) the app crashed at launch. After changing it run `npx expo prebuild --clean -p ios`. SDK 58 does not need the option.
- Expo SDK 57 on purpose: with SDK 58 (React Native 0.88) the underlying Nitro library had an open iOS build error ([nitro#2052](https://github.com/margelo/nitro/issues/2052)). `react-native-nitro-modules` is pinned to 0.35.9.

## Step view

After a prediction the page shows the four steps (preprocessing, feature maps, classification, decision), like the web demo. It uses a second model that returns the intermediate results, `assets/model/repvit_m0_9_steps.tflite` (about 20 MB; its largest difference from PyTorch on the export check was 1.6e-4). Make it with `sh scripts/export_model.sh export_steps.py`; code in `src/model/explain.ts` and `src/components/steps.tsx`.
