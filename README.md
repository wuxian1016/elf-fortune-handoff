# 精灵转运战记 · 开发交接（微信小游戏 0.76.307）

微信游戏源码与测试：可导入项目、版本补丁、模拟回归和交接文档。基于 0.76.306，本版改动见 [0.76.307更新说明.md](0.76.307更新说明.md)，前两版改动见 [0.76.306更新说明.md](0.76.306更新说明.md)、[0.76.305更新说明.md](0.76.305更新说明.md)。

## 下载

| 方式 | 链接 |
|---|---|
| 整包 | [elf-076307.zip · 37.8 MB](https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.307/elf-076307.zip) |
| 手动分卷（按序二进制拼接） | [.001](https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.307/elf-076307.zip.001) · [.002](https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.307/elf-076307.zip.002) · [.003](https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.307/elf-076307.zip.003) |
| 下载脚本 | `python3 download.py`（逐卷校验后拼成整包）· 校验清单 [manifest.json](manifest.json) |
| 版本页 | <https://github.com/wuxian1016/elf-fortune-handoff/releases/tag/v0.76.307> |

整包 SHA256：`cc665eeabbb527c25cb86df179bdab995b7b4ee952859a1f1af2baeb2572845b`

分卷手动拼接：macOS / Linux 用 `cat elf-076307.zip.001 elf-076307.zip.002 elf-076307.zip.003 > elf-076307.zip`，Windows 用 `copy /b elf-076307.zip.001+elf-076307.zip.002+elf-076307.zip.003 elf-076307.zip`。

旧版本仍可下载：[0.76.306](https://github.com/wuxian1016/elf-fortune-handoff/releases/tag/v0.76.306)（整包 SHA256 `12d41c23f8aeb5d15b2b056772e55f431f6a0a0bc4845d39780a0391da80e9fa`）· [0.76.305](https://github.com/wuxian1016/elf-fortune-handoff/releases/tag/v0.76.305)（`8440cea4db80d24ca3e58f6ed55c55dab6268d883ae1cdccdbd652e051b8b589`）。

## 先做

解压后在根目录执行 `node verify.cjs` 和 `node replay.cjs`，再读 [HANDOFF.md](HANDOFF.md)。前者检查 776 个游戏文件和 JS 语法，后者从 0.76.302 依次重放 .303 到 .307 补丁并逐字节比对。微信预览需自行配置获授权的 AppID。

## 本版要点（0.76.307）

- 老手机玩久了内存吃紧、闪退：音效库解码后按原始采样率存放，开局音频内存从 67 MB 降到 29 MB，声音不变；图片缓存超过 72 MB 时淘汰 45 秒没显示过的图，正在显示的不受影响；收到微信内存告警时再清可重建的缓存并触发垃圾回收。
- 按微信限制压缩：总包从 30.34 MB 降到 29.76 MB（上限 30 MB），主包 3.90 MB（上限 4 MB）。资源已到无损极限，只对 309 张图片的透明通道做级数削减（误差 ≤ 4/255，彩色数据不变）。
- 玩法、战斗结果和画面不变（同参数战斗哈希与 0.76.306 一致），轮盘音效没有改。
- 待真机验收：老手机长时间游玩的内存表现、开发者工具显示的包体，以及前几版列出的流畅度和音效听感。

## 前两版要点

- 0.76.306：小丑轮盘变身改局部重画，不再卡顿；胜利结算换新音效；抽到小丑新增轮盘变身音效。
- 0.76.305：发热卡顿优化（60 帧不变）；修了 7 个 bug；战斗音效按章节区分，接入小怪、首领音效。

## 美术馆与音乐馆

美术馆二为界面基准。美术馆三已取消，星铸与重绘稿未采用。受限入口沿用原权限，历史网页与旧版交接仅供追溯。

| 入口 | 链接 |
|---|---|
| 美术馆二 · UI 界面 · v82 | <https://elf-ui-gallery-two.whxh1987.chatgpt.site> |
| 音乐馆 · v46（角色出场、轮盘、胜利号角） | <https://elf-music-hall.whxh1987.chatgpt.site/?v=46#victory> |
| 音乐馆 · 战斗音画（角色、小怪、首领、龙） | <https://elf-music-hall.whxh1987.chatgpt.site/battle/?v=45> |
| 音乐馆 · 资源与升级 | <https://elf-music-hall.whxh1987.chatgpt.site/currency/?v=44> |
| 技能 · v26 | <https://elf-skills.whxh1987.chatgpt.site> |
| 美术馆 · v61 · 受限 | <https://elf-fortune-art-gallery.whxh1987.chatgpt.site> |

音乐馆网页没有随 0.76.305–0.76.307 更新：战斗音画页里小怪和首领的音效仍标着「未接入微信战斗」，这些音效在 0.76.305 里已接入游戏（按章分在分包 res28）；首页的胜利号角还是旧版，0.76.306 已换成新的胜利结算音效，小丑变身音效也不在音乐馆里。以游戏包为准。

**分馆代码与精选素材**（美术馆一、二、四及音乐馆，17.2 MB，外置媒体见包内 README）：手动分卷按序二进制拼接 [galleries.zip.001](https://elf-fortune-dev-303.whxh1987.chatgpt.site/downloads/galleries.zip.001) · [galleries.zip.002](https://elf-fortune-dev-303.whxh1987.chatgpt.site/downloads/galleries.zip.002)；或用原交接站的下载脚本 `python3 download.py https://elf-fortune-dev-303.whxh1987.chatgpt.site`（会同时下载 0.76.304 游戏包和分馆包）。分馆包 SHA256：`15121384a538afd2c7050b5d91e89d9fc46a056cc345785bbe775560fadf57f7`

## 文档

[接手指南](HANDOFF.md) · [本版更新说明](0.76.307更新说明.md) · [0.76.306 更新说明](0.76.306更新说明.md) · [0.76.305 更新说明](0.76.305更新说明.md) · [改动与约定](DECISIONS.md) · [项目 Skill](SKILL.md) · [MCP 配置说明](MCP.md) · [历史入口](links.json)

上一版交接站：<https://elf-fortune-dev-303.whxh1987.chatgpt.site/>
