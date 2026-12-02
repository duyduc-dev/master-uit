// Same shapes as ../../frontend/src/types.ts, but produced on the phone.
export type ClassName = 'bird' | 'cat' | 'dog' | 'chicken' | 'fish' | 'pig' | 'vehicle';
export type Label = ClassName | 'other' | 'not sure';

export interface Prediction {
  label: ClassName | 'not sure';
  scores: Record<ClassName, number> & { other: number };
  top: { index: number; name: string; score: number }[]; // best classes first
  milliseconds: number; // time of the model alone, without reading the image
}

// Same shape as Explanation in ../../frontend/src/types.ts.
export interface Explanation {
  preprocessing: {
    images: { title: string; size: [number, number]; uri: string }[];
    channels: { name: string; uri: string }[];
    pixel: { name: string; value: number; mean: number; std: number; result: number }[];
  };
  features: { name: string; blocks: string; shape: [number, number, number]; maps: string[] }[];
  classification: { pooled: number[]; top: { index: number; name: string; logit: number; score: number }[] };
  decision: {
    groups: { name: ClassName; classes: number; score: number; parts: { name: string; score: number }[] }[];
    other: number;
    label: ClassName | 'not sure';
  };
}
