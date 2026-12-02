// Shapes of the answers of ../backend/main.py
export type ClassName = "bird" | "cat" | "dog" | "chicken" | "fish" | "pig" | "vehicle";
export type Label = ClassName | "other" | "not sure";

export interface Health {
  status: string;
  model: string;
  device: string;
}

export interface Prediction {
  label: ClassName | "not sure";
  // the trained 3-class model only sends bird, cat, dog and other
  scores: Partial<Record<ClassName, number>> & { other: number };
  top: { index: number; name: string; score: number }[]; // best classes first
  milliseconds: number;
  device: string;
  model: string;
}

export interface Picture {
  title: string;
  size: [number, number];
  image: string; // data URL
}

/** Answer of /explain: what happens inside the model, step by step. */
export interface Explanation {
  preprocessing: {
    images: Picture[];
    channels: { name: string; image: string }[];
    pixel: { name: string; value: number; mean: number; std: number; result: number }[];
    shape: [number, number, number];
  };
  features: {
    name: string;
    blocks: number;
    shape: [number, number, number]; // channels, height, width
    maps: { channel: number; image: string }[];
  }[];
  classification: {
    pooled: number[];
    classes: number;
    top: { index: number; name: string; logit: number; score: number }[];
  };
  decision: {
    groups: {
      name: ClassName;
      classes: number;
      score: number;
      parts: { index: number; name: string; score: number }[];
    }[];
    other: number;
    threshold: number;
    label: ClassName | "not sure";
  };
}
