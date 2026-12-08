import { chromium } from 'playwright-core';
const [,, file, out, w, h] = process.argv;
const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe' });
const page = await browser.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
import { pathToFileURL } from 'url'; await page.goto(pathToFileURL(file).href); await page.waitForTimeout(1500);
await page.evaluate(() => document.fonts.ready);
await page.screenshot({ path: out, clip: { x: 0, y: 0, width: +w, height: +h } });
await browser.close();