# Overprint · 叠印（`overprint`）

第三套。米白纸上的双色叠印：窄体海报大标题、纸张肌理、小刊编排、细线雕刻的圆纹。适合出版、内容策划、活动、品牌、调研发布这类要有“印刷物”质感、节奏明快的内容。

样稿标题「下一期，读什么？」／`What should we print?`，内容是一本小刊从选题、打样、付印到读者反馈的全过程（样稿里的小刊叫 *Quire.*，是虚构的）。预览：`assets/styles/overprint/previews/`。

## 视觉

- **颜色**：米白纸 `#FFF6E8`、松绿 `#075844`、珊瑚红 `#D7644F`、芥黄 `#EDB344`，墨色 `#252922`，另有朱红 `#C54139`、浅绿、紫灰作为整页底色。两种油墨相叠处出现第三种颜色——这是本套的标志，色块可以叠印，但文字不要压在叠印区上。
- **字体**：标题和大数字用 Barlow Condensed ExtraBold（`BarlowPoster`）配未来荧黑 Glow Sans SC Condensed Heavy（`PosterHan`）；正文用 Glow Sans SC Normal Regular（`BodyHan`）；衬线数字和刊名用 Fraunces（`PressSerif`）。中英文版都内嵌中文字库。英文标题全大写。
- **页面结构**：左上一行大标题（必要时加一行小字说明），下面一块完整的内容；整页底色每页轮换（米白、松绿、芥黄、珊瑚、深墨、紫灰、浅绿），相邻页不同色。纸纹是每页最底下的一层细小墨点。

## 页面写法（与其他四套不同）

每页是一整张 SVG，所有文字都是 SVG `<text>`：

```html
<section data-lang="en" data-slide="2" hidden>
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" role="img" aria-labelledby="en-title-1">
    <desc id="en-title-1">Reader poll</desc>
    <defs>…</defs>
    …
    <g data-entrance="text"><text x="…" y="…" class="display" font-size="…">BEHIND THE SCENES WINS</text></g>
    <g data-entrance="graphic">…</g>
  </svg>
</section>
```

- `<desc>` 是这一页的标题（目录和浏览器标题用它），必须写。`data-lang` 写这一稿的语言（`en` 或 `zh`），`data-slide` 写页码，保留 `hidden`（播放器会显示当前页）。
- 文字类名：`display`（海报标题字）、`body`（正文）、`press`（衬线数字），中文自动落到对应的中文字体。字号写在 `font-size` 上（1600×900 坐标）。
- **SVG 文字不会自动换行**：每一行是一个 `<text>`（或 `<tspan>`），自己定 `x`、`y`；换了文字要检查宽度，长了就断行或调字号，别让文字超出色块或画布。
- 动效：`<g data-entrance="text">` 和 `<g data-entrance="graphic">` 依次进场；带 `data-count` 的数字 `<text>` 会从 0 滚到终值；图表组带 `data-chart-motion`（`grow-y` 自下而上、`wipe-x` 自左向右、`radial` 环形扫开）。
- 页内的 `id` 都带页前缀（如 `en0-paperInk`、`zh5-…`）。复制一页时把前缀改成新的，`url(#…)` 一起改。
- 观众在成品里点「编辑文字」后可以直接改 SVG 里的字。

## 30 页版式

| 页 | 样稿标题 | 底色 | 适合 |
|---|---|---|---|
| 1 | Cover | 米白 | 大标题加三张叠放的卡片（三个配图位） |
| 2 | Reader poll | 松绿 | 大百分比加按类别着色的单位图 |
| 3 | Issue flatplan | 米白 | 一排八个页面缩略图，分阶段标注（流程、分镜） |
| 4 | Interview notes | 芥黄 | 左侧大标题，右侧一张问答便笺 |
| 5 | Print comparison | 米黄 | 两稿并排，各带一个数字 |
| 6 | Press check | 深墨 | 三步核对时间线加一枚印章 |
| 7 | Binding | 浅绿 | 三步制作流程，每步一幅插画 |
| 8 | Print allocation | 米黄 | 按比例分配的三个色块 |
| 9 | Reader letter | 紫灰 | 一封读者来信（引语） |
| 10 | Full-size foldout | 珊瑚 | 展开的折页对照 |
| 11 | Unit cost | 米白 | 瀑布图（起点、增量、合计） |
| 12 | Publication schedule | 分栏 | 左边一个大数字，右边日程清单 |
| 13 | Four weeks of sales | 松绿 | 实际与计划两条累计折线 |
| 14 | Reprint break-even | 芥黄 | 半圆仪表加两侧关键数 |
| 15 | Reprint decision | 米白 | 两个条件 × 两种情况的决策表 |
| 16 | Two-colour registration | 米白／深墨 | 前后对照的两个圆形图加底部结论带 |
| 17 | Book mailer net | 松绿 | 展开图加引线标注 |
| 18 | Reader ballot | 珊瑚 | 一张带三个选项的投票卡 |
| 19 | Two inks, three colours | 珊瑚／松绿 | 大面积叠印色块的声明页 |
| 20 | Halftone swatch sheet | 米白 | 4×4 色样矩阵 |
| 21 | Tides proof spread | 紫灰 | 跨页样张加引线标注 |
| 22 | Reader outcomes | 米白 | 一组人分流到几个结果的流向图 |
| 23 | Time to spot the overlap | 深墨 | 点阵分布图加中位数 |
| 24 | Votes for the next edit | 米黄 | 按票数分割的色块（矩形树图） |
| 25 | New plate key | 浅绿 | 两块分版合成一张的图例 |
| 26 | Comprehension by version | 米白 | 两个版本的点对比（哑铃图） |
| 27 | Search time by version | 松绿 | 上下镜像的分组柱形 |
| 28 | Search-time box plots | 米白 | 两组箱线图加一个范围大数字 |
| 29 | Ternary reader outcomes | 珊瑚 | 三元图 |
| 30 | Print the plate key | 紫灰 | 收尾的一句话加双层环形图 |

## 配图（30 幅）

全部是同一种画法的细线圆形雕刻纹：等粗细线、一种墨色（松绿 `#075844`）、不填色，中间或旁边一个朱红圆点；每幅用不同的构成方式（花结、网格、雨点、编织球、蜂巢、徽章、大丽花、迷宫、切面、叶脉……）。全部归在一组「印纹」。一览见 `previews/artwork.webp`。

配图位只在第 1 页：三张卡片上的 `fan`、`lens`、`rosette`，默认画面是页面自带的原图（`data-original-art`），在「替换素材」里可以换成库里的任一幅，也可以恢复原图。其他页面的插画和图形都是版式的一部分。新做的页面需要配图时，可以照第 1 页的写法加 `<g data-artwork-slot="…" data-artwork-default="…">`，或者直接用库里的图（`<image href="data:image/svg+xml;base64,@@zx:b64:graphics/<文件>.svg@@" …/>`）。

## 鼠标

一枚米白、松绿和朱红叠印的小箭头，点按时在纸上留下很快消退的墨印；按钮、编辑文字和触屏时恢复系统指针。
