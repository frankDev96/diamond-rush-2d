import fs from 'node:fs';
import path from 'node:path';
import { test, expect } from '@playwright/test';

const screen = process.env.AI_HARNESS_SCREEN;
const output = process.env.AI_HARNESS_OUTPUT_DIR;
const specPath = process.env.AI_HARNESS_SPEC;

test('Unity WebGL screen renders and captures at the requested reference size', async ({ page }) => {
  expect(screen, 'AI_HARNESS_SCREEN is required').toBeTruthy();
  expect(output, 'AI_HARNESS_OUTPUT_DIR is required').toBeTruthy();
  expect(specPath, 'AI_HARNESS_SPEC is required').toBeTruthy();
  const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
  fs.mkdirSync(output, { recursive: true });

  const browserErrors = [];
  page.on('pageerror', error => browserErrors.push(error.message));
  page.on('console', message => {
    if (message.type() === 'error') browserErrors.push(message.text());
  });

  await page.goto('/', { waitUntil: 'domcontentloaded' });
  const canvas = page.locator('#unity-canvas');
  await expect(canvas, 'Expected Unity WebGL canvas').toBeVisible();
  const loadingBar = page.locator('#unity-loading-bar');
  await expect(loadingBar, 'Expected Unity default WebGL loading indicator').toHaveCount(1);
  await expect(loadingBar).toBeHidden({ timeout: 150_000 });
  await page.waitForFunction(() => {
    const element = document.querySelector('#unity-canvas');
    return element instanceof HTMLCanvasElement && element.width > 0 && element.height > 0;
  });

  const box = await canvas.boundingBox();
  expect(box).not.toBeNull();
  expect(Math.round(box.width)).toBe(spec.viewport.width);
  expect(Math.round(box.height)).toBe(spec.viewport.height);

  const actualPath = path.join(output, 'actual.png');
  await canvas.screenshot({ path: actualPath, animations: 'disabled' });
  const size = fs.statSync(actualPath).size;
  expect(size).toBeGreaterThan(1024);

  for (const interaction of spec.interactions || []) {
    const action = interaction.action || 'click';
    const point = interaction.point;
    expect(point, `Interaction ${interaction.id} needs a measured canvas-relative point`).toBeTruthy();
    if (action === 'click') {
      await canvas.click({ position: { x: point.x, y: point.y } });
    } else if (action === 'tap') {
      await canvas.tap({ position: { x: point.x, y: point.y } });
    } else {
      throw new Error(`Unsupported interaction action ${action} (${interaction.id})`);
    }
    await page.waitForTimeout(interaction.settleMs ?? 250);
    await canvas.screenshot({
      path: path.join(output, `${interaction.id}-actual.png`),
      animations: 'disabled',
    });
  }

  fs.writeFileSync(path.join(output, 'browser-errors.json'), JSON.stringify(browserErrors, null, 2));
  expect(browserErrors, 'Unity WebGL emitted browser errors').toEqual([]);
});
