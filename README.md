<p align="center">
  <img src="docs/logo.png" width="120" height="120" alt="AI 娘设定图集 · Qwen 娘 Q 版 Logo" />
</p>

<h1 align="center">AI 娘设定图集</h1>

<p align="center">
  把 AI 娘立绘拆解补全为横版完整设定板。一张图上看全角色的三视图、表情、服装和道具细节。
</p>

<p align="center">
  <a href="https://github.com/lmy414/ai-chan-sheets/stargazers"><img src="https://img.shields.io/github/stars/lmy414/ai-chan-sheets?style=flat&color=5b45e0" alt="GitHub Stars" /></a>
  <a href="#角色图鉴"><img src="https://img.shields.io/badge/条目-19_个_%C2%B7_23_套设定板-5b45e0?style=flat" alt="19 个条目 · 23 套设定板" /></a>
  <a href="#素材与制作"><img src="https://img.shields.io/badge/拼板规范-1%3A1_原生像素-4f46e5?style=flat" alt="1:1 原生像素" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-555555?style=flat" alt="CC BY-NC-SA 4.0" /></a>
  <a href="https://蓝色大肥鱼.com"><img src="https://img.shields.io/badge/站点-蓝色大肥鱼.com-2563eb?style=flat" alt="蓝色大肥鱼.com" /></a>
</p>

<p align="center">
  <strong>简体中文</strong> · <a href="README.en.md">English</a>
</p>

<blockquote>
  <p><strong>赞助合作 · Infistar 无限星河AI</strong> · <a href="https://www.infistar.cc/register?aff=MIRROR7EMAOSTUDI&amp;ref_source=link">注册领 ¥5</a></p>
  <details>
    <summary>查看横幅和介绍</summary>
    <p><a href="https://www.infistar.cc/register?aff=MIRROR7EMAOSTUDI&amp;ref_source=link"><img src="https://xn--pssy23gqgbz2d718b.com/sponsors/infistar-zh-2x1-single.png" width="360" alt="Infistar 无限星河AI 赞助横幅"></a></p>
    <p>Claude、GPT、Gemini、Grok、DeepSeek 等全家桶，一个 Key 接入主流大模型。</p>
    <ul>
      <li><strong>优惠费率接入：</strong>同样的主流模型，按实际用量计费更省心</li>
      <li><strong>官方直连渠道：</strong>支持模型能力验真，使用稳定放心</li>
      <li><strong>上千线路安全冗余自动切换：</strong>一条线出问题马上换下一条，不再总是报错</li>
      <li><strong>200+ 个模型、16 个品牌：</strong>文本、图片、视频一个 Key 全搞定</li>
      <li>100+ 顶级开源项目都在推荐，最高 10 万+ star</li>
      <li>AI 娘化设定图补全与二创生图工作流跑起来，不再心疼模型额度</li>
    </ul>
    <p>通过<a href="https://www.infistar.cc/register?aff=MIRROR7EMAOSTUDI&amp;ref_source=link">专属链接</a>注册直接送 ¥5</p>
  </details>
</blockquote>

---

![AI 娘设定图集封面：展示 DeepSeek 娘、通义千问娘、Gemini 娘和 Claude 娘横版完整设定板](docs/cover.webp)

本仓库将 AI 娘原始立绘整理、推定补全并拼接为统一的横版设定板，同时保留分区查看图、1:1 原像素切片、制作清单与核验脚本。

[核心规格](#核心规格) · [角色图鉴](#角色图鉴) · [素材与制作](#素材与制作) · [Star 曲线](#star-曲线) · [参与与贡献](#参与与贡献) · [文档与脚本](#文档与脚本) · [出处与授权](#出处与授权)

## 核心规格

| 项 | 说明 |
| --- | --- |
| 收录规模 | 共 19 个角色条目、23 套完整设定板（含第 08 条 MiniMax 娘 3 套形态、第 12 条 2 套、第 19 条 Muse 娘 2 套形态），另含第 09 条 Grok 娘腿环露肤变体。 |
| 素材结构 | 每套设定板固定包含 22 张独立素材：3 张三视图、8 张表情、4 件服装和 7 项道具饰品。 |
| 像素保真 | 所有素材按原生像素 1:1 拼入横版母版，不缩放、不裁切。单板宽度为 10,596 px～16,152 px；新增形态采用新版 `compact` 紧致网格（11,300 × 7,090 px，素材填充率 70.7%），大幅压缩大片留白。 |
| 独立核验 | 拼板后原地回裁校验，并由 `scripts/verify_board.py` 从磁盘重算尺寸、哈希、重叠与越界情况。 |
| 交付内容 | 每套提供浏览预览、4 张分区查看图和 4 张 1:1 原像素切片。第 13～19 条、第 08/19 条新增形态及第 09 条修正另附独立素材，可用脚本重建母版。 |
| 版权边界 | 本仓库收录非商业二次创作，补全部分采用 CC BY-NC-SA 4.0 许可。原始立绘与角色形象权利归原作者所有。 |

## 角色图鉴

收录 19 个条目、23 套设定板。点击缩略图查看浏览大图，点击角色名进入目录获取分区查看图、原像素切片和制作记录。

<table width="100%">
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/01_智谱GLM娘_阔耳狐娘/完整设定图_浏览预览.jpg"><img src="docs/previews/01.webp" alt="智谱 GLM 娘（阔耳狐娘）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/01_智谱GLM娘_阔耳狐娘/">智谱 GLM 娘</a></strong><br>
<sub>01 · 阔耳狐娘</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/02_GPT娘_白龙娘/完整设定图_浏览预览.jpg"><img src="docs/previews/02.webp" alt="GPT 娘（白龙娘）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/02_GPT娘_白龙娘/">GPT 娘</a></strong><br>
<sub>02 · 白龙娘</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/03_DeepSeek娘_鲸鱼娘/完整设定图_浏览预览.jpg"><img src="docs/previews/03.webp" alt="DeepSeek 娘（鲸鱼娘）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/03_DeepSeek娘_鲸鱼娘/">DeepSeek 娘</a></strong><br>
<sub>03 · 鲸鱼娘</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/04_文心一言娘/完整设定图_浏览预览.jpg"><img src="docs/previews/04.webp" alt="文心一言娘（蓝发轮椅少女）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/04_文心一言娘/">文心一言娘</a></strong><br>
<sub>04 · 蓝发轮椅少女</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/05_通义千问娘_Qwen/完整设定图_浏览预览.jpg"><img src="docs/previews/05.webp" alt="通义千问娘（Qwen）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/05_通义千问娘_Qwen/">通义千问娘</a></strong><br>
<sub>05 · Qwen</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/06_Kimi娘_Moonshot/完整设定图_浏览预览.jpg"><img src="docs/previews/06.webp" alt="Kimi 娘（Moonshot）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/06_Kimi娘_Moonshot/">Kimi 娘</a></strong><br>
<sub>06 · Moonshot</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/07_豆包Seed娘/完整设定图_浏览预览.jpg"><img src="docs/previews/07.webp" alt="豆包 Seed 娘（紫发高马尾）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/07_豆包Seed娘/">豆包 Seed 娘</a></strong><br>
<sub>07 · 紫发高马尾</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/08_MiniMax娘_海螺AI/完整设定图_浏览预览.jpg"><img src="docs/previews/08.webp" alt="MiniMax 娘（海螺 AI · 记者形态）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/08_MiniMax娘_海螺AI/">MiniMax 娘</a></strong><br>
<sub>08 · 海螺 AI · 记者形态 · <a href="设定图/08_MiniMax娘_海螺AI/科幻导播形态/">科幻导播形态</a> · <a href="设定图/08_MiniMax娘_海螺AI/章鱼风衣形态/">章鱼风衣形态</a></sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/08_MiniMax娘_海螺AI/科幻导播形态/完整设定图_浏览预览.jpg"><img src="docs/previews/08b.webp" alt="MiniMax 娘（科幻导播形态 · @甶丶）的紧致横版设定板" width="100%"></a><br>
<strong><a href="设定图/08_MiniMax娘_海螺AI/科幻导播形态/">MiniMax 娘 · 科幻导播形态</a></strong><br>
<sub>08B · @甶丶 · 紧致版 · 含独立素材</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/08_MiniMax娘_海螺AI/章鱼风衣形态/完整设定图_浏览预览.jpg"><img src="docs/previews/08c.webp" alt="MiniMax 娘（章鱼风衣形态）的紧致横版设定板" width="100%"></a><br>
<strong><a href="设定图/08_MiniMax娘_海螺AI/章鱼风衣形态/">MiniMax 娘 · 章鱼风衣形态</a></strong><br>
<sub>08C · 章鱼风衣 · 紧致版 · 含独立素材</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/09_Grok娘_xAI/完整设定图_浏览预览.jpg"><img src="docs/previews/09.webp" alt="Grok 娘（金发吸血鬼）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/09_Grok娘_xAI/">Grok 娘</a></strong><br>
<sub>09 · 金发吸血鬼 · <a href="设定图/09_Grok娘_xAI/腿环露肤版/">腿环露肤版</a></sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/10_Gemini娘/完整设定图_浏览预览.jpg"><img src="docs/previews/10.webp" alt="Gemini 娘（四角星猫耳）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/10_Gemini娘/">Gemini 娘</a></strong><br>
<sub>10 · 四角星猫耳</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/11_Claude娘_Anthropic/完整设定图_浏览预览.jpg"><img src="docs/previews/11.webp" alt="Claude 娘（橘发与菊花纹）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/11_Claude娘_Anthropic/">Claude 娘</a></strong><br>
<sub>11 · 橘发与菊花纹</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/12_DeepSeek娘_Q版冬装/冬装小肥鱼/完整设定图_浏览预览.jpg"><img src="docs/previews/12a.webp" alt="DeepSeek 娘（Q 版冬装 · 冬装小肥鱼）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/12_DeepSeek娘_Q版冬装/冬装小肥鱼/">DeepSeek 娘</a></strong><br>
<sub>12A · Q 版冬装 · 冬装小肥鱼</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/12_DeepSeek娘_Q版冬装/冬装小肥鱼2/完整设定图_浏览预览.jpg"><img src="docs/previews/12b.webp" alt="DeepSeek 娘（Q 版冬装 · 冬装小肥鱼 2）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/12_DeepSeek娘_Q版冬装/冬装小肥鱼2/">DeepSeek 娘</a></strong><br>
<sub>12B · Q 版冬装 · 冬装小肥鱼 2</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/13_GPT娘_Q版白紫龙娘/完整设定图_浏览预览.jpg"><img src="docs/previews/13.webp" alt="GPT 娘（Q 版白紫龙娘）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/13_GPT娘_Q版白紫龙娘/">GPT 娘</a></strong><br>
<sub>13 · Q 版白紫龙娘 · 含独立素材</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/14_DeepSeek娘_Claude工牌工作服/完整设定图_浏览预览.jpg"><img src="docs/previews/14.webp" alt="DeepSeek 娘（Claude 工牌工作服）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/14_DeepSeek娘_Claude工牌工作服/">DeepSeek 娘</a></strong><br>
<sub>14 · Claude 工牌工作服 · 含独立素材</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/15_MiMo兔娘_甶丶_机能外套/完整设定图_浏览预览.jpg"><img src="docs/previews/15.webp" alt="MiMo 兔娘（机能外套 · @甶丶）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/15_MiMo兔娘_甶丶_机能外套/">MiMo 兔娘</a></strong><br>
<sub>15 · 机能外套 · @甶丶 · 含独立素材</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/16_MiMo兔娘_Immyxxr_女仆装/完整设定图_浏览预览.jpg"><img src="docs/previews/16.webp" alt="MiMo 兔娘（女仆装 · @Immyxxr）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/16_MiMo兔娘_Immyxxr_女仆装/">MiMo 兔娘</a></strong><br>
<sub>16 · 女仆装 · @Immyxxr · 含独立素材</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/17_LongCat娘_美团龙猫_现代外套/完整设定图_浏览预览.jpg"><img src="docs/previews/17.webp" alt="LongCat 娘（现代外套 · @甶丶）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/17_LongCat娘_美团龙猫_现代外套/">LongCat 娘</a></strong><br>
<sub>17 · 现代外套 · @甶丶 · 含独立素材</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/18_Mistral娘_法棍猫猫/完整设定图_浏览预览.jpg"><img src="docs/previews/18.webp" alt="Mistral 娘（法棍猫猫）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/18_Mistral娘_法棍猫猫/">Mistral 娘</a></strong><br>
<sub>18 · 法棍猫猫 · 含独立素材</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/19_Muse娘_Meta_AI/完整设定图_浏览预览.jpg"><img src="docs/previews/19.webp" alt="Muse 娘（Meta AI · 机能外套形态）的横版设定图" width="100%"></a><br>
<strong><a href="设定图/19_Muse娘_Meta_AI/">Muse 娘</a></strong><br>
<sub>19 · Meta AI · 含独立素材 · <a href="设定图/19_Muse娘_Meta_AI/雪鸮居家形态/">雪鸮居家形态</a></sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/19_Muse娘_Meta_AI/雪鸮居家形态/完整设定图_浏览预览.jpg"><img src="docs/previews/19b.webp" alt="Muse 娘（Meta AI · 雪鸮居家形态）的紧致横版设定板" width="100%"></a><br>
<strong><a href="设定图/19_Muse娘_Meta_AI/雪鸮居家形态/">Muse 娘 · 雪鸮居家形态</a></strong><br>
<sub>19B · 雪鸮居家 · 紧致版 · 含独立素材</sub>
</td>
<td width="50%"></td>
</tr>
</table>

## 素材与制作

以通义千问娘为例：原图只有正面，侧面和背面由图像模型根据可见结构推定。有现成三视图的条目会分别参考原图对应视角。新表情、隐藏面和不可见结构属于补全推定。

![通义千问娘制作流程：从原始立绘拆解为四个分区，再按 1:1 原生像素拼接为横版完整设定板](docs/workflow-qwen.webp)

[Qwen 原始立绘](参考原图/05_通义千问娘_Qwen/原图_立绘_全身.jpg) · [四个分区的查看图](设定图/05_通义千问娘_Qwen/便于查看/) · [原像素切片](设定图/05_通义千问娘_Qwen/原图切片/)

每套设定板包含 22 张素材：3 张三视图、8 张表情、4 件服装和 7 项道具与饰品。仓库保留浏览预览、分区查看图和 4 张原像素切片；全尺寸母版留在本地制作工程中。第 13～19 条另附独立素材，安装 Pillow 后可直接用仓库脚本重建和核验母版：

```bash
pip install Pillow
python scripts/compose_landscape.py "设定图/13_GPT娘_Q版白紫龙娘"
python scripts/verify_board.py "设定图/13_GPT娘_Q版白紫龙娘"
python scripts/make_viewable.py "设定图/13_GPT娘_Q版白紫龙娘"
python scripts/make_native_slices.py "设定图/13_GPT娘_Q版白紫龙娘"
```

<details>
<summary>展开查看全部 19 个条目的设定板规格</summary>

| 编号 | 角色 | 对应品牌 | 素材 | 横版母版尺寸（像素） | 宽高比 | 独立素材 |
| --- | --- | --- | ---: | --- | --- | --- |
| 01 | [智谱 GLM 娘（阔耳狐娘）](设定图/01_智谱GLM娘_阔耳狐娘/) | 智谱 / GLM | 22 | 13,366 × 7,572 | 1.77 : 1 | 仅本地工程 |
| 02 | [GPT 娘（白龙娘）](设定图/02_GPT娘_白龙娘/) | OpenAI | 22 | 14,388 × 8,152 | 1.77 : 1 | 仅本地工程 |
| 03 | [DeepSeek 娘（鲸鱼娘）](设定图/03_DeepSeek娘_鲸鱼娘/) | DeepSeek | 22 | 11,700 × 8,008 | 1.46 : 1 | 仅本地工程 |
| 04 | [文心一言娘（蓝发轮椅少女）](设定图/04_文心一言娘/) | 百度 | 22 | 11,700 × 7,956 | 1.47 : 1 | 仅本地工程 |
| 05 | [通义千问娘 Qwen](设定图/05_通义千问娘_Qwen/) | 阿里 | 22 | 15,536 × 7,954 | 1.95 : 1 | 仅本地工程 |
| 06 | [Kimi 娘](设定图/06_Kimi娘_Moonshot/) | 月之暗面 Moonshot | 22 | 14,829 × 7,655 | 1.94 : 1 | 仅本地工程 |
| 07 | [豆包 Seed 娘（紫发高马尾）](设定图/07_豆包Seed娘/) | 字节跳动 | 22 | 11,556 × 7,956 | 1.45 : 1 | 仅本地工程 |
| 08 | [MiniMax 娘（海螺 AI · 3 套形态）](设定图/08_MiniMax娘_海螺AI/) | MiniMax | 66（3 套 × 22） | 12,652 × 7,935 / 11,300 × 7,090（[科幻导播](设定图/08_MiniMax娘_海螺AI/科幻导播形态/) · [章鱼风衣](设定图/08_MiniMax娘_海螺AI/章鱼风衣形态/)） | 1.59 : 1 | 新增 2 套形态已收录 |
| 09 | [Grok 娘（金发吸血鬼）](设定图/09_Grok娘_xAI/) | xAI | 22 | 14,619 × 7,953 | 1.84 : 1 | 含修正与[变体](设定图/09_Grok娘_xAI/腿环露肤版/) |
| 10 | [Gemini 娘（四角星猫耳）](设定图/10_Gemini娘/) | Google | 22 | 16,152 × 7,648 | 2.11 : 1 | 仅本地工程 |
| 11 | [Claude 娘（橘发与菊花纹）](设定图/11_Claude娘_Anthropic/) | Anthropic | 22 | 10,596 × 7,698 | 1.38 : 1 | 仅本地工程 |
| 12 | [DeepSeek 娘（Q 版冬装）](设定图/12_DeepSeek娘_Q版冬装/) | DeepSeek | 44（2 套 × 22） | 11,700 × 7,052 / 11,700 × 7,261 | 1.66 : 1 / 1.61 : 1 | 仅本地工程 |
| 13 | [GPT 娘（Q 版白紫龙娘）](设定图/13_GPT娘_Q版白紫龙娘/) | OpenAI | 22 | 12,001 × 7,981 | 1.50 : 1 | 已收录 |
| 14 | [DeepSeek 娘（Claude 工牌工作服）](设定图/14_DeepSeek娘_Claude工牌工作服/) | DeepSeek | 22 | 13,366 × 7,348 | 1.82 : 1 | 已收录 |
| 15 | [MiMo 兔娘（@甶丶 · 机能外套）](设定图/15_MiMo兔娘_甶丶_机能外套/) | 小米 / MiMo | 22 | 11,092 × 6,842 | 1.62 : 1 | 已收录 |
| 16 | [MiMo 兔娘（@Immyxxr · 女仆装）](设定图/16_MiMo兔娘_Immyxxr_女仆装/) | 小米 / MiMo | 22 | 11,092 × 6,842 | 1.62 : 1 | 已收录 |
| 17 | [LongCat 娘（美团龙猫 · 现代外套）](设定图/17_LongCat娘_美团龙猫_现代外套/) | 美团 / LongCat | 22 | 11,092 × 6,842 | 1.62 : 1 | 已收录 |
| 18 | [Mistral 娘（法棍猫猫）](设定图/18_Mistral娘_法棍猫猫/) | Mistral AI | 22 | 13,348 × 8,712 | 1.53 : 1 | 已收录 |
| 19 | [Muse 娘（Meta AI · 2 套形态）](设定图/19_Muse娘_Meta_AI/) | Meta AI / Muse | 44（2 套 × 22） | 13,348 × 8,712 / 11,300 × 7,090（[雪鸮居家](设定图/19_Muse娘_Meta_AI/雪鸮居家形态/)） | 1.53 : 1 / 1.59 : 1 | 已收录 |

第 12 条包含 [冬装小肥鱼](设定图/12_DeepSeek娘_Q版冬装/冬装小肥鱼/) 和 [冬装小肥鱼 2](设定图/12_DeepSeek娘_Q版冬装/冬装小肥鱼2/)，每套各 22 张素材。

</details>

## Star 曲线

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/star-history-dark.svg">
  <img src="docs/star-history.svg" alt="AI 娘设定图集每日自动更新的 Star 累计曲线" width="100%">
</picture>

曲线由 [GitHub Actions 工作流](.github/workflows/update-star-history.yml) 每日自动调用 [GitHub Star 列表接口](https://docs.github.com/en/rest/activity/starring#list-stargazers) 重绘，按 UTC 日期累计并附带每日新增柱状图，自动适配浅色与深色主题。[逐日数据](docs/star-history.json) · [绘图脚本](scripts/update_star_history.py)

感谢 [@scarletkc](https://github.com/scarletkc) 在 [X](https://x.com/ScarletKc/status/2112406550186967218) 分享图集，并在 [#7](https://github.com/lmy414/ai-chan-sheets/issues/7) 帮忙纠正来源记录。

## 参与与贡献

如果你发现设定细节误差、来源署名问题，或希望补充某个角色，欢迎提交 [Issue](https://github.com/lmy414/ai-chan-sheets/issues) 或 Pull Request。感谢 [@juanhanyu](https://github.com/juanhanyu) 通过 [#9](https://github.com/lmy414/ai-chan-sheets/pull/9) 贡献 Grok 娘腿环露肤版改图。

## 文档与脚本

| 文档 / 目录 | 说明 |
| --- | --- |
| [原始参考图目录](参考原图/) | 按编号保存各角色立绘原图与来源核对记录。 |
| [生图流程文档](docs/生图流程.md) | 横版设定图完整制作步骤、提示词结构与故障速查。 |
| [脚本说明](scripts/README.md) | 提示词模板、1:1 拼板、切片、独立核验与 Star 曲线脚本用法。 |
| [版权与授权记录](版权与授权.md) | 逐条登记原始作者、作品来源页与授权状态。 |
| [许可证](LICENSE) | CC BY-NC-SA 4.0 许可全文与适用范围。 |

## 出处与授权

角色形象与原始设定主要来自 [ZipZipPipe（胖次狐）](https://space.bilibili.com/4168597)。第 12～14 条的原作者未标注；第 08 条科幻导播形态与第 15、17 条署名 @甶丶，第 16 条署名 @Immyxxr。第 19 条初版作品页署名为 B 站“识知不失智”，第 08 条章鱼风衣形态与第 19 条雪鸮居家形态的附件原图作者未标注。

本仓库收录非商业设定图补全，补全部分采用 [CC BY-NC-SA 4.0](LICENSE) 许可。各原作的权利状态和使用范围以 [版权与授权记录](版权与授权.md) 为准。原作者或权利方若认为收录内容不妥，请提 Issue，我们会立即删除。
