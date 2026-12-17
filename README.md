# 精灵转运战记 · 开发交接（微信小游戏 0.76.306）

微信游戏源码与测试：可导入项目、版本补丁、模拟回归和交接文档。基于 0.76.305，本版改动见 [0.76.306更新说明.md](0.76.306更新说明.md)，上一版改动见 [0.76.305更新说明.md](0.76.305更新说明.md)。

## 下载

| 方式 | 链接 |
|---|---|
| 整包 | [elf-076306.zip · 35.8 MB](https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.306/elf-076306.zip) |
| 手动分卷（按序二进制拼接） | [.001](https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.306/elf-076306.zip.001) · [.002](https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.306/elf-076306.zip.002) · [.003](https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.306/elf-076306.zip.003) |
| 下载脚本 | `python3 download.py`（逐卷校验后拼成整包）· 校验清单 [manifest.json](manifest.json) |
| 版本页 | <https://github.com/wuxian1016/elf-fortune-handoff/releases/tag/v0.76.306> |

整包 SHA256：`12d41c23f8aeb5d15b2b056772e55f431f6a0a0bc4845d39780a0391da80e9fa`

分卷手动拼接：macOS / Linux 用 `cat elf-076306.zip.001 elf-076306.zip.002 elf-076306.zip.003 > elf-076306.zip`，Windows 用 `copy /b elf-076306.zip.001+elf-076306.zip.002+elf-076306.zip.003 elf-076306.zip`。

上一版 0.76.305 仍可下载：[版本页](https://github.com/wuxian1016/elf-fortune-handoff/releases/tag/v0.76.305)，整包 SHA256 `8440cea4db80d24ca3e58f6ed55c55dab6268d883ae1cdccdbd652e051b8b589`。

## 先做

解压后在根目录执行 `node verify.cjs` 和 `node replay.cjs`，再读 [HANDOFF.md](HANDOFF.md)。前者检查 776 个游戏文件和 JS 语法，后者从 0.76.302 依次重放 .303、.304、.305、.306 补丁并逐字节比对。微信预览需自行配置获授权的 AppID；包体已贴近 30 MB 上限，上传前在开发者工具里重新检查（超限时可删掉敌方音效分包 res28，见更新说明）。

## 本版要点（0.76.306）

- 小丑轮盘变身不再卡：变身期间只重画轮盘区域；三选一弹窗出现小丑道具时提前画好小丑框（原来在变身「命中」那一帧现画）；皇冠落定后改贴图。本机模拟变身 4 秒内整屏重画从 192 帧降到 21 帧，平均每帧从 3.4–5.1 毫秒降到 2.3–2.9 毫秒，画面逐帧对照一致。动画本身没改。
- 胜利结算新音效：原创短号角（竖琴上滑、铜管三下、大和弦收尾），2.6 秒，音量和播放时机与原来相同；替换 victory.mp3，文件小 360 字节。
- 抽到小丑的轮盘变身音效：跟着变身动画一段段走，WebAudio 现场合成，不增加音频文件；被打断、静音或切到后台时淡出。轮盘原有音效没有改。
- 战斗逻辑不变（同参数战斗哈希与 0.76.305 一致）。代码增加约 10 KB，没有新增文件。
- 待真机验收：变身动画流畅度、两个新音效的听感和音量，以及 0.76.305 列出的高波次帧率、温度和耗电。

## 上一版要点（0.76.305）

- 发热和卡顿：受击闪白不再用画布滤镜；技能特效改缓存贴图和自适应分段；负载过重时只减装饰、不降帧的调节器。战斗逻辑不变。
- 修了 7 个 bug：三倍速 20 人以上帧欠账一次补跑、帧回调报错导致整体定住、四件道具对敌人生效、测试存档后静音状态错乱、布阵时切后台暂停键错乱、缩放副本缓存战斗中途清空；另修三倍速低帧率时角色音效一卡一卡。
- 战斗音效：六章各自的声场和环境声，接入音乐馆里的小怪、首领音效，补回护盾声和开战鼓点。轮盘音效没有改动。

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

音乐馆网页没有随 0.76.305、0.76.306 更新：战斗音画页里小怪和首领的音效仍标着「未接入微信战斗」，这些音效在 0.76.305 里已接入游戏（按章分在分包 res28）；首页的胜利号角还是旧版，0.76.306 已换成新的胜利结算音效，小丑变身音效也不在音乐馆里。以游戏包为准。

**分馆代码与精选素材**（美术馆一、二、四及音乐馆，17.2 MB，外置媒体见包内 README）：手动分卷按序二进制拼接 [galleries.zip.001](https://elf-fortune-dev-303.whxh1987.chatgpt.site/downloads/galleries.zip.001) · [galleries.zip.002](https://elf-fortune-dev-303.whxh1987.chatgpt.site/downloads/galleries.zip.002)；或用原交接站的下载脚本 `python3 download.py https://elf-fortune-dev-303.whxh1987.chatgpt.site`（会同时下载 0.76.304 游戏包和分馆包）。分馆包 SHA256：`15121384a538afd2c7050b5d91e89d9fc46a056cc345785bbe775560fadf57f7`

## 文档

[接手指南](HANDOFF.md) · [本版更新说明](0.76.306更新说明.md) · [上一版更新说明](0.76.305更新说明.md) · [改动与约定](DECISIONS.md) · [项目 Skill](SKILL.md) · [MCP 配置说明](MCP.md) · [历史入口](links.json)

上一版交接站：<https://elf-fortune-dev-303.whxh1987.chatgpt.site/>
