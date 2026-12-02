import { Asset } from 'expo-asset';
import { loadTensorflowModel, type TfliteModel } from 'react-native-fast-tflite';
import classes from '../../assets/model/classes.json';
import type { ClassName, Prediction } from '../types';
import { imageToInput } from './preprocess';

export const MODEL_NAME = classes.model;
const GROUPS = Object.entries(classes.groups) as [ClassName, number[]][];

/** Loads the model that is bundled in the app (no network) and runs it once to warm it up. */
export async function loadClassifier(): Promise<TfliteModel> {
  // Copy the bundled file to a real file first: in an Android release build the bundled asset is
  // only a resource name, which the model library cannot open.
  const asset = await Asset.fromModule(require('../../assets/model/repvit_m0_9.tflite')).downloadAsync();
  if (!asset.localUri) throw new Error('Không tìm thấy file mô hình trong ứng dụng');
  const model = await loadTensorflowModel({ url: asset.localUri }, []); // [] = CPU
  await model.run([new Float32Array(224 * 224 * 3).buffer as ArrayBuffer]);
  return model;
}

/** The scoring of Classifier.predict in ../../../backend/classifier.py. */
export async function classify(model: TfliteModel, uri: string): Promise<Prediction> {
  const input = await imageToInput(uri);
  const start = performance.now();
  const [output] = await model.run([input.buffer as ArrayBuffer]);
  const milliseconds = Math.round((performance.now() - start) * 100) / 100;
  const probabilities = new Float32Array(output); // 1000 values, softmax is inside the model

  const sums = GROUPS.map(([name, indices]) => [name, indices.reduce((sum, i) => sum + probabilities[i], 0)] as const);
  const scores = {
    ...(Object.fromEntries(sums) as Record<ClassName, number>),
    other: Math.max(0, 1 - sums.reduce((sum, [, score]) => sum + score, 0)),
  };
  const [best, bestScore] = sums.reduce((top, entry) => (entry[1] > top[1] ? entry : top));

  const top = Array.from(probabilities, (score, index) => ({ index, name: classes.names[index], score }))
    .sort((a, b) => b.score - a.score)
    .slice(0, classes.top);

  return { label: bestScore >= classes.threshold ? best : 'not sure', scores, top, milliseconds };
}

export const THRESHOLD = classes.threshold;
