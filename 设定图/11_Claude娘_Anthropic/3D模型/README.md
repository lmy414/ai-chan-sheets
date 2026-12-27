# Claude 娘 · 3D 模型（v0.1 阶段版）

根据本条目的设定图制作的 3D 模型，带骨骼、动作、表情，以及头发和衣裙物理。由 [@TaoismDeepLake](https://github.com/TaoismDeepLake) 提供，由 Claude Opus 5.6 编写 Python 代码在 Blender 中生成，没有手工雕刻。

![Claude 娘 3D 模型：待机正面、待机背面、提裙礼、捧咖啡](预览.jpg)

## 下载

模型文件较大，没有放进仓库，请到 [Release 页面](https://github.com/TaoismDeepLake/ai-chan-sheets/releases/tag/claude-chan-v0.1)下载。

| 文件 | 大小 | 用途 |
| --- | --- | --- |
| [claude-chan-preview.html](https://github.com/TaoismDeepLake/ai-chan-sheets/releases/download/claude-chan-v0.1/claude-chan-preview.html) | 16 MB | 网页预览。下载后双击打开，不用联网。头发和衣裙实时解算，可切换动作、表情和风力，勾选“自由操控”后用 WASD 行走、空格旋身 |
| [claude-chan.glb](https://github.com/TaoismDeepLake/ai-chan-sheets/releases/download/claude-chan-v0.1/claude-chan.glb) | 30 MB | 通用格式，含骨骼、动作和表情。头发和衣裙已烘焙成骨骼动画 |
| [claude-chan.blend](https://github.com/TaoismDeepLake/ai-chan-sheets/releases/download/claude-chan-v0.1/claude-chan.blend) | 72 MB | Blender 5.3 工程，贴图已内嵌，含物理面板 |
| [claude-chan-motions.mp4](https://github.com/TaoismDeepLake/ai-chan-sheets/releases/download/claude-chan-v0.1/claude-chan-motions.mp4) | 8 MB | 五个动作的渲染预览，30 秒 |

## 规格

- 约 17.2 万三角面，612 根骨骼（多数是头发和衣裙的物理骨），身高约 1.74 米。
- 人形骨骼按 VRM 1.0 命名。
- 动作：抱书待机、行走、旋身、提裙礼、捧咖啡望天，另有眨眼。
- 16 个表情形态键，可组合出设定图的八个表情。

## 和设定图对照

![设定图与模型的正面、左侧、背面对照](三视图对照.jpg)

设定图各图有出入时，以三视图为准，原画仲裁，拆件图补充细节。眼睛比设定图睁得略开，因为半睁的细长眼照搬到 3D 会露出大块眼白。

## 已知不足

- 抱书的手势不自然，这样很难拿稳。下一版会改成把书贴在身上、用手捏住。
- 黑色领巾比设定图宽，头花偏小、位置偏外。
- 旋身时，后发偶尔闪过约 2 厘米的深色补丁。
- GLB 不带描边和卡通着色，没有做低模、FBX 和 VRM。

## 出处与授权

- 角色形象与原画：[ZipZipPipe](https://space.bilibili.com/4168597)，权利归原作者，不在下述许可范围内。模型未经原作者确认。
- 设定图：[lmy414/ai-chan-sheets](https://github.com/lmy414/ai-chan-sheets)，侧面、背面和部分细节为推定补全。
- 模型制作部分沿用本仓库的 [CC BY-NC-SA 4.0](../../../LICENSE)：署名、非商业、相同方式共享。
- 网页预览内含 [three.js](https://github.com/mrdoob/three.js)，MIT 许可。

[返回仓库现版](../)
