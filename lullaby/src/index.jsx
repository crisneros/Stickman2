import React from 'react';
import {registerRoot, Composition} from 'remotion';
import {Lullaby} from './Lullaby';
import TL from './timeline.json';
const Root = () => <Composition id="Lullaby" component={Lullaby} durationInFrames={Math.ceil(TL.dur * 60)} fps={60} width={1080} height={1920} />;
registerRoot(Root);
