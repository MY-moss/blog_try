import { defineConfig } from 'vitepress';

const base = '/blog_try/';
const sections = [
  { text: '随笔', items: [
    { text: '排版测试', link: '/txt/essay/txt1' },
    { text: '随笔 02（留档）', link: '/txt/essay/txt2' },
  ] },
  { text: '技术笔记', items: [
    { text: '技术笔记 01（留档）', link: '/txt/tech/txt1' },
    { text: '技术笔记 02（留档）', link: '/txt/tech/txt2' },
  ] },
  { text: '比赛与练习', items: [
    { text: '比赛 01（留档）', link: '/txt/match/CTF/txt1' },
    { text: '比赛 02（留档）', link: '/txt/match/CTF/txt2' },
    { text: '练习 01（留档）', link: '/txt/match/practice/txt1' },
    { text: '练习 02（留档）', link: '/txt/match/practice/txt2' },
  ] },
];
const examples = [
  { text: 'Markdown 示例', link: '/markdown-examples' },
  { text: 'Runtime API 示例', link: '/api-examples' },
];

export default defineConfig({
  base,
  lang: 'zh-CN',
  head: [['link', { rel: 'icon', href: base + 'assets/logo2.jpg' }]],
  title: 'moyangspace',
  description: '墨阳的空间：个人随笔、技术笔记与 VitePress 排版实验。',
  // VitePress hydrates the error route on the client. Keep a way home without JS.
  transformHtml(html, _file, { page }) {
    if (page !== '404.md') return html;
    return html.replace('</body>', `<noscript><main><h1>页面不存在</h1><a href="${base}">返回首页</a></main></noscript></body>`);
  },
  themeConfig: {
    notFound: { title: '页面不存在', quote: '这个地址没有对应的页面。', linkText: '返回首页', linkLabel: '返回首页' },
    logo: { src: '/assets/logo5.png', alt: '墨阳的空间' },
    outlineTitle: '文章目录',
    outline: [2, 6],
    nav: [
      { text: '首页', link: '/' },
      { text: '文章目录', link: '/txt/menu' },
      { text: '示例', items: examples },
    ],
    sidebar: { '/txt/': sections },

    socialLinks: [
      { icon: 'github', link: 'https://github.com/MY-moss' }  //用于实现右上角的自己账号的转跳
    ],

    footer:{
      message:"时间赐我青春与死亡，尽管我带着镣铐，依然可以像大海一样歌唱",
       copyright:"2025 @ MoYang",    //页脚,用于写备案等一些东西了
    },

    // 设置搜索框的样式
    search: {
      provider: "local",
        options: {
          translations: {
            button: {
              buttonText: "搜索文档",
              buttonAriaLabel: "搜索文档",
            },
            modal: {
              noResultsText: "无法找到相关结果",
              resetButtonTitle: "清除查询条件",
              footer: {
                selectText: "选择",
                navigateText: "切换",
              },
            },
          },
        },
    },

    docFooter: {
      prev: "上一篇",
      next: "下一篇",
    },
    
  },
}) 

