# Image processing: point operations, noise, edges

Sources: `2026.Bai02_Xulyanh_01`, `_02`, `_03`.

## Point operations (deck 01)

Enhancement `g = T(f)`: spatial domain (point or neighborhood operations) or frequency domain (Fourier). Point operation: `g(x,y) = T(f(x,y))`; same size, adds no information.

- Threshold: 1 if s > T (foreground), else 0 (background).
- Brightness: `g = f + c`; c<0 darker, histogram shifts left; c>0 brighter, shifts right.
- Contrast (values in [0,1]): `g = (f − 0.5)·contrast + 0.5`; contrast > 1 increases it.
- Combined: `g = (f − 0.5)·contrast + 0.5 + brightness`.
- Invert: `g = L − 1 − f`, L = 256.

## Noise (deck 02)

- Causes: sensor limits, heat in long exposure, short exposure, high ISO. Exposure triangle: aperture, shutter, ISO.
- Types: Gaussian (true value plus random value); salt-and-pepper (transmission errors, pixels set to 0 or max); shot/Poisson (photon counting); speckle (medical, radar, SAR). Digital photos: luminance noise, chroma noise, hot pixels.

## Median filter

- Replace the center pixel with the median of the window (square, cross, diagonal cross). Odd n: element (n+1)/2; even n: mean of the two middle ones (or take (n+1)/2 to stay integer).
- Nonlinear: `Med(f+g) ≠ Med(f) + Med(g)`. Good on salt-and-pepper. Preserves edges. Removes thin lines and blunts corners.
- Example: window {5,6,6,4,32,5,3,5,2}: 32 → 5.
- Implementation: sort each window, or sliding histogram (drop left column, add right column, adjust median).

## Quality metrics

- `MSE = (1/n) Σ(Yi − Ŷi)²`
- `PSNR = 10·log10(MAX² / MSE) = 20·log10(MAX) − 10·log10(MSE)` dB; MAX = 255 for 8-bit.
- SSIM combines luminance `l = (2μxμy+c1)/(μx²+μy²+c1)`, contrast `c = (2σxσy+c2)/(σx²+σy²+c2)`, structure `s = (σxy+c3)/(σxσy+c3)`: `SSIM = l^α · c^β · s^γ`. Closer to perception than MSE.
- Code: `skimage.metrics.structural_similarity(gray1, gray2, full=True)`.

## Edge detection (deck 03)

Edge = abrupt intensity change, usually a region boundary.

- Gradient `G = [Gx, Gy]`; magnitude `sqrt(Gx²+Gy²)`, approximated by `|Gx|+|Gy|` or `max`; direction `atan(Gy/Gx)`.
- Simple difference: kernels `[1;−1]` and `[1 −1]` (p29).
- Roberts cross: `[[1,0],[0,−1]]`, `[[0,1],[−1,0]]`.
- Prewitt: `[[−1,−1,−1],[0,0,0],[1,1,1]]`, `[[−1,0,1],[−1,0,1],[−1,0,1]]`.
- Sobel: Gy `[[−1,−2,−1],[0,0,0],[1,2,1]]`, Gx `[[−1,0,1],[−2,0,2],[−1,0,1]]`. Sensitive to noise; thicker edges; compared with Roberts, misses fewer.
- Laplacian `∂²I/∂x² + ∂²I/∂y²`, mask `[[0,1,0],[1,−4,1],[0,1,0]]`; very noise sensitive.
- LoG: Gaussian smooth, Laplacian, zero crossings, linear interpolation for sub-pixel position.
- Canny: grayscale → denoise → gradient → non-maximum suppression → double threshold → hysteresis.
- p48 has a `scipy.ndimage` Sobel function returning magnitude (scaled to 255) and angle.
