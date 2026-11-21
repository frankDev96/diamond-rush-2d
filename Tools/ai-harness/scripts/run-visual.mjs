import fs from 'node:fs/promises';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { startWebServer } from './serve-webgl.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const harness = path.resolve(here, '..');
const root = path.resolve(harness, '../..');

function parseArgs(argv) {
  const result = {};
  for (let i = 0; i < argv.length; i++) {
    if (!argv[i].startsWith('--')) throw new Error(`Unexpected argument: ${argv[i]}`);
    const key = argv[i].slice(2);
    if (key === 'help') result.help = true;
    else {
      if (!argv[i + 1] || argv[i + 1].startsWith('--')) throw new Error(`--${key} needs a value`);
      result[key] = argv[++i];
    }
  }
  return result;
}

function run(command, args, options = {}) {
  return new Promise((resolve, reject) => {
    const child = spawn(command, args, { stdio: 'inherit', ...options });
    child.once('error', reject);
    child.once('exit', (code, signal) => resolve({ code: code ?? 1, signal }));
  });
}

function runBuffer(command, args) {
  return new Promise((resolve, reject) => {
    const child = spawn(command, args, { stdio: ['ignore', 'pipe', 'inherit'] });
    const chunks = [];
    child.stdout.on('data', chunk => chunks.push(chunk));
    child.once('error', reject);
    child.once('exit', code => resolve({ code: code ?? 1, buffer: Buffer.concat(chunks) }));
  });
}

async function findEditor(version) {
  if (process.env.UNITY_EDITOR_PATH) return process.env.UNITY_EDITOR_PATH;
  const candidates = [
    path.join('/Applications/Unity/Hub/Editor', version, 'Unity.app', 'Contents', 'MacOS', 'Unity'),
    path.join(process.env.PROGRAMFILES || 'C:\\Program Files', 'Unity', 'Hub', 'Editor', version, 'Editor', 'Unity.exe'),
    path.join('/opt/unity/editors', version, 'Editor', 'Unity'),
  ];
  for (const candidate of candidates) {
    try { await fs.access(candidate); return candidate; } catch {}
  }
  throw new Error(`Unity Editor ${version} not found. Set UNITY_EDITOR_PATH to its executable.`);
}

async function stageProject(stageRoot) {
  await fs.rm(stageRoot, { recursive: true, force: true });
  await fs.mkdir(stageRoot, { recursive: true });
  for (const name of ['Assets', 'Packages', 'ProjectSettings']) {
    await fs.cp(path.join(root, name), path.join(stageRoot, name), {
      recursive: true,
      filter: source => !['.DS_Store', 'Thumbs.db'].includes(path.basename(source)),
    });
  }
}

async function writeReport(file, report) {
  await fs.writeFile(file, `${JSON.stringify(report, null, 2)}\n`);
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help || !args.screen) {
    console.log('Usage: npm run visual -- --screen <id> [--reference <path>] [--adb-serial <serial>]');
    process.exitCode = args.help ? 0 : 2;
    return;
  }

  const specPath = path.join(harness, 'design', 'specs', `${args.screen}.json`);
  const spec = JSON.parse(await fs.readFile(specPath, 'utf8'));
  if (spec.id !== args.screen) throw new Error(`Spec id ${spec.id} does not match requested id ${args.screen}`);
  if (!spec.scene?.startsWith('Assets/Scenes/') || !spec.scene.endsWith('.unity'))
    throw new Error('Screen spec scene must name an Assets/Scenes/*.unity file');
  if (!Number.isInteger(spec.viewport?.width) || !Number.isInteger(spec.viewport?.height) || spec.viewport.width < 1 || spec.viewport.height < 1)
    throw new Error('Screen spec must define positive integer viewport dimensions');

  let reference;
  const references = args.reference
    ? [path.resolve(process.cwd(), args.reference), path.resolve(root, args.reference)]
    : [path.resolve(root, spec.reference)];
  for (const candidate of references) {
    try { await fs.access(candidate); reference = candidate; break; } catch {}
  }
  if (!reference) throw new Error(`Reference is missing: ${args.reference || spec.reference}. Add the approved image; no substitute or baseline overwrite is allowed.`);
  if (!(await fs.stat(path.join(root, spec.scene))).isFile()) throw new Error(`Scene does not exist: ${spec.scene}`);

  const runId = new Date().toISOString().replaceAll(':', '').replaceAll('.', '-');
  const artifacts = path.join(harness, 'artifacts', args.screen, runId);
  const tempRoot = path.join(root, '.utmp', 'ai-harness', 'runs', args.screen, runId);
  const staged = path.join(tempRoot, 'project');
  const webBuild = path.join(tempRoot, 'webgl');
  await fs.mkdir(artifacts, { recursive: true });
  await fs.mkdir(tempRoot, { recursive: true });
  const report = {
    screen: args.screen, reference, viewport: spec.viewport, runId, artifacts,
    unity: { status: 'NOT RUN' }, playwright: { status: 'NOT RUN' },
    comparison: { status: 'NOT RUN' }, android: { status: args['adb-serial'] ? 'NOT RUN' : 'NOT REQUESTED' },
  };
  const reportPath = path.join(artifacts, 'run-report.json');
  await writeReport(reportPath, report);

  try {
    await stageProject(staged);
    const version = (await fs.readFile(path.join(root, 'ProjectSettings', 'ProjectVersion.txt'), 'utf8')).match(/m_EditorVersion:\s*(\S+)/)?.[1];
    if (!version) throw new Error('Could not read Unity editor version');
    const editor = await findEditor(version);
    const webLog = path.join(artifacts, 'unity-webgl-build.log');
    const buildArgs = (target, output, log) => [
      '-batchmode', '-nographics', '-quit', '-projectPath', staged,
      '-buildTarget', target,
      '-executeMethod', 'AiHarnessBuild.PerformBuild',
      '-aiHarnessScene', spec.scene,
      '-aiHarnessTarget', target,
      '-aiHarnessOutput', output,
      '-aiHarnessWidth', String(spec.viewport.width),
      '-aiHarnessHeight', String(spec.viewport.height),
      '-logFile', log,
    ];

    const webResult = await run(editor, buildArgs('WebGL', webBuild, webLog));
    report.unity = { status: webResult.code === 0 ? 'PASS' : 'FAIL', exitCode: webResult.code, log: webLog, output: webBuild };
    await writeReport(reportPath, report);
    if (webResult.code !== 0) throw new Error(`Unity WebGL build failed; see ${webLog}`);

    const server = await startWebServer(webBuild);
    try {
      const pwCli = path.join(harness, 'node_modules', '@playwright', 'test', 'cli.js');
      await fs.access(pwCli).catch(() => { throw new Error('Playwright is missing. Run npm ci in Tools/ai-harness.'); });
      const pwReport = path.join(artifacts, 'playwright-report');
      const pwOutput = path.join(artifacts, 'playwright-test-results');
      const environment = {
        ...process.env,
        AI_HARNESS_SCREEN: args.screen,
        AI_HARNESS_SPEC: specPath,
        AI_HARNESS_OUTPUT_DIR: artifacts,
        AI_HARNESS_BASE_URL: server.url,
        AI_HARNESS_WIDTH: String(spec.viewport.width),
        AI_HARNESS_HEIGHT: String(spec.viewport.height),
        AI_HARNESS_REPORT_DIR: pwReport,
        AI_HARNESS_TEST_RESULTS: pwOutput,
      };
      const result = await run(process.execPath, [pwCli, 'test', '--config=playwright.config.mjs'], { cwd: harness, env: environment });
      report.playwright = { status: result.code === 0 ? 'PASS' : 'FAIL', exitCode: result.code, report: pwReport, results: pwOutput };
      await writeReport(reportPath, report);
      if (result.code !== 0 || !(await fs.stat(path.join(artifacts, 'actual.png')).catch(() => null)))
        throw new Error(`Playwright capture failed; see ${pwReport}`);
    } finally {
      await new Promise(resolve => server.server.close(resolve));
    }

    const prefix = path.join(artifacts, 'comparison');
    const compare = await run(process.env.PYTHON || 'python3', [
      path.join(harness, 'tools', 'compare.py'), reference, path.join(artifacts, 'actual.png'), prefix,
      '--max-mismatch-ratio', String(spec.maxMismatchRatio ?? 0.03),
      '--pixel-threshold', String(spec.pixelThreshold ?? 24),
    ]);
    report.comparison = {
      status: compare.code === 0 ? 'PASS' : 'FAIL', exitCode: compare.code,
      metrics: `${prefix}-metrics.json`, diff: `${prefix}-diff.png`, overlay: `${prefix}-overlay.png`,
    };

    if (args['adb-serial']) {
      try {
        const apk = path.join(tempRoot, 'android', 'DiamondRush-Harness.apk');
        await fs.mkdir(path.dirname(apk), { recursive: true });
        const androidLog = path.join(artifacts, 'unity-android-build.log');
        const androidBuild = await run(editor, buildArgs('Android', apk, androidLog));
        if (androidBuild.code !== 0) throw new Error(`Android build failed; see ${androidLog}`);
        const adb = process.env.ADB || 'adb';
        const install = await run(adb, ['-s', args['adb-serial'], 'install', '-r', apk]);
        if (install.code !== 0) throw new Error(`APK install failed on ${args['adb-serial']}`);
        const launch = await run(adb, ['-s', args['adb-serial'], 'shell', 'monkey', '-p', spec.androidPackageId, '1']);
        if (launch.code !== 0) throw new Error(`App launch failed on ${args['adb-serial']}`);
        await new Promise(resolve => setTimeout(resolve, 2500));
        const capturePath = path.join(artifacts, 'android-capture.png');
        const capture = await runBuffer(adb, ['-s', args['adb-serial'], 'exec-out', 'screencap', '-p']);
        if (capture.code !== 0 || capture.buffer.length < 1024) throw new Error(`Could not capture Android screen on ${args['adb-serial']}`);
        await fs.writeFile(capturePath, capture.buffer);
        report.android = { status: 'PASS', serial: args['adb-serial'], apk, screenshot: capturePath, buildLog: androidLog };
      } catch (error) {
        report.android = { status: 'BLOCKED', serial: args['adb-serial'], reason: error.message };
      }
    }
  } catch (error) {
    report.error = error.message;
    if (report.unity.status === 'NOT RUN') report.unity.status = 'BLOCKED';
    if (report.playwright.status === 'NOT RUN') report.playwright.status = 'BLOCKED';
    if (report.comparison.status === 'NOT RUN') report.comparison.status = 'BLOCKED';
  } finally {
    await writeReport(reportPath, report);
    console.log(`Harness report: ${reportPath}`);
    console.log(`Unity ${report.unity.status}; Playwright ${report.playwright.status}; comparison ${report.comparison.status}; Android ${report.android.status}`);
    process.exitCode = report.unity.status === 'PASS' && report.playwright.status === 'PASS' && report.comparison.status === 'PASS' && (!args['adb-serial'] || report.android.status === 'PASS') ? 0 : 1;
  }
}

main().catch(error => { console.error(error.stack || error.message); process.exitCode = 1; });
