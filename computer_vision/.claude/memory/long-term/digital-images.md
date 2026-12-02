# Digital images (Ảnh số)

Source: `2026.Anhso`.

## Digitization

- Sampling (lấy mẫu) discretizes space. Quantization (lượng tử hóa) discretizes values, e.g. 2.3→2, 8.7→9.
- A digital image is a matrix (grid) of pixels. A color image is a tensor, one matrix per channel.
- Eye: detail is seen mainly in central (foveal) vision; the periphery mostly senses motion and color. Camera sensors use a Bayer pattern.

## Bit depth and size

- 1-bit: binary, 0 black, 1 white. 8-bit gray: 0–255, 1 byte. 24-bit RGB: 3 bytes, 256³ = 16,777,216 colors.
- 640×480×24-bit ≈ 921.6 KB. 1200×1600×24-bit = 5.76 MB.
- Resolution = level of detail, usually pixel count; dimensions are written width × height.

## Formats

| Format | Property | Use |
|---|---|---|
| JPEG | lossy, small | photos, web |
| PNG | lossless, transparency | logos, icons, graphics |
| GIF | animation, max 256 colors | simple animation |
| BMP | uncompressed, large | rarely, printing |
| WebP | compresses better than JPEG/PNG, animation and transparency | modern web |
| TIFF | very high quality, layers | professional print, archive |

## Color spaces

- Grayscale: brightness only, usually 256 levels.
- RGB: three 0–255 channels.
- HSV: hue, saturation, value; matches human perception. Slides give H in [0,179], S and V in [0,255] (OpenCV convention).
- YUV: luma Y plus chroma U (blue projection), V (red projection); TV, compression.

OpenCV reads BGR; show with matplotlib using `img[:,:,::-1]`.

## Comparing two images

- Same size: `d(A,B) = Σi Σj |A(i,j) − B(i,j)|` (slide example gives 185).
- Different size: rescale to the same size first.
- Same content in another arrangement (mirrored): pixel distance is not 0, but comparing a count vector of values gives 0. Conclusion: image → matrix → vector.

## Measures

- Distance properties: non-negative, symmetric, triangle inequality.
- Euclidean `sqrt(Σ(xi−yi)²)`; Manhattan `Σ|xi−yi|`; Minkowski `(Σ|xi−yi|^q)^(1/q)`.
- Cosine similarity `A·B / (‖A‖‖B‖)`. Jaccard `|A∩B| / |A∪B|` (example 2/7 = 0.286).
- A(3,4), B(6,8): Euclidean 5, cosine 1. After normalizing to unit vectors the distance is 0. So normalize vectors before using distance.
