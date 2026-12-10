import React from 'react';
import {Composition} from 'remotion';
import {Video, DURATION} from './Video';
export const Root: React.FC = () => (
  <Composition id="Tomorrow" component={Video} durationInFrames={DURATION} fps={30} width={1920} height={1080} />
);
