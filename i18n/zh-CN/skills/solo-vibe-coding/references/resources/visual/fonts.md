# 字体与排版

按语言覆盖、字重、许可证与文件体积选择，并在目标产物中查看真实文本。

## 综合字体库

<!-- resource: https://fonts.google.com/ -->
### Google Fonts
- [字体目录](https://fonts.google.com/)：现成字体家族与字样预览，可按风格及支持的书写系统查找。
- 选择覆盖所需语言与字重的字体家族，查看真实文本，取得实际文件或嵌入方法。核对所选字体的许可证与加载成本；外观相近不代表覆盖中文字形。

<!-- resource: https://www.fontshare.com/ -->
### Fontshare
- [入口](https://www.fontshare.com/)：Indian Type Foundry 的正文与标题字体库，附搭配建议；适合寻找有特点的拉丁字体，不要假定覆盖中文。
- AI 用法：站点依赖 JavaScript；使用浏览器，再提供下载好的文件。
- 获取：可免费商用，按字体分别适用 SIL OFL 或 [ITF Free Font License](https://www.fontshare.com/licenses/itf-ffl)。后者允许自行托管，但禁止修改、子集化、转换格式和再分发，包括放进公开仓库，或在 SaaS、设计工具中作为可选字体提供给用户。

<!-- resource: https://fontsource.org/ -->
### Fontsource
- [入口](https://fontsource.org/)：打包为 npm 包的开源字体，含可变字体与按语言拆分的子集；适合在 Web 项目中自行托管字体。
- AI 用法：[llms.txt](https://fontsource.org/llms.txt) 索引文档；只读 [API](https://fontsource.org/docs/api/introduction) 返回字体信息。
- 获取：免费，无须登录；按具体字体核对许可证，多数为 SIL OFL 1.1。

## 中文字体

<!-- resource: https://github.com/notofonts/noto-cjk -->
### Noto CJK
- [官方仓库](https://github.com/notofonts/noto-cjk)：Noto Sans CJK、Noto Serif CJK 字体文件、下载指引、语言变体与发布信息。
- 按需求选择中日韩语言变体、字重与文件格式。嵌入或分发依据所选文件的许可证和版本信息，并在目标产物中检查字体体积与加载行为。

<!-- resource: https://github.com/lxgw/LxgwWenKai -->
### 霞鹜文楷
- [仓库](https://github.com/lxgw/LxgwWenKai)：由 Klee One 衍生、带手写感的中文楷体，三个字重；适合引文、注释与中等长度文本，不适合大段正文。
- AI 用法：从仓库的 Releases 取文件；README 列有轻便版、屏幕阅读版与网页字体用法。
- 获取：免费，SIL OFL 1.1，可商用；改名或修改前先看[许可证文件](https://github.com/lxgw/LxgwWenKai/blob/main/OFL.txt)中的保留名称。

<!-- resource: https://github.com/atelier-anchor/smiley-sans -->
### 得意黑 Smiley Sans
- [仓库](https://github.com/atelier-anchor/smiley-sans)：窄而斜的中文黑体，覆盖简体中文常用字、拉丁字母与假名；适合标题、海报与封面。
- AI 用法：Releases 提供 OTF、TTF 与 WOFF2 文件。
- 获取：免费，SIL OFL 1.1，可商用；修改版不得沿用保留名称。

<!-- resource: https://www.alibabafonts.com/ -->
### 阿里巴巴普惠体
- [入口](https://www.alibabafonts.com/)：阿里巴巴的无衬线字体家族，适合正文与界面，覆盖简体、繁体中文及多种其他文字；另有多款标题字体。
- AI 用法：站点依赖 JavaScript；使用浏览器，再提供下载好的文件。
- 获取：官网说明可免费商用；嵌入或再分发前，阅读所选字体对应的法律声明。
