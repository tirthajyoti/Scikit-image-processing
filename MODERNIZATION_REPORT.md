# Image-processing notebook modernization

- All 34 notebooks retained; refreshed scikit-image 0.26 and NumPy 2 APIs.
- Updated contour coordinate ordering, channel axes, histogram matching, denoising, footprint, marching cubes, drawing, padding, SSIM, and skeletonization.
- Corrected mean squared error calculation and adaptive threshold comparison.
- Existing MRI asset preserved and case-sensitive path corrected.
- Missing Starry Night and torus images replaced with a bundled astronaut reference and generated 3-D torus, with notes in the notebook. SciPy's removed ascent example uses the bundled camera image. These replacements do not require downloads.
- Retired historical dependency profile retained for archival reference only; use requirements.txt for current execution.
- CI runs every notebook in separate kernels; numerical tests validate representative image invariants.
