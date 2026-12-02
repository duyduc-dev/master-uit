// The "viridis" colours of ../../../backend/steps.py, low to high.
const SCALE = [
  [68, 1, 84],
  [59, 82, 139],
  [33, 145, 140],
  [94, 201, 98],
  [253, 231, 37],
];

export function colour(share: number): [number, number, number] {
  const x = share * (SCALE.length - 1);
  const low = Math.max(0, Math.min(Math.floor(x), SCALE.length - 2));
  const [r, g, b] = SCALE[low].map((v, i) => Math.round(v + (SCALE[low + 1][i] - v) * (x - low)));
  return [r, g, b];
}

/**
 * A square map of side x side values as a coloured picture (data URI), scaled to its own lowest
 * and highest value and enlarged without smoothing. A BMP file: no compression, so no library.
 */
export function heatmap(values: ArrayLike<number>, side: number): string {
  let low = Infinity;
  let high = -Infinity;
  for (let i = 0; i < values.length; i++) {
    low = Math.min(low, values[i]);
    high = Math.max(high, values[i]);
  }
  const range = Math.max(high - low, 1e-6);
  const colours = Array.from({ length: values.length }, (_, i) => colour((values[i] - low) / range));

  const scale = Math.max(1, Math.floor(112 / side));
  const size = side * scale;
  const rowBytes = Math.ceil((size * 3) / 4) * 4;
  const bytes = new Uint8Array(54 + rowBytes * size);
  const header = new DataView(bytes.buffer);
  bytes[0] = 0x42; // "BM"
  bytes[1] = 0x4d;
  header.setUint32(2, bytes.length, true);
  header.setUint32(10, 54, true); // where the pixels start
  header.setUint32(14, 40, true);
  header.setInt32(18, size, true);
  header.setInt32(22, -size, true); // negative: the first row is the top one
  header.setUint16(26, 1, true);
  header.setUint16(28, 24, true);
  header.setUint32(34, rowBytes * size, true);
  for (let y = 0; y < size; y++) {
    for (let x = 0; x < size; x++) {
      const [r, g, b] = colours[Math.floor(y / scale) * side + Math.floor(x / scale)];
      const at = 54 + y * rowBytes + x * 3;
      bytes[at] = b;
      bytes[at + 1] = g;
      bytes[at + 2] = r;
    }
  }
  let text = '';
  for (let i = 0; i < bytes.length; i += 8192) text += String.fromCharCode(...bytes.subarray(i, i + 8192));
  return `data:image/bmp;base64,${btoa(text)}`;
}
