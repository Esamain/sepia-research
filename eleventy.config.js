// Eleventy config for Sepia Research site (static, zero-JS, local-first)
module.exports = function (eleventyConfig) {
  eleventyConfig.addPassthroughCopy("src/assets", { filter: (p) => !p.includes(".DS_Store") });
  eleventyConfig.addPassthroughCopy("src/robots.txt");
  eleventyConfig.addPassthroughCopy("src/sitemap.xml");
  return {
    dir: { input: "src", output: "dist", includes: "_includes", layouts: "_includes/layouts" },
    markdownTemplateEngine: "njk",
    htmlTemplateEngine: "njk",
    passthroughFileCopy: true,
  };
};
