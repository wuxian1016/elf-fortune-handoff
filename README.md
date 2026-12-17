# 精灵转运战记 · 开发交接（微信小游戏 0.76.308）

微信游戏源码与测试：可导入项目、版本补丁、模拟回归和交接文档。基于 0.76.307，本版改动见 [0.76.308更新说明.md](0.76.308更新说明.md)，改动前后的试听、视频和截图见 [0.76.308 前后对比](https://wuxian1016.github.io/elf-fortune-handoff/compare/076308/)。前几版改动见 [0.76.307更新说明.md](0.76.307更新说明.md)、[0.76.306更新说明.md](0.76.306更新说明.md)、[0.76.305更新说明.md](0.76.305更新说明.md)。

## 下载

| 方式 | 链接 |
|---|---|
| 整包 | [elf-076308.zip · 40.2 MB](https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.308/elf-076308.zip) |
| 手动分卷（按序二进制拼接） | [.001](https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.308/elf-076308.zip.001) · [.002](https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.308/elf-076308.zip.002) · [.003](https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.308/elf-076308.zip.003) |
| 下载脚本 | `python3 download.py`（逐卷校验后拼成整包）· 校验清单 [manifest.json](manifest.json) |
| 版本页 | <https://github.com/wuxian1016/elf-fortune-handoff/releases/tag/v0.76.308> |

整包 SHA256：`3d5297168d63e2a72b3dcf9e7c33d3de6c8ccf30c35533e4db4705b226f1cb69`

分卷手动拼接：macOS / Linux 用 `cat elf-076308.zip.001 elf-076308.zip.002 elf-076308.zip.003 > elf-076308.zip`，Windows 用 `copy /b elf-076308.zip.001+elf-076308.zip.002+elf-076308.zip.003 elf-076308.zip`。

旧版本仍可下载：[0.76.307](https://github.com/wuxian1016/elf-fortune-handoff/releases/tag/v0.76.307)（整包 SHA256 `cc665eeabbb527c25cb86df179bdab995b7b4ee952859a1f1af2baeb2572845b`）· [0.76.306](https://github.com/wuxian1016/elf-fortune-handoff/releases/tag/v0.76.306)（`12d41c23f8aeb5d15b2b056772e55f431f6a0a0bc4845d39780a0391da80e9fa`）· [0.76.305](https://github.com/wuxian1016/elf-fortune-handoff/releases/tag/v0.76.305)（`8440cea4db80d24ca3e58f6ed55c55dab6268d883ae1cdccdbd652e051b8b589`）。

## 先做

解压后在根目录执行 `node verify.cjs` 和 `node replay.cjs`，再读 [HANDOFF.md](HANDOFF.md)。前者检查 775 个游戏文件和 JS 语法，后者从 0.76.302 依次重放 .303 到 .308 补丁并逐字节比对。微信预览需自行配置获授权的 AppID。

## 本版要点（0.76.308）

- 战斗音效全部重做：去掉各章的回声和高频激励，以及护盾、环境声里尖锐的「叮」；换成程序合成的 83 个武器音效（剑、斧锤、长枪、双刃、骑兵、弓、弩、火炮、卡牌、爪、咬，法术按属性分），命中声随目标材质变化。挥击最响的一刻对准出手，命中声与命中同一帧，倍速不再升调。旧角色音效库 hero0–2 已删，小怪和首领的音效只在登场和战败时播放。
- 胜利结算音乐重做：竖琴、长笛和钢片琴的短乐句，约 3 秒，响度不变。
- 抽到小丑的轮盘变身音效重做：整段预渲染，按动画每个节点配声，掉帧或切后台回来会重新对齐。
- 角色显示尺寸按主体高度统一：普通角色一样大；传说（紫）和最高品质（金）的二段放大 8%、三段放大 14%；骑兵保持原来的高度；卡片类界面里所有角色一样大。
- 流畅度：战斗击杀入账、技能拖尾、召唤拉杆三处减少整屏重画和临时内存；开局解码音频从 29 MB 降到 16 MB。
- 玩法和战斗结果不变（同参数战斗哈希与 0.76.307 一致），轮盘原有音效没有改。总包 29.74 MB、主包 3.88 MB，都在上限内。
- 待真机验收：新音效的听感和音量、各界面的角色大小、长时间游玩的流畅度、温度和耗电，以及开发者工具显示的包体。

## 前几版要点

- 0.76.307：老手机内存优化（音效按原始采样率存放、图片缓存超额淘汰、内存告警时清缓存）；按微信限制压缩到总包 29.76 MB。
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

音乐馆网页没有随 0.76.305–0.76.308 更新，以游戏包为准：0.76.308 起战斗中角色的出手和命中改用新的武器音效库（旧角色音效库 hero0–2 已删）；小怪和首领的音效（分包 res28，战斗音画页上仍标着「未接入微信战斗」）只在登场和战败时播放；首页的胜利号角是旧版，胜利结算音乐和小丑变身音效都已换成 0.76.308 的新版。这些新声音都不在音乐馆里，可以在上面的前后对比页试听。

**分馆代码与精选素材**（美术馆一、二、四及音乐馆，17.2 MB，外置媒体见包内 README）：手动分卷按序二进制拼接 [galleries.zip.001](https://elf-fortune-dev-303.whxh1987.chatgpt.site/downloads/galleries.zip.001) · [galleries.zip.002](https://elf-fortune-dev-303.whxh1987.chatgpt.site/downloads/galleries.zip.002)；或用原交接站的下载脚本 `python3 download.py https://elf-fortune-dev-303.whxh1987.chatgpt.site`（会同时下载 0.76.304 游戏包和分馆包）。分馆包 SHA256：`15121384a538afd2c7050b5d91e89d9fc46a056cc345785bbe775560fadf57f7`

## 文档

[接手指南](HANDOFF.md) · [本版更新说明](0.76.308更新说明.md) · [0.76.308 前后对比](https://wuxian1016.github.io/elf-fortune-handoff/compare/076308/) · [0.76.307 更新说明](0.76.307更新说明.md) · [0.76.306 更新说明](0.76.306更新说明.md) · [0.76.305 更新说明](0.76.305更新说明.md) · [改动与约定](DECISIONS.md) · [项目 Skill](SKILL.md) · [MCP 配置说明](MCP.md) · [历史入口](links.json)

上一版交接站：<https://elf-fortune-dev-303.whxh1987.chatgpt.site/>
