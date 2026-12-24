# 配色、背景与截图样机

用于配色、装饰性 SVG 背景与产品截图展示。优先沿用项目已有的颜色变量，并在最终界面中检查文字对比度。

## 配色

<!-- resource: https://www.realtimecolors.com/ -->
### Realtime Colors
- [入口](https://www.realtimecolors.com/)：在真实页面上预览文字、背景、主色、辅助色、强调色与字体；适合在采用前判断配色效果。
- AI 用法：浏览器；把选定结果导出为 CSS 或 SCSS 并提供数值。
- 获取：工具免费。其[源码](https://github.com/juxtopposed/realtimecolors)为 CC BY-NC-ND 4.0，不要把站点代码复制进产品。

<!-- resource: https://coolors.co/ -->
### Coolors
- [入口](https://coolors.co/)：配色生成器与可搜索的配色库，另有图片取色和对比度检查；适合寻找或扩展颜色组合。
- AI 用法：浏览器；提供选定的十六进制色值。
- 获取：免费版有广告，并限制配色数量与保存数；更多颜色与高级导出需要 [Pro](https://coolors.co/pricing)。

<!-- resource: https://www.radix-ui.com/colors -->
### Radix Colors
- [入口](https://www.radix-ui.com/colors)：12 级色阶，每一级对应背景、边框、实色填充或文字等用途；另有[自定义配色生成器](https://www.radix-ui.com/colors/custom)。
- AI 用法：阅读[色阶说明](https://www.radix-ui.com/colors/docs/palette-composition/scales)，从[源码](https://github.com/radix-ui/colors)取色值。
- 获取：免费，MIT，无须登录。

<!-- resource: https://uicolors.app/ -->
### UI Colors
- [入口](https://uicolors.app/)：由一个品牌色生成 Tailwind 50–950 色阶，并在组件上预览。
- AI 用法：浏览器操作后提供导出的数值；[API](https://uicolors.app/api) 需要付费订阅。
- 获取：基础生成免费；更多颜色角色、HSL/OKLCH/RGB 导出与保存配色需要 [Pro](https://uicolors.app/upgrade)。

## 背景与 SVG 图形

<!-- resource: https://fffuel.co/ -->
### fffuel
- [入口](https://fffuel.co/)：在浏览器中生成 SVG 渐变、噪点、波浪、色块、图案与纹理；适合首屏背景与区块分隔。
- AI 用法：[llms.txt](https://fffuel.co/llms.txt) 列出全部工具及代理的操作方式；导出 SVG 供项目使用。
- 获取：无须登录；[可商用，无须署名](https://fffuel.co/license/)，但不得再分发图片本身。

<!-- resource: https://heropatterns.com/ -->
### Hero Patterns
- [入口](https://heropatterns.com/)：可平铺的 SVG 背景图案，颜色与透明度可调，导出为 CSS 或 SVG。
- AI 用法：浏览器；复制所选图案生成的 CSS。
- 获取：免费，无须登录；CC BY 4.0，须署名。

## 截图样机

使用真实产品截图，并去除其中的个人数据。

<!-- resource: https://shots.so/ -->
### Shots
- [入口](https://shots.so/)：把截图放进手机、笔记本或浏览器外框，配背景与版式，含 App Store 尺寸和动态版本。
- AI 用法：浏览器；提供截图、目标尺寸与背景色。
- 获取：图片导出免费且无水印；视频导出需要付费套餐。

<!-- resource: https://pika.style/ -->
### Pika
- [入口](https://pika.style/)：为截图添加背景、外框、阴影与标注，另有代码图、Open Graph 图与应用商店图模板。
- AI 用法：浏览器；[llms.txt](https://pika.style/llms.txt) 列出各模板。需要 API 或 MCP 生成时，官方指向另一款产品 Orshot。
- 获取：免费导出带小水印；去水印、4K 与 SVG 导出需要 [Pro](https://pika.style/pricing)。
