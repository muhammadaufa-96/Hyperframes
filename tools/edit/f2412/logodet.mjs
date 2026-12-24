// 24/12: find the client's logo/signs in stills with Grounding DINO (ONNX, CPU). usage: node logodet.mjs <dir of f_<frame>.jpg> <out.json> <part> <parts>
import { createRequire } from 'module'; import fs from 'fs';
const { pipeline, env } = await import(createRequire('/tmp/claude-0/s/406430557267/scratchpad/gd/').resolve('@huggingface/transformers'));
env.cacheDir = '/tmp/claude-0/s/406430557267/scratchpad/hf';
const [dir, out, p, n] = process.argv.slice(2);
const d = await pipeline('zero-shot-object-detection', 'onnx-community/grounding-dino-tiny-ONNX', { dtype: 'q8', session_options: { intraOpNumThreads: Math.floor(4 / n) } });
d.processor.image_processor.size = { shortest_edge: 576, longest_edge: 1024 };
const r = {}; const fl = fs.readdirSync(dir).filter(f => f.endsWith('.jpg')).sort().filter((_, i) => i % n == p);
for (const f of fl) {
  const x = await d(`${dir}/${f}`, ['logo. sign. poster.'], { threshold: 0.22 });
  r[f.match(/\d+/)[0]] = x.map(b => [b.label, +b.score.toFixed(2), ...Object.values(b.box).map(v => Math.round(v))]);
  fs.writeFileSync(`${out}.${p}`, JSON.stringify(r));
}
