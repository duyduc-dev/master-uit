# Data augmentation and geometric transforms

Source: `Bai04_Cac phep bien doi hinh hoc`.

## Augmentation

Creates modified training data to reduce overfitting and improve generalization. Image kinds: geometric, color space, kernel filters (sharpen/blur), random erasing, image mixing. Tools shown: TensorFlow, Keras `ImageDataGenerator`, Roboflow. Assignment: see [course](course.md).

## Geometric transform: two steps

1. Map pixel coordinates.
2. Compute brightness on the new grid by interpolation.

## Interpolation

- Nearest neighbor: value of the closest pixel.
- Bilinear (2×2): `f(x,y') = μ·f(x,y+1) + (1−μ)·f(x,y)`, same for row x+1, then `f(x',y') = λ·f(x+1,y') + (1−λ)·f(x,y')`.
- General: `f(x') = R(−λ)·f(x1) + R(1−λ)·f(x2)`, λ = x' − x1. R0 (box) gives nearest; R1 (triangle, 1−|u|) gives linear.
- Cubic kernel: `1.5|u|³ − 2.5|u|² + 1` for |u|≤1; `−0.5|u|³ + 2.5|u|² − 4|u| + 2` for 1<|u|≤2.
- Bicubic uses a 4×4 neighborhood: fit rows, then the column.
- Cost and quality: nearest < bilinear < bicubic.
- Example 2×2 [[10,20],[30,40]] → 4×4 rows: 10 12 17 20 / 15 17 22 25 / 25 27 32 35 / 30 32 37 40.

## Transforms

- Scale, reflect/flip, translate, rotate, shear, affine.
- Shear: `x = u + a·v`, `y = v`.
- Rotation (counter-clockwise): `[x';y'] = [[cos,−sin],[sin,cos]]·[x;y]`; inverse uses the transpose.
- Rotation problems: pixels leave the frame, and non-integer positions. Remedy: enlarge the bounding rectangle, rotate each output pixel back, interpolate if it falls inside the source.
- Affine: `p2 = A·p1 + B` (6 parameters, fixed by 3 point pairs). Translation: A = I, B = [b1;b2]. Rotation: A = rotation matrix, B = 0 (slide: positive angle clockwise). Scaling: A = diag(a11,a22).
- OpenCV: `getRotationMatrix2D` + `warpAffine`; shear matrix `[[1,s,0],[0,1,0]]`; flags `INTER_NEAREST/LINEAR/CUBIC`.
