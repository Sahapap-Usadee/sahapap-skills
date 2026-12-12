#!/usr/bin/env node
const { spawnSync } = require('node:child_process');
const path = require('node:path');

const [major, minor] = process.versions.node.split('.').map(Number);
if (major < 22 || (major === 22 && minor < 20)) {
  console.warn('This installer was tested with Node.js 22.20+. Upgrade Node if installation fails.');
}

const windows = process.platform === 'win32';
const minimum = windows ? 12 : 9;
const candidates = windows ? [['py', '-3'], ['python'], ['python3']] : [['python3'], ['python']];
const env = { ...process.env, PYTHONUTF8: '1' };
const python = candidates.find(([cmd, ...args]) =>
  spawnSync(cmd, [...args, '-c', 'import sys; sys.exit(sys.version_info < (3, ' + minimum + '))'],
            { stdio: 'ignore', env }).status === 0);
if (!python) {
  console.error('Install Python 3.' + minimum + ' or newer, then reopen the terminal.');
  process.exit(1);
}
const [cmd, ...args] = python;
const result = spawnSync(cmd, [...args, path.join(__dirname, 'stable.py'), ...process.argv.slice(2)],
                         { stdio: 'inherit', env });
if (result.error) console.error(result.error.message);
process.exitCode = result.status ?? 1;
