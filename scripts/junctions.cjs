// Create a group of Windows directory junctions in a single Node process.
const fs = require('node:fs');
const created = [];
try {
  for (const [path, target] of JSON.parse(fs.readFileSync(0, 'utf8'))) {
    fs.symlinkSync(target, path, 'junction');
    created.push(path);
  }
} catch (error) {
  for (const path of created.reverse()) fs.rmdirSync(path);
  throw error;
}
