#!/usr/bin/env node
// Proves the ng-app-generator skill's template: creates one app per design system in a temporary folder outside this
// repository, installs it the way the skill does and runs lint, ESLint over every file, formatting check, build,
// unit tests and e2e. Prints one result line per design system and check and exits 1 on any failure.
//
//   node scripts/verify-app-template.mjs                    every design system
//   node scripts/verify-app-template.mjs spartan zard       only these
//   node scripts/verify-app-template.mjs --keep             keep the temporary apps for a look
//   node scripts/verify-app-template.mjs --all-browsers     e2e in every browser of the Playwright config, not only
//                                                           Chromium (needs `pnpm exec playwright install`)
import { spawnSync } from 'node:child_process';
import { existsSync, mkdtempSync, readdirSync, rmSync } from 'node:fs';
import { createServer } from 'node:net';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseArgs } from 'node:util';

const repoDir = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const skillDir = join(repoDir, '.agents/skills/ng-app-generator');
const createApp = join(skillDir, 'scripts/create-app.mjs');
const overlaysDir = join(skillDir, 'assets/template/overlays');
// http://localhost:4200 belongs to the person at the keyboard: e2e never runs there
const RESERVED_PORT = 4200;
const TIMEOUT = 600_000;
const INSTALL_LABEL = 'create-app.mjs <app> --install';

const { values: options, positionals } = parseArgs({
  allowPositionals: true,
  options: { keep: { type: 'boolean' }, 'all-browsers': { type: 'boolean' } },
});
const available = readdirSync(overlaysDir).filter((id) => existsSync(join(overlaysDir, id, 'overlay.json')));
const designSystems = positionals.length > 0 ? positionals : available;
const unknown = designSystems.filter((id) => !available.includes(id));
if (unknown.length > 0) {
  console.error(
    `verify-app-template: unknown design system ${unknown.join(', ')} – choose from ${available.join(', ')}`,
  );
  process.exit(1);
}

const results = [];

// runs one check and keeps its output for the case that it fails; every command is fixed here, none is user input
function check(designSystem, name, command, { cwd = repoDir, env = {}, label = command } = {}) {
  process.stdout.write(`… ${designSystem} ${name}\n`);
  const result = spawnSync(command, {
    cwd,
    encoding: 'utf8',
    env: { ...process.env, ...env },
    maxBuffer: 64 * 1024 * 1024,
    shell: true,
    timeout: TIMEOUT,
  });
  const hasPassed = result.status === 0;
  results.push({ designSystem, name, status: hasPassed ? 'PASS' : 'FAIL', command: label });
  if (!hasPassed) {
    const output = `${result.stdout ?? ''}${result.stderr ?? ''}${result.error?.message ?? ''}`;
    console.error(output.split('\n').slice(-60).join('\n'));
  }
  return hasPassed;
}

function skip(designSystem, names, reason) {
  for (const name of names) {
    results.push({ designSystem, name, status: 'SKIP', command: reason });
  }
}

function freePort() {
  return new Promise((resolvePort, reject) => {
    const server = createServer();
    server.once('error', reject);
    server.listen(0, 'localhost', () => {
      const { port } = server.address();
      server.close(() => (port === RESERVED_PORT ? freePort().then(resolvePort, reject) : resolvePort(port)));
    });
  });
}

async function verify(designSystem, rootDir) {
  const appDir = join(rootDir, designSystem);
  const checks = ['install', 'lint', 'hook', 'format', 'build', 'unit', 'e2e'];
  const create =
    `node "${createApp}" "${appDir}" --name verify-${designSystem} --title "Verify App" --prefix app ` +
    `--design-system ${designSystem}`;
  if (!check(designSystem, 'create', create, { label: `create-app.mjs <app> --design-system ${designSystem}` })) {
    return skip(designSystem, checks, 'not created');
  }
  if (!check(designSystem, 'install', `node "${createApp}" "${appDir}" --install`, { label: INSTALL_LABEL })) {
    return skip(designSystem, checks.slice(1), 'not installed');
  }
  const inApp = { cwd: appDir };
  check(designSystem, 'lint', 'pnpm lint', inApp);
  // the pre-commit hook lints every staged file, also outside the patterns of `pnpm lint`: copied-in code, configs
  check(designSystem, 'hook', 'pnpm exec eslint .', inApp);
  check(designSystem, 'format', 'pnpm format:check', inApp);
  check(designSystem, 'build', 'pnpm build', inApp);
  check(designSystem, 'unit', 'pnpm test --watch=false', inApp);
  // Playwright starts the app itself on a free port and, with CI set, never borrows a server that is already running
  const baseUrl = `http://localhost:${await freePort()}`;
  const e2e = `pnpm test:e2e --reporter=line${options['all-browsers'] ? '' : ' --project=chromium'}`;
  check(designSystem, 'e2e', e2e, {
    ...inApp,
    env: { CI: '1', PLAYWRIGHT_START_SERVER: '1', PLAYWRIGHT_TEST_BASE_URL: baseUrl },
    label: `PLAYWRIGHT_START_SERVER=1 PLAYWRIGHT_TEST_BASE_URL=${baseUrl} ${e2e}`,
  });
}

// under /tmp: outside this repository and outside any pnpm workspace a home folder may hold
const rootDir = mkdtempSync(join(process.platform === 'win32' ? tmpdir() : '/tmp', 'ng-app-template-'));
try {
  check('template', 'generated', 'node scripts/generate-app-template.mjs --check');
  for (const designSystem of designSystems) {
    await verify(designSystem, rootDir);
  }
} finally {
  if (options.keep) {
    console.log(`\nKept the apps in ${rootDir}`);
  } else {
    rmSync(rootDir, { recursive: true, force: true });
  }
}

console.log('\nResults');
for (const { designSystem, name, status, command } of results) {
  console.log(`${status} ${designSystem.padEnd(14)} ${name.padEnd(9)} ${command}`);
}
const failed = results.filter(({ status }) => status !== 'PASS');
console.log(failed.length === 0 ? '\nAll checks passed.' : `\n${failed.length} checks failed or were skipped.`);
process.exitCode = failed.length === 0 ? 0 : 1;
