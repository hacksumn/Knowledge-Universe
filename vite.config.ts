import { defineConfig } from 'vitest/config';
import react from '@vitejs/plugin-react';
export default defineConfig({ base: './', plugins: [react()], test: {include:['tests/*.test.ts']}, server: { host: '0.0.0.0' }, build: {rollupOptions:{output:{manualChunks(id){if(id.endsWith('open-reading.json'))return 'open-reading';if(id.includes('node_modules/three/'))return 'three';if(id.includes('node_modules'))return 'vendor';}}}} });
