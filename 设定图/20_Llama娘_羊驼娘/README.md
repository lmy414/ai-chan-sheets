# 20 · Llama 娘（羊驼娘）独立三视图 / Llama-chan turnaround

[![Llama 娘穿奶白连帽衫和羊驼纹长裙，右手揉眼。正面、左侧和背面。](三视图_浏览预览.jpg)](https://raw.githubusercontent.com/lmy414/ai-chan-sheets/main/%E8%AE%BE%E5%AE%9A%E5%9B%BE/20_Llama%E5%A8%98_%E7%BE%8A%E9%A9%BC%E5%A8%98/%E4%B8%89%E8%A7%86%E5%9B%BE_%E6%B5%8F%E8%A7%88%E9%A2%84%E8%A7%88.jpg)

[Issue #15](https://github.com/lmy414/ai-chan-sheets/issues/15) 指定了 [ZipZipPipe 的揉眼立绘](https://www.bilibili.com/opus/1236803362705375305)（第 9 张）。本条只含 3 张独立视图。点击视角可查看单图，下载列链接到主分支的原像素文件。

| 视角 / View | PNG 尺寸 | 下载 / Download |
| --- | ---: | --- |
| [正面 / Front](01_三视图/A01_三视图_正面.png) | 937 × 1679 | [PNG](https://raw.githubusercontent.com/lmy414/ai-chan-sheets/main/%E8%AE%BE%E5%AE%9A%E5%9B%BE/20_Llama%E5%A8%98_%E7%BE%8A%E9%A9%BC%E5%A8%98/01_%E4%B8%89%E8%A7%86%E5%9B%BE/A01_%E4%B8%89%E8%A7%86%E5%9B%BE_%E6%AD%A3%E9%9D%A2.png) |
| [左侧 / Left](01_三视图/A02_三视图_左侧.png) | 937 × 1678 | [PNG](https://raw.githubusercontent.com/lmy414/ai-chan-sheets/main/%E8%AE%BE%E5%AE%9A%E5%9B%BE/20_Llama%E5%A8%98_%E7%BE%8A%E9%A9%BC%E5%A8%98/01_%E4%B8%89%E8%A7%86%E5%9B%BE/A02_%E4%B8%89%E8%A7%86%E5%9B%BE_%E5%B7%A6%E4%BE%A7.png) |
| [背面 / Back](01_三视图/A03_三视图_背面.png) | 937 × 1678 | [PNG](https://raw.githubusercontent.com/lmy414/ai-chan-sheets/main/%E8%AE%BE%E5%AE%9A%E5%9B%BE/20_Llama%E5%A8%98_%E7%BE%8A%E9%A9%BC%E5%A8%98/01_%E4%B8%89%E8%A7%86%E5%9B%BE/A03_%E4%B8%89%E8%A7%86%E5%9B%BE_%E8%83%8C%E9%9D%A2.png) |
| [三视图合图 / All views](原图切片/三视图_原图.png) | 3011 × 1905 | [PNG](https://raw.githubusercontent.com/lmy414/ai-chan-sheets/main/%E8%AE%BE%E5%AE%9A%E5%9B%BE/20_Llama%E5%A8%98_%E7%BE%8A%E9%A9%BC%E5%A8%98/%E5%8E%9F%E5%9B%BE%E5%88%87%E7%89%87/%E4%B8%89%E8%A7%86%E5%9B%BE_%E5%8E%9F%E5%9B%BE.png) |

## 立绘与推定

原画中，Llama 娘用右手揉眼，左手藏在宽袖里。蓝色发夹和小袋都在她左侧。左侧图中她面向画面左方，近侧能看见发夹和袖袋。裙摆有一圈浅色羊驼纹，拖鞋的羊驼脸朝前。

正面校正了原图的站姿角度。侧面、背面和遮挡处由模型推定，包括后发、帽背、尾根、裙后纹样与拖鞋后跟。这些细节未经原作者确认。[来源核对](../../参考原图/20_Llama娘_羊驼娘/) · [审图记录](审图记录.json)

原作署名 **ZipZipPipe**，禁止商用。作者在 [Pixiv《AI娘化》](https://www.pixiv.net/artworks/148186519) 第 14 张收录了同一立绘。该页的 CC BY-NC-SA 4.0 仅指 DeepSeek。作者未单列 Llama 的 AI 改绘、原图再分发或再许可条款。[仓库许可](../../LICENSE) 只覆盖补全工作。

**English** · Three independent views of Llama-chan in ZipZipPipe’s hoodie and llama-print skirt. She rubs her right eye. The hair clip and sleeve pouch are on her left. The model adjusted the front view and inferred the side, back and hidden details. These details have not been verified by the original artist. Credit ZipZipPipe and use only for noncommercial purposes. The artist’s reference to CC BY-NC-SA 4.0 applies only to DeepSeek. No specific terms are given for AI adaptations of Llama, redistribution of the original or sublicensing. The repository license covers only the additions.

## 生成与拼版

每个视角单独调用一次参考图编辑。正面使用原立绘，左侧增加正面参考，背面同时参考原立绘和前两张。请求参数为 `gpt-image-2.6-sunburst`、`high`、`1536x2560`。网关回显 `codex/gpt-image-2.6-sunburst`，未回显质量档位。表格列出实际返回尺寸。

本条沿用 `compact` 的三列网格和标题卡。拼版脚本将每张图按原生像素居中放入格子。母版保存在本地，仓库提供[浏览预览](三视图_浏览预览.jpg)和原像素分区图。

[制作清单](制作清单.json) · [提示词](提示词/) · [生成记录](生成记录/) · [布局与素材索引](拼接布局与素材索引.json) · [核验报告](核验报告.json)

在 Windows 上安装 Pillow 和微软雅黑后，从仓库根目录运行以下命令即可重建并核验。

```bash
python "设定图/20_Llama娘_羊驼娘/compose_turnaround.py"
python scripts/verify_board.py "设定图/20_Llama娘_羊驼娘"
python scripts/make_native_slices.py "设定图/20_Llama娘_羊驼娘"
```
