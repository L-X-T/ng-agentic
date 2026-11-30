#!/usr/bin/env node
// Regenerates the generated part of the ng-app-generator skill's app template from this repository: the guidance
// (AGENTS.md, CODING_STANDARDS.md, style-guide/, the per-agent pointer files) and the shared tool configs. It strips
// what only makes sense in this workshop and fails when a marker it expects is missing, so the template never goes
// stale silently. Running it twice changes nothing.
//
//   node scripts/generate-app-template.mjs           write the template files
//   node scripts/generate-app-template.mjs --check   write nothing, exit 1 when a file would change
import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import prettier from 'prettier';

const repoDir = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const templateDir = join(repoDir, '.agents/skills/ng-app-generator/assets/template');
const baseDir = join(templateDir, 'base');
const overlaysDir = join(templateDir, 'overlays');
const manifestFile = 'generated-files.json';
const isCheck = process.argv.includes('--check');

// placeholders that create-app.mjs fills in
const APP_NAME = 'tpl-app-name';
const PREFIX = 'tplprefix';
const DESIGN_SYSTEM_START = 'design-system:start';
const DESIGN_SYSTEM_END = 'design-system:end';

// pointer files that only refer to AGENTS.md and CODING_STANDARDS.md, taken over as they are: source → stored name
const POINTER_FILES = {
  '.clinerules': '_clinerules',
  '.cursorrules': '_cursorrules',
  '.gemini/GEMINI.md': '_gemini/GEMINI.md',
  '.github/copilot-instructions.md': '_github/copilot-instructions.md',
  '.junie/AGENTS.md': '_junie/AGENTS.md',
  '.windsurf/rules/guidelines.md': '_windsurf/rules/guidelines.md',
};
const CLAUDE_FILE = '.claude/CLAUDE.md';

// package.json: what the generated app takes over; every other dependency of this repository must be named below
const SCRIPTS = ['ng', 'prepare', 'start', 'build', 'watch', 'test', 'format', 'lint', 'test:e2e'];
const DEPENDENCIES = [
  '@angular/common',
  '@angular/compiler',
  '@angular/core',
  '@angular/forms',
  '@angular/platform-browser',
  '@angular/router',
  'rxjs',
  'tslib',
];
const DEV_DEPENDENCIES = [
  '@angular-eslint/builder',
  '@angular/build',
  '@angular/cli',
  '@angular/compiler-cli',
  '@eslint/js',
  '@playwright/test',
  '@types/node',
  'angular-eslint',
  'eslint',
  'husky',
  'jsdom',
  'lint-staged',
  'prettier',
  'typescript',
  'typescript-eslint',
  'vitest',
];
// left out on purpose: server-side rendering, the zone.js debt and the table exercise of the workshop, and what a
// design-system overlay brings itself
const LEFT_OUT = [
  '@angular/cdk',
  '@angular/platform-server',
  '@angular/ssr',
  '@ng-select/ng-select',
  '@popperjs/core',
  '@spartan-ng/brain',
  '@spartan-ng/cli',
  '@tailwindcss/postcss',
  '@types/express',
  'ag-grid-angular',
  'ag-grid-community',
  'ag-grid-enterprise',
  'express',
  'playwright-ng-schematics',
  'postcss',
  'tailwind-merge',
  'tailwindcss',
  'tw-animate-css',
  'zone.js',
];

// nothing of this may survive in a generated file
const FORBIDDEN = [
  /ng-agentic/i,
  /\blxt\b|\blxt(?=[-A-Z])/,
  /workshop/i,
  /VERIFICATION\.md/,
  /\b0\d-[A-Z-]+\.md\b/,
  /\bLabs? \d/,
  /\blabs\b/,
  /legacy[- ]table/i,
  /provideZoneChangeDetection|zone\.js polyfill/,
  /figma/i,
  /update-skills-directory/,
  /model routing/i,
  /opencode/i,
  /ag-grid/i,
  /@components\//,
  /spartan/i,
];

const problems = [];
const fail = (message) => problems.push(message);
const read = (path) => readFileSync(join(repoDir, path), 'utf8');
const escapeRegExp = (text) => text.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

// replaces a marker that must occur exactly `count` times in the source
function replace(text, source, marker, replacement, count = 1) {
  const pattern = typeof marker === 'string' ? new RegExp(escapeRegExp(marker), 'g') : marker;
  const found = text.match(pattern)?.length ?? 0;
  if (found !== count) {
    fail(`${source}: expected ${count} × ${marker}, found ${found} – adapt scripts/generate-app-template.mjs`);
  }
  return text.replace(pattern, replacement);
}

// replaces (or, with an empty replacement, removes) the one line that starts with `start`
function replaceLine(text, source, start, replacement = '') {
  const pattern = new RegExp(`^${escapeRegExp(start)}.*\\n`, 'gm');
  return replace(text, source, pattern, replacement ? `${replacement}\n` : '');
}

function take(object, key, source) {
  if (!(key in object)) {
    fail(`${source}: expected key "${key}" – adapt scripts/generate-app-template.mjs`);
  }
  return object[key];
}

function drop(object, key, source) {
  take(object, key, source);
  delete object[key];
}

function agents() {
  const source = 'AGENTS.md';
  const pointers = [CLAUDE_FILE, ...Object.keys(POINTER_FILES)].map((file) => `\`${file}\``);
  let text = read(source);
  text = replaceLine(
    text,
    source,
    '- **Harness files:**',
    `- **Harness files:** ${pointers.slice(0, -1).join(', ')} and ${pointers.at(-1)} just point here and to ` +
      '`CODING_STANDARDS.md`. Keep project rules in `CODING_STANDARDS.md`, agent permissions here and what is ' +
      'specific to one tool in its harness file.',
  );
  text = replaceLine(
    text,
    source,
    '- **Skills:**',
    '- **Skills:** agent skills live in `.agents/skills/`; the description of each `SKILL.md` says when to use it.',
  );
  // the example route of this repository does not exist in a new app
  return replace(text, source, /(http:\/\/localhost:420[01])\/register/g, '$1/', 2);
}

function codingStandards() {
  const source = 'CODING_STANDARDS.md';
  let text = read(source);
  text = replace(text, source, '../ng-agentic-worktree-<topic>', `../${APP_NAME}-worktree-<topic>`);
  text = replaceLine(text, source, '- **Zoneless exercise exception:**');
  text = replaceLine(
    text,
    source,
    '- **Full check:**',
    '- **Formatting check:** `pnpm format:check` (Prettier) fails on any unformatted file. The pull request ' +
      'workflow in `.github/workflows/ci.yml` runs it together with lint, build, unit tests and e2e.',
  );
  // create-app.mjs puts the guidance of the chosen design system between these two lines
  return replace(
    text,
    source,
    '\n## Verification\n',
    `\n<!-- ${DESIGN_SYSTEM_START} -->\n<!-- ${DESIGN_SYSTEM_END} -->\n\n## Verification\n`,
  );
}

function claude() {
  const source = CLAUDE_FILE;
  const intro = read(source).split(/^## /m)[0];
  return replace(intro, source, /\s+This file owns Claude Code model routing\s+and tool mechanics\.\s*$/, '\n');
}

function styleGuide(file) {
  const source = `style-guide/${file}`;
  const text = read(source);
  // class and selector examples carry the prefix of the app, not the one of this repository
  return /\blxt(?=[-A-Z])/.test(text) ? text.replace(/\blxt(?=[-A-Z])/g, PREFIX) : text;
}

function eslintConfig() {
  const source = 'eslint.config.js';
  let text = read(source);
  text = replace(text, source, "'**/*.json', 'labs']", "'**/*.json']");
  text = replace(text, source, "prefix: 'lxt',", `prefix: '${PREFIX}',`, 2);
  // the override for this repository's local spartan components makes room for the one of the chosen design system
  return replace(
    text,
    source,
    /  \{\n    \/\/ Local spartan-ng \(helm\) components[\s\S]*?\n  \},\n/g,
    `  // ${DESIGN_SYSTEM_START}\n  // ${DESIGN_SYSTEM_END}\n`,
  );
}

// create-app.mjs puts what the chosen design system needs ignored between the two lines at the end
function gitIgnore() {
  return `${read('.gitignore')}\n# ${DESIGN_SYSTEM_START}\n# ${DESIGN_SYSTEM_END}\n`;
}

function prettierIgnore() {
  const source = '.prettierignore';
  let text = read(source);
  text = replace(text, source, '/labs\n', '');
  text = replace(
    text,
    source,
    '\n# Managed by JetBrains Junie; it rewrites this with its own JSON style\n/.junie/mcp/mcp.json\n',
    '',
  );
  return replace(
    text,
    source,
    '\n# Generated by scripts/verification-layer/build.py; formatting it would be undone by the next build\n/scripts/verification-layer/verification-layer.html\n',
    '',
  );
}

function tsconfig() {
  const source = 'tsconfig.json';
  return replace(read(source), source, /,\n {4}"paths": \{[^}]*\}/g, '');
}

function pick(names, from, source) {
  return Object.fromEntries(names.map((name) => [name, take(from, name, source)]));
}

function packageJson() {
  const source = 'package.json';
  const repo = JSON.parse(read(source));
  const known = new Set([...DEPENDENCIES, ...DEV_DEPENDENCIES, ...LEFT_OUT]);
  for (const name of Object.keys({ ...repo.dependencies, ...repo.devDependencies })) {
    if (!known.has(name)) {
      fail(`${source}: dependency "${name}" is neither taken over nor left out – decide in generate-app-template.mjs`);
    }
  }
  const scripts = pick(SCRIPTS, repo.scripts, `${source}#scripts`);
  return {
    name: APP_NAME,
    version: '0.0.0',
    private: true,
    scripts: { ...scripts, 'format:check': 'prettier --check .' },
    'lint-staged': take(repo, 'lint-staged', source),
    packageManager: take(repo, 'packageManager', source),
    dependencies: pick(DEPENDENCIES, repo.dependencies, `${source}#dependencies`),
    devDependencies: pick(DEV_DEPENDENCIES, repo.devDependencies, `${source}#devDependencies`),
  };
}

function angularJson() {
  const source = 'angular.json';
  const workspace = JSON.parse(read(source));
  const repoName = JSON.parse(read('package.json')).name;
  const project = take(workspace.projects, repoName, `${source}#projects`);
  const { architect } = project;
  const options = take(architect.build, 'options', `${source}#build`);
  // client-side rendering and zoneless: no server entry, no zone.js polyfill
  for (const key of ['polyfills', 'server', 'outputMode', 'security', 'ssr']) {
    drop(options, key, `${source}#build.options`);
  }
  // the overlay of the chosen design system may replace this list
  options.styles = ['src/styles.scss'];
  for (const configuration of Object.values(take(architect.serve, 'configurations', `${source}#serve`))) {
    configuration.buildTarget = configuration.buildTarget.replace(`${repoName}:`, `${APP_NAME}:`);
  }
  // e2e runs through `pnpm test:e2e`, without the schematics package
  drop(architect, 'e2e', `${source}#architect`);
  take(architect, 'lint', `${source}#architect`);
  take(architect, 'test', `${source}#architect`);
  project.prefix = PREFIX;
  workspace.cli = { ...workspace.cli, schematicCollections: ['angular-eslint'], analytics: false };
  workspace.projects = { [APP_NAME]: project };
  return workspace;
}

// versions an overlay shares with this repository follow this repository
function syncedOverlay(file) {
  const repo = JSON.parse(read('package.json'));
  const overlay = JSON.parse(readFileSync(file, 'utf8'));
  for (const group of ['dependencies', 'devDependencies']) {
    for (const name of Object.keys(overlay[group] ?? {})) {
      overlay[group][name] = repo.dependencies[name] ?? repo.devDependencies[name] ?? overlay[group][name];
    }
  }
  return overlay;
}

const json = (value) => `${JSON.stringify(value, null, 2)}\n`;

function generatedFiles() {
  const files = {
    '_AGENTS.md': agents(),
    'CODING_STANDARDS.md': codingStandards(),
    '_claude/CLAUDE.md': claude(),
    _editorconfig: read('.editorconfig'),
    '_eslint.config.js': eslintConfig(),
    _gitignore: gitIgnore(),
    '_husky/pre-commit': read('.husky/pre-commit'),
    '_prettier.config.js': read('prettier.config.js'),
    _prettierignore: prettierIgnore(),
    'angular.json': json(angularJson()),
    'e2e/tsconfig.json': read('e2e/tsconfig.json'),
    'package.json': json(packageJson()),
    'playwright.config.ts': read('playwright.config.ts'),
    'tsconfig.app.json': read('tsconfig.app.json'),
    'tsconfig.json': tsconfig(),
    'tsconfig.spec.json': read('tsconfig.spec.json'),
  };
  for (const [source, stored] of Object.entries(POINTER_FILES)) {
    files[stored] = read(source);
  }
  for (const file of readdirSync(join(repoDir, 'style-guide')).sort()) {
    files[`style-guide/${file}`] = styleGuide(file);
  }
  return files;
}

// formats like `pnpm format` would, so a generated file never shows up as formatting drift
async function formatted(path, text) {
  const { inferredParser } = await prettier.getFileInfo(path);
  if (!inferredParser) {
    return text;
  }
  return prettier.format(text, { ...(await prettier.resolveConfig(path)), filepath: path });
}

function checkForbidden(path, text) {
  for (const pattern of FORBIDDEN) {
    const match = text.match(pattern);
    if (match) {
      fail(`${path}: still contains "${match[0]}" – add a transformation to scripts/generate-app-template.mjs`);
    }
  }
}

const changes = [];
async function write(path, text) {
  const content = await formatted(path, text);
  const current = existsSync(path) ? readFileSync(path, 'utf8') : undefined;
  if (current === content) {
    return;
  }
  changes.push(path.slice(repoDir.length + 1));
  if (!isCheck) {
    mkdirSync(dirname(path), { recursive: true });
    writeFileSync(path, content);
  }
}

const files = generatedFiles();
for (const [file, text] of Object.entries(files)) {
  checkForbidden(file, text);
}
if (problems.length > 0) {
  console.error(`generate-app-template: nothing written\n${problems.map((problem) => `- ${problem}`).join('\n')}`);
  process.exit(1);
}

// a file of an earlier run that is no longer generated goes away
const manifestPath = join(templateDir, manifestFile);
const previous = existsSync(manifestPath) ? JSON.parse(readFileSync(manifestPath, 'utf8')) : [];
for (const file of previous.filter((name) => !(name in files))) {
  changes.push(`${join(baseDir, file).slice(repoDir.length + 1)} (removed)`);
  if (!isCheck) {
    rmSync(join(baseDir, file), { force: true });
  }
}
for (const [file, text] of Object.entries(files)) {
  await write(join(baseDir, file), text);
}
await write(manifestPath, json(Object.keys(files).sort()));
if (existsSync(overlaysDir)) {
  for (const overlay of readdirSync(overlaysDir).sort()) {
    const file = join(overlaysDir, overlay, 'overlay.json');
    if (existsSync(file)) {
      await write(file, json(syncedOverlay(file)));
    }
  }
}

if (changes.length === 0) {
  console.log('generate-app-template: the template is up to date');
} else if (isCheck) {
  console.error(`generate-app-template: out of date, run it without --check\n${changes.join('\n')}`);
  process.exit(1);
} else {
  console.log(`generate-app-template: wrote\n${changes.join('\n')}`);
}
