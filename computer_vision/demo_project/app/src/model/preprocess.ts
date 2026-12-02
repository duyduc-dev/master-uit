import { ImageManipulator, SaveFormat } from 'expo-image-manipulator';
import { decode } from 'jpeg-js';

const RESIZE = 256; // shorter side
const CROP = 224; // the model's input

/**
 * The same steps as the web demo (IMAGENET_PREPROCESS in ../../../backend/classifier.py): resize
 * the shorter side to 256, cut out the middle 224 x 224, scale to 0..1. The normalization is
 * inside the model. The phone's resize filter is not exactly the bicubic one used in Python, so
 * scores can differ slightly from the web demo.
 */
export async function imageToInput(uri: string): Promise<Float32Array> {
  return (await prepare(uri)).input;
}

/** imageToInput, with the sizes and the cut out picture, for the step view. */
export async function prepare(uri: string) {
  const original = await ImageManipulator.manipulate(uri).renderAsync();
  const { width, height } = original;
  const portrait = width <= height;
  const size = {
    width: portrait ? RESIZE : Math.floor((width * RESIZE) / height),
    height: portrait ? Math.floor((height * RESIZE) / width) : RESIZE,
  };
  const cropped = await ImageManipulator.manipulate(original)
    .resize(size)
    .crop({
      originX: Math.round((size.width - CROP) / 2),
      originY: Math.round((size.height - CROP) / 2),
      width: CROP,
      height: CROP,
    })
    .renderAsync();
  const saved = await cropped.saveAsync({ format: SaveFormat.JPEG, compress: 1, base64: true });
  original.release();
  cropped.release();
  if (!saved.base64) throw new Error('Không đọc được ảnh');

  const bytes = Uint8Array.from(atob(saved.base64), (character) => character.charCodeAt(0));
  const image = decode(bytes, { useTArray: true, formatAsRGBA: false });
  if (image.width !== CROP || image.height !== CROP) {
    throw new Error(`Ảnh sau khi cắt có kích thước ${image.width} x ${image.height}`);
  }

  const input = new Float32Array(CROP * CROP * 3); // [1, 224, 224, 3]
  for (let i = 0; i < input.length; i++) input[i] = image.data[i] / 255;
  return {
    input,
    original: [width, height] as [number, number],
    resized: [size.width, size.height] as [number, number],
    cropped: `data:image/jpeg;base64,${saved.base64}`,
  };
}
