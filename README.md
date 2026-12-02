# LocalEnhance — isolated iPad prototype
Free, offline, unlimited full-image AI restoration using Real-ESRGAN x4 Core ML. Processes overlapping tiles and outputs a new JPEG at original resolution. No uploads, ads or account. EXIF orientation normalized; HDR and other metadata not preserved.
## Build
On this test branch, the push triggers GitHub Actions. Download unsigned IPA from successful build artifacts. Install with Sideloadly or AltStore on Windows; free Apple signing expires after about seven days.
## Shortcuts
Launch the app first. Create Select Photos → Enhance Photo → Save to Photo Album. Test manually before configuring Camera closed → Run Immediately. The app does not automatically install an automation or track processed photo IDs. Test timeout, orientation, memory and quality on actual iPad.
## Tests
CI compiles the iOS app and runs Core ML on a synthetic gradient on the Mac runner. This does not test iPad hardware, photo quality or background Shortcuts execution. No family photos in this public test repository.
## Model
Real-ESRGAN by Xintao Wang et al. (BSD-3-Clause), converted by Daisuke Majima (john-rocky). https://huggingface.co/mlboydaisuke/Real-ESRGAN-x4-CoreML. Pinned revision f1693203d7a0770ca7055cedfcbefb5260ee0561.
