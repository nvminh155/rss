import puppeteer from "puppeteer";

async function getPosts(page, count = 5) {
  let posts = [];

  while (posts.length < count) {
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await new Promise(resolve => setTimeout(resolve, 2000));

    posts = await page.evaluate(() => {
      const results = [];
      const postContainers = document.querySelectorAll("div.story_body_container");

      postContainers.forEach((el) => {
        const text = el.innerText.trim();
        if (!text) return;

        const linkEl = el.querySelector("a[href*='/story.php']");
        const link = linkEl ? linkEl.href : document.location.href;

        const imgEl = el.querySelector("img");
        const imgSrc = imgEl ? imgEl.src : null;

        results.push({
          title: text.slice(0, 50) + "...",
          link,
          pubDate: new Date().toUTCString(),
          description: text,
          image: imgSrc,
        });
      });

      return results;
    });

    console.log("Đã lấy được:", posts.length, "bài");
  }

  return posts.slice(0, count);
}

async function crawlPageToRSS(pageUrl, limit = 5) {
  const browser = await puppeteer.launch({ headless: true });
  const page = await browser.newPage();

  await page.goto(pageUrl, {
    waitUntil: "networkidle2",
    timeout: 60000,
  });

  const posts = await getPosts(page, limit);

  await browser.close();

  const rssItems = posts
    .map(
      (p) => `
    <item>
      <title><![CDATA[${p.title}]]></title>
      <link>${p.link}</link>
      <pubDate>${p.pubDate}</pubDate>
      <description><![CDATA[
        <p>${p.description}</p>
        ${p.image ? `<img src="${p.image}" />` : ""}
      ]]></description>
    </item>`
    )
    .join("\n");

  const rss = `<?xml version="1.0" encoding="UTF-8"?>
  <rss version="2.0">
    <channel>
      <title>Custom Facebook RSS</title>
      <link>${pageUrl}</link>
      <description>Bài viết mới từ fanpage</description>
      ${rssItems}
    </channel>
  </rss>`;

  return rss;
}

// 👉 Test
crawlPageToRSS("https://m.facebook.com/tuoitredhthudaumot", 5)
  .then((rss) => console.log(rss))
  .catch((err) => console.error("Error:", err));
