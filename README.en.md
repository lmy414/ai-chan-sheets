<h1 align="center">AI-chan Character Design Sheets</h1>

<p align="center">
  Landscape reference sheets for personified AI models and assistants, bringing together turnarounds, expressions, outfits, props, and accessories in one view.
</p>

<p align="center">
  <a href="https://github.com/lmy414/ai-chan-sheets/stargazers"><img src="https://img.shields.io/github/stars/lmy414/ai-chan-sheets?style=flat&color=5b45e0" alt="GitHub Stars" /></a>
  <a href="#character-gallery"><img src="https://img.shields.io/badge/Collection-20_Entries_%C2%B7_24_Sheets-5b45e0?style=flat" alt="20 Entries · 24 Sheets" /></a>
  <a href="#assets-and-workflow"><img src="https://img.shields.io/badge/Assembly-1%3A1_Native_Pixels-4f46e5?style=flat" alt="1:1 Native Pixels" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-555555?style=flat" alt="CC BY-NC-SA 4.0" /></a>
  <a href="https://蓝色大肥鱼.com"><img src="https://img.shields.io/badge/Site-bluedafeiyu.com-2563eb?style=flat" alt="bluedafeiyu.com" /></a>
</p>

<p align="center">
  <a href="README.md">简体中文</a> · <strong>English</strong>
</p>

---

![AI-chan Character Design Sheets cover featuring landscape reference sheets for DeepSeek-chan, Qwen-chan, Gemini-chan, and Claude-chan](docs/cover.webp)

This repository organizes, completes, and assembles original AI-chan illustrations into unified landscape reference sheets, complete with section views, 1:1 full-resolution tiles, manifests, and verification scripts.

[Overview](#overview) · [Character Gallery](#character-gallery) · [Assets and Workflow](#assets-and-workflow) · [Star History](#star-history) · [Contributing](#contributing) · [Documentation](#documentation) · [Credits and License](#credits-and-license)

## Overview

| Item | Details |
| --- | --- |
| Collection size | 20 entries and 24 complete landscape sheets (including 3 forms for entry 08 MiniMax-chan, 2 for entry 12, and 2 forms for entry 19 Muse-chan), plus an exposed-thigh variant for entry 09 (Grok-chan). |
| Asset layout | 22 assets per complete sheet: 3 turnaround views, 8 expressions, 4 outfit pieces, and 7 props and accessories. |
| Pixel fidelity | Assets are assembled at 1:1 native pixels with no scaling or cropping. Full sheet widths range from 10,596 px to 16,152 px; new forms adopt the `compact` low-whitespace grid (11,300 × 7,090 px, 70.7% asset fill). |
| Independent verification | Each assembled sheet is self-checked during composition and re-verified from disk by `scripts/verify_board.py` for dimensions, SHA-256 hashes, overlap, and bounds. |
| Deliverables | Web previews, 4 section views, and 4 full-resolution tiles per complete sheet. Entries 13–20, the new forms under entries 08 and 19, and entry 09 revisions also include standalone assets for local rebuilds. |
| Licensing scope | Noncommercial derivative sheets under CC BY-NC-SA 4.0. Original artwork and character designs remain under their respective rights. |

## Character Gallery

The 20 entries include 24 complete sheets. Select a thumbnail for a larger preview or a character name for section views, full-resolution tiles, and production notes.

<table width="100%">
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/01_智谱GLM娘_阔耳狐娘/完整设定图_浏览预览.jpg"><img src="docs/previews/01.webp" alt="Zhipu GLM-chan character sheet (Wide-eared fox girl)" width="100%"></a><br>
<strong><a href="设定图/01_智谱GLM娘_阔耳狐娘/">Zhipu GLM-chan</a></strong><br>
<sub>01 · Wide-eared fox girl</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/02_GPT娘_白龙娘/完整设定图_浏览预览.jpg"><img src="docs/previews/02.webp" alt="GPT-chan character sheet (White dragon girl)" width="100%"></a><br>
<strong><a href="设定图/02_GPT娘_白龙娘/">GPT-chan</a></strong><br>
<sub>02 · White dragon girl</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/03_DeepSeek娘_鲸鱼娘/完整设定图_浏览预览.jpg"><img src="docs/previews/03.webp" alt="DeepSeek-chan character sheet (Whale girl)" width="100%"></a><br>
<strong><a href="设定图/03_DeepSeek娘_鲸鱼娘/">DeepSeek-chan</a></strong><br>
<sub>03 · Whale girl</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/04_文心一言娘/完整设定图_浏览预览.jpg"><img src="docs/previews/04.webp" alt="ERNIE Bot-chan character sheet (Blue-haired wheelchair user)" width="100%"></a><br>
<strong><a href="设定图/04_文心一言娘/">ERNIE Bot-chan</a></strong><br>
<sub>04 · Blue-haired wheelchair user</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/05_通义千问娘_Qwen/完整设定图_浏览预览.jpg"><img src="docs/previews/05.webp" alt="Qwen-chan character sheet (Tongyi Qianwen)" width="100%"></a><br>
<strong><a href="设定图/05_通义千问娘_Qwen/">Qwen-chan</a></strong><br>
<sub>05 · Tongyi Qianwen</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/06_Kimi娘_Moonshot/完整设定图_浏览预览.jpg"><img src="docs/previews/06.webp" alt="Kimi-chan character sheet (Moonshot AI)" width="100%"></a><br>
<strong><a href="设定图/06_Kimi娘_Moonshot/">Kimi-chan</a></strong><br>
<sub>06 · Moonshot AI</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/07_豆包Seed娘/完整设定图_浏览预览.jpg"><img src="docs/previews/07.webp" alt="Doubao Seed-chan character sheet (High purple ponytail)" width="100%"></a><br>
<strong><a href="设定图/07_豆包Seed娘/">Doubao Seed-chan</a></strong><br>
<sub>07 · High purple ponytail</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/08_MiniMax娘_海螺AI/完整设定图_浏览预览.jpg"><img src="docs/previews/08.webp" alt="MiniMax-chan character sheet (Hailuo AI, reporter form)" width="100%"></a><br>
<strong><a href="设定图/08_MiniMax娘_海螺AI/">MiniMax-chan</a></strong><br>
<sub>08 · Hailuo AI · Reporter · <a href="设定图/08_MiniMax娘_海螺AI/科幻导播形态/">Sci-Fi Director</a> · <a href="设定图/08_MiniMax娘_海螺AI/章鱼风衣形态/">Octopus Coat</a></sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/08_MiniMax娘_海螺AI/科幻导播形态/完整设定图_浏览预览.jpg"><img src="docs/previews/08b.webp" alt="MiniMax-chan character sheet (Sci-Fi Broadcast Director form by @甶丶)" width="100%"></a><br>
<strong><a href="设定图/08_MiniMax娘_海螺AI/科幻导播形态/">MiniMax-chan · Sci-Fi Director</a></strong><br>
<sub>08B · @甶丶 · Compact layout · Standalone assets</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/08_MiniMax娘_海螺AI/章鱼风衣形态/完整设定图_浏览预览.jpg"><img src="docs/previews/08c.webp" alt="MiniMax-chan character sheet (Octopus Trench-Coat form)" width="100%"></a><br>
<strong><a href="设定图/08_MiniMax娘_海螺AI/章鱼风衣形态/">MiniMax-chan · Octopus Coat</a></strong><br>
<sub>08C · Octopus trench coat · Compact layout · Standalone assets</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/09_Grok娘_xAI/完整设定图_浏览预览.jpg"><img src="docs/previews/09.webp" alt="Grok-chan character sheet (Blonde vampire)" width="100%"></a><br>
<strong><a href="设定图/09_Grok娘_xAI/">Grok-chan</a></strong><br>
<sub>09 · Blonde vampire · <a href="设定图/09_Grok娘_xAI/腿环露肤版/">Exposed-thigh variant</a></sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/10_Gemini娘/完整设定图_浏览预览.jpg"><img src="docs/previews/10.webp" alt="Gemini-chan character sheet (Four-point stars and cat ears)" width="100%"></a><br>
<strong><a href="设定图/10_Gemini娘/">Gemini-chan</a></strong><br>
<sub>10 · Four-point stars and cat ears</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/11_Claude娘_Anthropic/完整设定图_浏览预览.jpg"><img src="docs/previews/11.webp" alt="Claude-chan character sheet (Orange hair and chrysanthemum motifs)" width="100%"></a><br>
<strong><a href="设定图/11_Claude娘_Anthropic/">Claude-chan</a></strong><br>
<sub>11 · Orange hair and chrysanthemum motifs</sub>
<br><sub><a href="https://github.com/TaoismDeepLake/ai-chan-sheets/releases/tag/claude-chan-v0.1">Fan-made 3D model (external)</a> · TaoismDeepLake</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/12_DeepSeek娘_Q版冬装/冬装小肥鱼/完整设定图_浏览预览.jpg"><img src="docs/previews/12a.webp" alt="DeepSeek-chan character sheet (Chibi winter outfit, Winter Little Fish)" width="100%"></a><br>
<strong><a href="设定图/12_DeepSeek娘_Q版冬装/冬装小肥鱼/">DeepSeek-chan</a></strong><br>
<sub>12A · Chibi winter outfit · Winter Little Fish</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/12_DeepSeek娘_Q版冬装/冬装小肥鱼2/完整设定图_浏览预览.jpg"><img src="docs/previews/12b.webp" alt="DeepSeek-chan character sheet (Chibi winter outfit, Winter Little Fish 2)" width="100%"></a><br>
<strong><a href="设定图/12_DeepSeek娘_Q版冬装/冬装小肥鱼2/">DeepSeek-chan</a></strong><br>
<sub>12B · Chibi winter outfit · Winter Little Fish 2</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/13_GPT娘_Q版白紫龙娘/完整设定图_浏览预览.jpg"><img src="docs/previews/13.webp" alt="GPT-chan character sheet (Chibi derp white-and-purple dragon girl)" width="100%"></a><br>
<strong><a href="设定图/13_GPT娘_Q版白紫龙娘/">GPT-chan</a></strong><br>
<sub>13 · Chibi derp white-and-purple dragon girl · Standalone assets</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/14_DeepSeek娘_Claude工牌工作服/完整设定图_浏览预览.jpg"><img src="docs/previews/14.webp" alt="DeepSeek-chan character sheet (Workwear with a Claude badge)" width="100%"></a><br>
<strong><a href="设定图/14_DeepSeek娘_Claude工牌工作服/">DeepSeek-chan</a></strong><br>
<sub>14 · Workwear with a Claude badge · Standalone assets</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/15_MiMo兔娘_甶丶_机能外套/完整设定图_浏览预览.jpg"><img src="docs/previews/15.webp" alt="MiMo Bunny-chan character sheet (Techwear jacket by @甶丶)" width="100%"></a><br>
<strong><a href="设定图/15_MiMo兔娘_甶丶_机能外套/">MiMo Bunny-chan</a></strong><br>
<sub>15 · Techwear jacket · @甶丶 · Standalone assets</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/16_MiMo兔娘_Immyxxr_女仆装/完整设定图_浏览预览.jpg"><img src="docs/previews/16.webp" alt="MiMo Bunny-chan character sheet (Maid outfit by @Immyxxr)" width="100%"></a><br>
<strong><a href="设定图/16_MiMo兔娘_Immyxxr_女仆装/">MiMo Bunny-chan</a></strong><br>
<sub>16 · Maid outfit · @Immyxxr · Standalone assets</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/17_LongCat娘_美团龙猫_现代外套/完整设定图_浏览预览.jpg"><img src="docs/previews/17.webp" alt="LongCat-chan character sheet (Modern coat by @甶丶)" width="100%"></a><br>
<strong><a href="设定图/17_LongCat娘_美团龙猫_现代外套/">LongCat-chan</a></strong><br>
<sub>17 · Modern coat · @甶丶 · Standalone assets</sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/18_Mistral娘_法棍猫猫/完整设定图_浏览预览.jpg"><img src="docs/previews/18.webp" alt="Mistral-chan character sheet (Baguette catgirl)" width="100%"></a><br>
<strong><a href="设定图/18_Mistral娘_法棍猫猫/">Mistral-chan</a></strong><br>
<sub>18 · Baguette catgirl · Standalone assets</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/19_Muse娘_Meta_AI/完整设定图_浏览预览.jpg"><img src="docs/previews/19.webp" alt="Muse-chan character sheet (Meta AI, techwear jacket form)" width="100%"></a><br>
<strong><a href="设定图/19_Muse娘_Meta_AI/">Muse-chan</a></strong><br>
<sub>19 · Meta AI · Standalone assets · <a href="设定图/19_Muse娘_Meta_AI/雪鸮居家形态/">Snowy-Owl Loungewear</a></sub>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="设定图/19_Muse娘_Meta_AI/雪鸮居家形态/完整设定图_浏览预览.jpg"><img src="docs/previews/19b.webp" alt="Muse-chan character sheet (Meta AI, Snowy-Owl Loungewear form)" width="100%"></a><br>
<strong><a href="设定图/19_Muse娘_Meta_AI/雪鸮居家形态/">Muse-chan · Snowy-Owl Loungewear</a></strong><br>
<sub>19B · Snowy-Owl loungewear · Compact layout · Standalone assets</sub>
</td>
<td width="50%" align="center" valign="top">
<a href="设定图/20_Llama娘_羊驼娘/完整设定图_浏览预览.jpg"><img src="docs/previews/20.webp" alt="Llama-chan character sheet with a hoodie, llama-print skirt and plush slippers" width="100%"></a><br>
<strong><a href="设定图/20_Llama娘_羊驼娘/">Llama-chan</a></strong><br>
<sub>20 · Loungewear · ZipZipPipe · Standalone assets</sub>
</td>
</tr>
</table>

## Assets and Workflow

For single-view illustrations such as Qwen-chan, an image model inferred the side and back views from the visible design. For entries with an existing turnaround, each view referenced its corresponding source angle. New expressions and hidden details were also inferred.

![Workflow overview for Qwen-chan: from single-view original artwork to 4 asset sections and a 1:1 native-pixel landscape master sheet](docs/workflow-qwen.webp)

[Qwen original artwork](参考原图/05_通义千问娘_Qwen/原图_立绘_全身.jpg) · [Qwen sheet by section](设定图/05_通义千问娘_Qwen/便于查看/) · [Full-resolution tiles](设定图/05_通义千问娘_Qwen/原图切片/)

Each complete sheet assembles 22 assets: 3 turnaround views, 8 expressions, 4 outfit pieces, and 7 props and accessories. The repository stores web previews, section views, and 4 full-resolution tiles; full-size masters stay in the local production workspace. Entries 13–20 include standalone assets and can be rebuilt and verified locally with Pillow:

```bash
pip install Pillow
python scripts/compose_landscape.py "设定图/13_GPT娘_Q版白紫龙娘"
python scripts/verify_board.py "设定图/13_GPT娘_Q版白紫龙娘"
python scripts/make_viewable.py "设定图/13_GPT娘_Q版白紫龙娘"
python scripts/make_native_slices.py "设定图/13_GPT娘_Q版白紫龙娘"
```

<details>
<summary>Asset specifications (all 20 entries)</summary>

| Entry | Character | Brand | Assets | Master dimensions (px) | Aspect ratio | Standalone assets |
| --- | --- | --- | ---: | --- | --- | --- |
| 01 | [Zhipu GLM-chan (wide-eared fox girl)](设定图/01_智谱GLM娘_阔耳狐娘/) | Zhipu AI / GLM | 22 | 13,366 × 7,572 | 1.77 : 1 | Local master only |
| 02 | [GPT-chan (white dragon girl)](设定图/02_GPT娘_白龙娘/) | OpenAI | 22 | 14,388 × 8,152 | 1.77 : 1 | Local master only |
| 03 | [DeepSeek-chan (whale girl)](设定图/03_DeepSeek娘_鲸鱼娘/) | DeepSeek | 22 | 11,700 × 8,008 | 1.46 : 1 | Local master only |
| 04 | [ERNIE Bot-chan (blue-haired wheelchair user)](设定图/04_文心一言娘/) | Baidu | 22 | 11,700 × 7,956 | 1.47 : 1 | Local master only |
| 05 | [Qwen-chan](设定图/05_通义千问娘_Qwen/) | Alibaba | 22 | 15,536 × 7,954 | 1.95 : 1 | Local master only |
| 06 | [Kimi-chan](设定图/06_Kimi娘_Moonshot/) | Moonshot AI | 22 | 14,829 × 7,655 | 1.94 : 1 | Local master only |
| 07 | [Doubao Seed-chan (high purple ponytail)](设定图/07_豆包Seed娘/) | ByteDance | 22 | 11,556 × 7,956 | 1.45 : 1 | Local master only |
| 08 | [MiniMax-chan (Hailuo AI · 3 forms)](设定图/08_MiniMax娘_海螺AI/) | MiniMax | 66 (3 sheets × 22) | 12,652 × 7,935 / 11,300 × 7,090 ([Sci-Fi Director](设定图/08_MiniMax娘_海螺AI/科幻导播形态/) · [Octopus Coat](设定图/08_MiniMax娘_海螺AI/章鱼风衣形态/)) | 1.59 : 1 | Included for 2 new forms |
| 09 | [Grok-chan (blonde vampire)](设定图/09_Grok娘_xAI/) | xAI | 22 | 14,619 × 7,953 | 1.84 : 1 | Revisions & [variant](设定图/09_Grok娘_xAI/腿环露肤版/) |
| 10 | [Gemini-chan (four-point stars and cat ears)](设定图/10_Gemini娘/) | Google | 22 | 16,152 × 7,648 | 2.11 : 1 | Local master only |
| 11 | [Claude-chan (orange hair and chrysanthemum motifs)](设定图/11_Claude娘_Anthropic/) | Anthropic | 22 | 10,596 × 7,698 | 1.38 : 1 | Local master only |
| 12 | [DeepSeek-chan (chibi winter outfits)](设定图/12_DeepSeek娘_Q版冬装/) | DeepSeek | 44 (2 sheets × 22) | 11,700 × 7,052 / 11,700 × 7,261 | 1.66 : 1 / 1.61 : 1 | Local master only |
| 13 | [GPT-chan (chibi derp white-and-purple dragon girl)](设定图/13_GPT娘_Q版白紫龙娘/) | OpenAI | 22 | 12,001 × 7,981 | 1.50 : 1 | Included |
| 14 | [DeepSeek-chan (workwear with a Claude badge)](设定图/14_DeepSeek娘_Claude工牌工作服/) | DeepSeek | 22 | 13,366 × 7,348 | 1.82 : 1 | Included |
| 15 | [MiMo Bunny-chan (techwear jacket by @甶丶)](设定图/15_MiMo兔娘_甶丶_机能外套/) | Xiaomi / MiMo | 22 | 11,092 × 6,842 | 1.62 : 1 | Included |
| 16 | [MiMo Bunny-chan (maid outfit by @Immyxxr)](设定图/16_MiMo兔娘_Immyxxr_女仆装/) | Xiaomi / MiMo | 22 | 11,092 × 6,842 | 1.62 : 1 | Included |
| 17 | [LongCat-chan (modern coat by @甶丶)](设定图/17_LongCat娘_美团龙猫_现代外套/) | Meituan / LongCat | 22 | 11,092 × 6,842 | 1.62 : 1 | Included |
| 18 | [Mistral-chan (baguette catgirl)](设定图/18_Mistral娘_法棍猫猫/) | Mistral AI | 22 | 13,348 × 8,712 | 1.53 : 1 | Included |
| 19 | [Muse-chan (Meta AI · 2 forms)](设定图/19_Muse娘_Meta_AI/) | Meta AI / Muse | 44 (2 sheets × 22) | 13,348 × 8,712 / 11,300 × 7,090 ([Snowy-Owl Loungewear](设定图/19_Muse娘_Meta_AI/雪鸮居家形态/)) | 1.53 : 1 / 1.59 : 1 | Included |
| 20 | [Llama-chan](设定图/20_Llama娘_羊驼娘/) | Meta / Llama | 22 | 11,300 × 7,090 | 1.59 : 1 | Included |

Entry 12 includes two sheets with 22 assets each: [Winter Little Fish](设定图/12_DeepSeek娘_Q版冬装/冬装小肥鱼/) and [Winter Little Fish 2](设定图/12_DeepSeek娘_Q版冬装/冬装小肥鱼2/).

</details>

## Star History

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/star-history-dark.svg">
  <img src="docs/star-history.svg" alt="Auto-updated cumulative repository star history chart" width="100%">
</picture>

Automatically updated daily via [GitHub Actions](.github/workflows/update-star-history.yml) using the [GitHub Stargazers API](https://docs.github.com/en/rest/activity/starring#list-stargazers), plotting cumulative UTC growth and daily gains in both light and dark themes. [Daily data](docs/star-history.json) · [Chart generator](scripts/update_star_history.py)

Thanks to [@scarletkc](https://github.com/scarletkc) for sharing the collection on [X](https://x.com/ScarletKc/status/2112406550186967218) and helping correct the source record in [#7](https://github.com/lmy414/ai-chan-sheets/issues/7).

## Contributing

To report detail errors, attribution corrections, or character suggestions, open an [Issue](https://github.com/lmy414/ai-chan-sheets/issues) or submit a Pull Request. Thanks to [@juanhanyu](https://github.com/juanhanyu) for contributing the Grok-chan exposed-thigh variant in [#9](https://github.com/lmy414/ai-chan-sheets/pull/9).

## Documentation

| Document / Directory | Description |
| --- | --- |
| [Original reference artwork](参考原图/) | Source illustrations and provenance verification records by entry. |
| [Production workflow (Chinese)](docs/生图流程.md) | End-to-end sheet production workflow, prompt structure, and troubleshooting. |
| [Scripts reference (Chinese)](scripts/README.md) | Prompt template, 1:1 assembly, slicing, verification, and star-history chart scripts. |
| [Rights and permissions (Chinese)](版权与授权.md) | Entry-by-entry attribution, source pages, and license status. |
| [License](LICENSE) | Full CC BY-NC-SA 4.0 license text and scope. |

## Credits and License

Most original character designs and illustrations come from [ZipZipPipe](https://space.bilibili.com/4168597). Original artists for entries 12–14 are uncredited on their source pages. Entry 08's Sci-Fi Director form and entries 15 and 17 credit @甶丶, entry 16 credits @Immyxxr, and entry 19's initial work page credits Bilibili user 识知不失智. Entry 08's Octopus Coat form and entry 19's Snowy-Owl Loungewear form are built from user-supplied illustrations with uncredited original artists (`unknown`).

For [entry 20, Llama-chan](设定图/20_Llama娘_羊驼娘/), credit ZipZipPipe and use the work only for noncommercial purposes. The [artist’s Pixiv statement](https://www.pixiv.net/artworks/148186519) mentions CC BY-NC-SA 4.0 only for DeepSeek. The model inferred Llama’s neutral pose, right eye, side and back views, expressions and hidden details. The artist has not confirmed these details.

This repository's additions are licensed under [CC BY-NC-SA 4.0](LICENSE) (attribution, noncommercial, share-alike). Original artwork remains subject to its respective rights and permissions; see [Rights and permissions by entry (Chinese)](版权与授权.md). Original artists or rights holders may open an Issue for immediate removal.
