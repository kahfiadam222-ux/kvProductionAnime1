import { readFileSync } from 'fs';
const src = readFileSync('kk/engine/petarung.js','utf8'); const m = src.match(/acak = (\([^\n]*?\n?)/); 
const i = src.indexOf('acak ='); console.log(src.slice(i, i+220));
