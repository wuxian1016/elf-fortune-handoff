# 精灵转运战记 · 微信 0.76.305
解压 elf-076305.zip，在根目录先执行 node verify.cjs 和 node replay.cjs。前者检查 776 个游戏文件和 JS 语法，后者从 .302 依次重放 .303、.304、.305 补丁并逐字节比对。修改前留副本。本版改动说明见「0.76.305更新说明.md」。
## 微信开发
导入 game/，project.config.json 的 touristappid 换成有权使用的 AppID，按需配置 cloudfunctions/elfWaveRank 和插件。预览和云排行需要账号权限。未附个人配置、历史二维码或签名。
包体：0.76.304 原包仅余 1983 字节；0.76.305 代码增加 18.8 KB，另加敌方音效分包 res28（218.6 KB，开机后台并行下载，不阻塞启动）。上传前必须在开发者工具里重新检查包体。超限时先删 res28：game.json 的 subpackages 和 project.config.json 的 packOptions.include 各删一处 res28，再删 game/res28，游戏照常运行，只是没有敌方音效。
game/runtime.js 是当前运行逻辑，game/game.js 是启动入口。仿 reference/changes/076305/build.cjs 在副本做唯一匹配补丁；该目录还含 audio305.js（战斗音效模块源码）、foe305-table.js（敌方音效索引）、res28/（6 章敌方音效库）、inputs/（重放时用的 0.76.304 配置文件）。reference/native、web 和历史构建脚本含旧路径与依赖，不可直接覆盖最新游戏。
## 回归
Node 22 以上、npm install、FFmpeg 加入 PATH 或设置 FFMPEG 绝对路径。npm test（verify + victory + cast + 六章音效与负载调节器检查 audio）后运行 node qa/076305/routes.cjs 和 node qa/076305/royal.cjs。另有 dragon、reward、hold、scene、sounds、times 同目录脚本。qa/076304 保留作历史比对，版本号断言针对 .304。
性能：node qa/076305/stress.cjs [游戏目录]，环境变量 N（伙伴数）、WAVES、STAGE、LOD（强制特效档 0–3）、BENCH_SECONDS、SERIES=1（逐帧耗时）。数据来自 Node + @napi-rs/canvas 模拟，只能看新旧版相对变化；同版本同参数的战斗哈希应一致。
本机已通过：verify 776、replay、npm test、qa/076305 全部场景脚本、六章敌方音效与声场、负载调节器升降档、同帧画面对照、Chrome 离线渲染六章声场电平。真机待验收：第 128/150 波以上 20 人三倍速的帧时间、温度和耗电；调节器是否频繁升降档；声场、环境声、敌方音效、护盾声和开战鼓点在手机扬声器与耳机上的听感；触摸拖动、前后台恢复。
## 0.76.305 改动索引（详见更新说明）
- 性能：受击闪白改为 lighter 叠图（不再用 ctx.filter）；弧形光带自适应分段；光晕、四角星、三/四阶光环光点改缓存贴图；按真实帧间隔的负载调节器 GameGlobal.__lod305（0–3 档，只减装饰），温控模式起步 1 档。
- bug：三倍速 20 人以上帧欠账一次补跑；帧回调报错导致整体定住（错误记在 GameGlobal.__frameErrors305）；道具 7/44/47/57 对敌人生效；测试存档后静音状态错乱；布阵时切后台暂停键错乱；缩放副本缓存战斗中途清空；三倍速低帧率时角色音效每帧被切断重播。
- 音效：战斗总线（按章声场、首领加重、安全限幅、高频激励）、六章环境声、敌方小怪/首领/龙战败音效同步播放、护盾受击/破碎、开战鼓点。轮盘音效不动。
- 未改：旧测试存档键（elf-ally-third-v1: 等前缀）复制后不清理，可能占用存储；涉及其他测试版存档，没有动。
## 范围
conversation.jsonl 是可恢复的脱敏记录和用户摘录，非完整逐字聊天。以本版和最新决定为准。links.json 含历史入口与权限。galleries.zip 为精简分馆快照，按 README.md 补外置媒体。已取消或未采用方案仅列索引。
