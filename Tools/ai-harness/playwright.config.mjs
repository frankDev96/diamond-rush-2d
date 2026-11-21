import { defineConfig } from '@playwright/test';

const width = Number(process.env.AI_HARNESS_WIDTH || 1024);
const height = Number(process.env.AI_HARNESS_HEIGHT || 571);

export default defineConfig({
  testDir: './tests',
  fullyParallel: false,
  workers: 1,
  retries: 0,
  forbidOnly: true,
  timeout: 180_000,
  reporter: [
    ['list'],
    ['html', { outputFolder: process.env.AI_HARNESS_REPORT_DIR || 'playwright-report', open: 'never' }],
  ],
  outputDir: process.env.AI_HARNESS_TEST_RESULTS || 'test-results',
  use: {
    baseURL: process.env.AI_HARNESS_BASE_URL || 'http://127.0.0.1:4179',
    browserName: 'chromium',
    viewport: { width, height },
    deviceScaleFactor: 1,
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
    launchOptions: {
      args: ['--enable-webgl', '--ignore-gpu-blocklist', '--use-gl=angle', '--use-angle=swiftshader'],
    },
  },
});
