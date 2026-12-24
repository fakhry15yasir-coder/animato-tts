import {Composition, registerRoot} from 'remotion';
import React from 'react';
import {Film, FRAMES, SAMPLES} from './Film';
registerRoot(() => <><Composition id="F" component={Film} width={1080} height={1920} fps={30} durationInFrames={FRAMES} /><Composition id="S" component={Film} defaultProps={{sub: true}} width={1080} height={1920} fps={30} durationInFrames={SAMPLES.length} calculateMetadata={() => {console.log('COUNTS ' + JSON.stringify(SAMPLES.map((x) => x[0]))); return {};}} /></>);
