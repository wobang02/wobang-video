import React from 'react';
import {Composition} from 'remotion';
import {Short} from './Short';
import type {Timeline} from './types';

// Real data always comes from --props=public/episodes/<slug>/timeline.json
const empty: Timeline = {episode: '', fps: 30, durationInFrames: 150, knowledge: '', topic: '', scenes: [], lines: []};

export const Root: React.FC = () => (
  <Composition
    id="Short"
    component={Short as unknown as React.FC<Record<string, unknown>>}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={150}
    defaultProps={empty as unknown as Record<string, unknown>}
    calculateMetadata={({props}) => ({durationInFrames: (props as unknown as Timeline).durationInFrames})}
  />
);
