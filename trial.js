const puppeteer = require('puppeteer');

(async () => {
  // Launch a headless browser instance
  const browser = await puppeteer.launch({ headless: true });
  const page = await browser.newPage();

  // Go to the target website
  await page.goto('https://www.drdo.gov.in/drdo/');

  // Wait for a specific element to load
  await page.waitForSelector('h1'); 

  // Extract the data (e.g., the page title)
  const data = await page.evaluate(() => {
    const title = document.querySelector('h1').innerText;
    return title;
  });

  console.log(data);  // Output the scraped data

  await browser.close();  // Close the browser
})();