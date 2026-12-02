import { Asset } from 'expo-asset';
import { loadTensorflowModel, type TfliteModel } from 'react-native-fast-tflite';
import classes from '../../assets/model/classes.json';
import type { ClassName, Explanation } from '../types';
import { heatmap } from './heatmap';
import { prepare } from './preprocess';

const MEAN = [0.485, 0.456, 0.406];
const STD = [0.229, 0.224, 0.225];
const CHANNELS = 8; // as in ../../scripts/export_steps.py
// name, number of channels in the model, map side, what the stage is made of
const STAGES: [string, number, number, string][] = [
  ['Stem', 48, 56, '2 tích chập 3×3'],
  ['Stage 1', 48, 56, '3 khối RepViT'],
  ['Stage 2', 96, 28, '1 khối giảm mẫu + 3 khối RepViT'],
  ['Stage 3', 192, 14, '1 khối giảm mẫu + 15 khối RepViT'],
  ['Stage 4', 384, 7, '1 khối giảm mẫu + 2 khối RepViT'],
];

let loading: Promise<TfliteModel> | null = null;

/** The second model, which also returns what happens inside. Loaded when first needed. */
function stepsModel() {
  loading ??= (async () => {
    const asset = await Asset.fromModule(require('../../assets/model/repvit_m0_9_steps.tflite')).downloadAsync();
    if (!asset.localUri) throw new Error('Không tìm thấy file mô hình trong ứng dụng');
    return loadTensorflowModel({ url: asset.localUri }, []);
  })().catch((problem) => {
    loading = null; // try again next time
    throw problem;
  });
  return loading;
}

/** The four steps for one image, like ../../../backend/steps.py. */
export async function explain(uri: string): Promise<Explanation> {
  const model = await stepsModel();
  const { input, original, resized, cropped } = await prepare(uri);
  const [output] = await model.run([input.buffer as ArrayBuffer]);
  const values = new Float32Array(output);

  // step 1: the normalized colour channels, as the model computes them
  const centre = (112 * 224 + 112) * 3;
  const channels = ['R', 'G', 'B'].map((name, c) => {
    const plane = new Float32Array(224 * 224);
    for (let i = 0; i < plane.length; i++) plane[i] = (input[i * 3 + c] - MEAN[c]) / STD[c];
    return { name, uri: heatmap(plane, 224) };
  });
  const pixel = ['R', 'G', 'B'].map((name, c) => ({
    name,
    value: Math.round(input[centre + c] * 255),
    mean: MEAN[c],
    std: STD[c],
    result: (input[centre + c] - MEAN[c]) / STD[c],
  }));

  // step 2: the output is the parts put after each other
  let at = 0;
  const features = STAGES.map(([name, count, side, blocks]) => {
    const maps = Array.from({ length: CHANNELS }, () => {
      const map = heatmap(values.subarray(at, at + side * side), side);
      at += side * side;
      return map;
    });
    return { name, blocks, shape: [count, side, side] as [number, number, number], maps };
  });

  // step 3: pooled features, logits, softmax
  const pooled = Array.from(values.subarray(at, at + 384));
  const logits = values.subarray(at + 384);
  if (logits.length !== classes.names.length) throw new Error('File mô hình các bước không khớp');
  const highest = logits.reduce((a, b) => Math.max(a, b), -Infinity);
  const powers = Array.from(logits, (v) => Math.exp(v - highest));
  const total = powers.reduce((a, b) => a + b, 0);
  const probabilities = powers.map((v) => v / total);
  const ranked = probabilities.map((score, index) => ({ index, name: classes.names[index], logit: logits[index], score }));
  const top = [...ranked].sort((a, b) => b.score - a.score).slice(0, 5);

  // step 4: sum per group, then the threshold
  const groups = (Object.entries(classes.groups) as [ClassName, number[]][])
    .map(([name, ids]) => ({
      name,
      classes: ids.length,
      score: ids.reduce((sum, i) => sum + probabilities[i], 0),
      parts: ids.map((i) => ranked[i]).sort((a, b) => b.score - a.score).slice(0, 3),
    }))
    .sort((a, b) => b.score - a.score);

  return {
    preprocessing: {
      images: [
        { title: 'Ảnh gốc', size: original, uri },
        { title: 'Cạnh ngắn về 256', size: resized, uri },
        { title: 'Cắt giữa 224×224', size: [224, 224], uri: cropped },
      ],
      channels,
      pixel,
    },
    features,
    classification: { pooled, top },
    decision: {
      groups,
      other: Math.max(0, 1 - groups.reduce((sum, group) => sum + group.score, 0)),
      label: groups[0].score >= classes.threshold ? groups[0].name : 'not sure',
    },
  };
}
