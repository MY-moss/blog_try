# 墨阳的空间 · blog_try

个人博客的 VitePress 源码。首页链接到文章目录、随笔排版测试和两份 VitePress 示例；七个原来为空的文章页标为留档，旧书签仍可使用。

## 从干净的副本运行

使用 Node.js 22（含 npm）和 Python 3.9+。在仓库根目录执行：

```sh
npm ci --no-audit --no-fund
npm run docs:dev
```

打开终端显示的本地地址，项目使用 `/blog_try/` 路径前缀。首次安装需要网络。锁文件保留依赖版本和校验值，仓库的 npm 配置让安装从 npm 官方源下载。无需密钥或其他服务。

## 构建、测试与预览

```sh
npm run verify
npm run docs:preview
```

`verify` 先重新生成页面，然后运行检查器的单元测试并扫描全部产出。Windows 如果没有 `python3` 命令，请分别执行 `npm run docs:build`、`py -3 -m unittest discover -s tests` 和 `py -3 scripts/check_site.py`。构建结果在 `docs/.vitepress/dist/`，可通过本地 HTTP 服务器在原路径前缀下预览。不要直接双击 HTML。

检查覆盖原有页面路径、生成 HTML 中的本地链接、片段和脚本/图片等资源，另查页面语言、标题、主标题和图片 alt 属性。外站可用性、动态搜索交互以及完整的无障碍合规性不在此检查范围。

## 文件位置

- `docs/index.md`：首页；`docs/txt/menu.md`：文章索引，其余内容沿用原目录。
- `docs/.vitepress/config.mjs` 和 `theme/`：导航、语言、搜索、页脚和自定义样式。
- `docs/public/assets/`：原有静态图片，构建后保留 `/blog_try/assets/` 网址。
- `scripts/check_site.py` 和 `tests/`：离线产物检查及其回归测试。
- `node_modules/`、VitePress 的 `cache/` 和 `dist/` 可重新生成，不要提交。

分支和拉取请求的验证工作流只读，不发布。原有 Pages 工作流独立管理部署。

> **NO CLAUDE · MITNC-1.0** — [License](LICENSE)
> The project’s original work is offered under the MIT + NO CLAUDE license. The exclusion targets Anthropic and its covered systems as defined in the license; independent users retain the rights it grants.
> Prior MIT grants remain valid for copies already received under those terms. Third-party and upstream materials retain their own copyright and license notices.
