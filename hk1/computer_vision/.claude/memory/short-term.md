# Short-term memory

Current state of work. Keep under 50 lines.

## Current focus

Final project: solo, **deadline 2026-11-28 (Saturday), afternoon**. Topic: dog/cat/bird classification with the RepViT paper. Presentation at most 40 minutes. User talks to Claude in Vietnamese. Results: `long-term/experiments.md`.

## Jobs (all finished or stopped, 2026-11-27 21:08)

- Imagenette: 3 rounds done 11:35 (results in `long-term/experiments.md`).
- ImageNet-1K from scratch: **stopped on the user's request 21:05** (Ctrl+C in `w1:p4`) after 3 full epochs, partway into the 4th. `runs/imagenet1k/last.pt` (21:01, step 9000) can continue with `run_imagenet1k.sh`. The user said the demo does not need a self-trained model; the grading form's experiments are covered by CIFAR-10 and Imagenette.
- `monitor.py` (`w1:p5`) and the session watcher stopped too; nothing keeps the Mac awake now.
- 11-28 ~12:00: demo started again (same tabs and commands), four-image headless Chrome check passed; images copied to `demo_project/demo/anh_demo/`.
- 11-28 12:10: user asked for a step-by-step view; added `backend/steps.py` + `POST /explain` and `frontend/src/components/step-explorer.tsx` (4 steps, arrow keys); 6 tests pass, build and headless Chrome check pass, demo restarted. Script v7 demo section updated. Web only (phone app unchanged). Previous code: `demo_before_steps/` in the Claude scratchpad. Wanted done before 13:00.
- 11-28 12:21: phone app has the same four-step view (`assets/model/repvit_m0_9_steps.tflite`, made with `sh scripts/export_model.sh export_steps.py`; `src/model/explain.ts`, `src/components/steps.tsx`). Checked on the simulator, built, installed and launching on the iPhone; step view not yet seen on the phone itself. Previous app code: `app_before_steps/` in the scratchpad. Slide with the phone screenshots shows the old screen.
- Demo (user wants to focus on the current one, authors' model, no switch): ran 20:55-21:09; started again 21:19 on the user's request (tabs `demo-backend` `w1:pE`, `demo-frontend` `w1:pF`, running; stop with Ctrl+C). Start: `uv run uvicorn main:app` in `backend/`, `VITE_API_URL=/api npm run dev` in `frontend/`, http://localhost:5173. Headless Chrome check: cat 96.2, dog 99.8, bird 99.8, banana "not sure"; screenshots and `demo_images/` in the Claude scratchpad.
- CPU test of the stopped ImageNet run (step 3000 of epoch index 3, 250 images per group): not usable for the demo (rule >= 0.5 right 16.1% vs authors 94.5%).
- Phone app: user chose to build it; Xcode 27.2 + iOS simulators installed 21:33, CocoaPods 1.17 installed by Claude. 21:55 Release build runs on the iPhone 18 Pro simulator (first build crashed on launch: iOS 27 needs UIScene, fixed with `ios.enableSceneSupport` in `app.json`; `DEVELOPER_DIR` set). Screen loads with the model; photo prediction not yet checked (4 sample photos added to the simulator). Real iPhone still needs Apple ID in Xcode, cable, Developer Mode.
- About 22:00: added a "Chụp ảnh" button (expo-image-picker camera; typecheck passes), rebuilt 21:58, button shows on the simulator. Camera can only be tested on the real iPhone. Live video classification not built (offered).
- 22:08: Release app built, signed (user's Personal Team) and installed on the user's iPhone 11 Pro Max (iOS 27.2.1); first launch waits for the user to trust the developer on the phone. Fix needed: Xcode had `ENABLE_USER_SCRIPT_SANDBOXING = YES` (JS bundle EPERM); set to NO in `ios/.../project.pbxproj` (generated folder, redo after prebuild). Free signing: expires after 7 days.
- Slide versions in `others/v1..v8/` (reference-deck style since v5; user does not want `TheoSlide_*` folders). v7 was edited by the user (saved 11:56). **Latest `others/v8/`** (12:12, from that v7): two new slides 20-21 with screenshots of the web step view, 24 slides, script v8; v7 untouched.
- 11-28 11:46: user edited v7 (saved 11:44, 23 slides: removed the Imagenette result slide and the thanks slide, slide 19 footnote, small wording on 9); script v7 updated to match (Imagenette numbers moved into conclusion and Q&A). pptx not touched; user may still be editing it. In v6 (11:38) the user also removed the demo line on slide 6; v7 still has it.
- 11-28 11:56: user deleted the numeric-example slide in v7 (now 22 slides). Script v7 resynced: clearer text for slides 10 and 12 (eight steps), example moved to Q&A, about 19 min planned. Check the pptx's slide count before editing the script again.
- User also connects from a Windows PC (Tailscale in WSL, VS Code Remote-SSH) and an iPhone.
- 11-28 14:23-14:27: user missed formulas: **latest `others/v9/`** = user's v8 saved 14:24 (name/ID filled, completion line and footnotes on 15-16 removed) + formulas on slides 11 and 15; script v9 synced.
- 12-12: feedback applied. **Latest deck and script: `12_dec_2026/` (v10, 26 slides, about 20.5 min)**, checked in LibreOffice only. Completion % on slide 1 still missing.
- 12-12 later: **latest is v11** in `12_dec_2026/` (29 slides, about 23.5 min): experiment slides now put the paper beside the project, after `ExcelFormer_BaoCao_example.pdf`. No ablation run on CIFAR-10 (offered: no-SE, no-branch, about 19 min each).

## Open items

- Slides: `others/v1/BaoCao_RepViT.pptx` (46 slides, agent `powerpoint`, pane `w1:p3`). Imagenette rounds 1-3 and the stopped ImageNet-1K run (3 epochs; slide 36, notes of 32) added, last write 2026-11-27 21:07 (35.5 min incl. demo; checked in LibreOffice only). No ImageNet-1K evaluation slide (offered, not approved). Outdated since the demo changed: slide 33, and slide 46 (bird classes now 9-24, four extra groups); not changed, ask the user. Blanks: name, student ID, lecturer, completion %. Check the user's own edits before changing the file.
- Speaking script (11-27 night): `others/v1/KichBan_ThuyetTrinh_RepViT.md`, per slide plus demo and Q&A; not copied into the pptx notes.
- Report: written 12-19 at the user's request (see below).
- Demo still uses the ImageNet model; offered to copy the 3-class weights to `backend/models/` (slide 33 then changes).
- 12:25 (agent in tab `UI designer` `w1:pB`): frontend redone with Tailwind 4 + shadcn (`base-lyra`), styled after https://studio.wcvmjs.com/ ; `styles.css` replaced by `index.css`, new `src/components/`. Build passes; upload, theme toggle and 390 px width checked in headless Chrome, drag and drop not tried. Import icons from `@phosphor-icons/react/dist/csr/<Name>` (the barrel import made the dev page 20.8 MB, now 4.3 MB; production build 0.17 MB). Old frontend: `frontend-before-shadcn/` in that session's scratchpad. Slide 33 needs a new screenshot.
- 12:35-12:50: demo servers stopped and tabs closed (user's request). Built `demo_project/app/` (Expo SDK 57, on-device TFLite, UI follows the shadcn frontend). Verified: TFLite matches PyTorch, typecheck, iOS/Android JS bundles, expo-doctor 21/21, prebuild. Not done: native build / run on a phone (needs Xcode or Android Studio; wait until training is stopped). Not yet in slides.
- The user pasted a Hugging Face token into chat: remind them to revoke it. Never save tokens to files.
- Possible Windows second machine (16 GB, GPU unknown): not used so far.
- Paper read 11-27 night: quote the English `paper/RepViT_arXiv_2307.09283v8.pdf`. The other PDF there is a Vietnamese machine translation with wrong terms (e.g. "SE place." became "Địa điểm phía Đông Nam").

## Recent sessions (newest first, keep 5)

- 12-19 evening: user wants the report in the classmates' book style, not the paper: docx/pdf in `19_dec_2026/` now has cover with logo, lists, 5 chapters named after the class notice (18 pages); it replaced the paper PDF in `26848039 - Đặng Duy Đức - RepViT/`.
- 12-19 later: LaTeX paper version `19_dec_2026/paper/main.tex` (IEEEtran, 5 pages, `tectonic main.tex`). Submission set in `19_dec_2026/26848039 - Đặng Duy Đức - RepViT/` (paper PDF as report, slide v12, source zip 89 MB; extracted copy: backend 6 tests pass, frontend builds). User submits it; slide 1 notes still have a blank completion %.
- 12-19: user asked for the project report; written (Vietnamese, 14 pages, 7 rubric items) as `19_dec_2026/BaoCao_DoAn_CS2203_26848039_DangDuyDuc.docx` + `.pdf`, from deck v12 and `experiments.md`. Completion 100% and lecturer (TS. Mai Tiến Dũng) filled by Claude, user to confirm. Classmates' submissions are in `report/` (structure reference only).
- 2026-11-26/27: CIFAR-10 runs, slides, ImageNet-1K evaluation, long training jobs and monitor set up.
- 12-12 later: user deleted the scripts v10 and v11 (by Claude, on request) and does not want a script for now; only the pptx files remain in `12_dec_2026/`. Authors' model on the CIFAR-10 test set (67.7-69.5% vs 96.27% fine-tuned) is in `long-term/experiments.md`; not yet on a slide (asked the user).
- 12-12: **latest deck `12_dec_2026/BaoCao_RepViT_v12.pptx`** (v11 + new slide 21: authors' weights vs fine-tune on the CIFAR-10 test set; 30 slides; checked in LibreOffice only; no script, user deleted them).
- 12-13: theory exam prep. `dethi/` (Đề 01 May 2026 + class photos of answers and of the Nov 2026 paper); solutions written to `dethi/LoiGiai_CS2203.md` and `.pdf`.
