export type Key = {f: number; x?: number; y?: number; scale?: number; opacity?: number; rot?: number; p?: number};

export type Obj = {
  type: 'sprite' | 'hero' | 'text' | 'line';
  src?: string;
  pose?: 'idle' | 'walk' | 'cheer';
  x?: number; y?: number; scale?: number; opacity?: number; rot?: number;
  text?: string; size?: number; color?: string; font?: 'pixel' | 'sans';
  x1?: number; y1?: number; x2?: number; y2?: number; p?: number; width?: number;
  loop?: 'float' | 'pulse' | 'twinkle' | 'bob';
  orbit?: {cx: number; cy: number; r: number; sec: number; start?: number};
  keys: Key[];
};

export type Scene = {
  id: 'hook' | 'basics' | 'twist' | 'explain' | 'answer' | 'ending';
  from: number; dur: number; bg: string | null; objects: Obj[];
  sfx: {src: string; from: number; volume: number}[];
};

export type Line = {scene: string; from: number; dur: number; text: string; hl: string[]; audio: string; speechDur: number};

export type Timeline = {
  episode: string; fps: number; durationInFrames: number; knowledge: string; topic: string;
  scenes: Scene[]; lines: Line[];
};
