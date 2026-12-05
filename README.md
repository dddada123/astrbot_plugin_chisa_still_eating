<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/23/5a5d98a8937cbdd780106c2f852e8a27.png" width="300">
</div>

# 🚀 🍱 千小妹还在吃 (Chisa Still Eating)

[![AstrBot](https://img.shields.io/badge/Framework-AstrBot-🚀_purple.svg)](https://github.com/Soulter/AstrBot)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-4.2.5-ff69b4.svg)](CHANGELOG.md)

一个专为 [AstrBot](https://github.com/Soulter/AstrBot) 打造的跨次元“吃什么”点餐插件。  
每天到了饭点还在纠结吃啥？让不同世界的向导帮你随机摇号吧！除了现实里的外卖美食，还能顺便抽到鸣潮、原神、终末地等世界的特色料理——往文件夹里扔一张图，它就能直接进菜单，群里聊着聊着还能触发大厨上菜和干饭人半路抢饭。

当前版本：**4.2.5** 🎉 | 作者：Rua432

<div align="center">
  <img src="https://count.getloli.com/@chisa_still_eating?name=chisa_still_eating&theme=asoul&padding=7&offset=0&align=top&scale=1&pixelated=1&darkmode=auto">
</div>

### 特别鸣谢
- 感谢 [NTidal](https://github.com/NTidal) 移植的 NekroAgent 版本 —— [Nekro-Chisa-Still-Eating](https://github.com/NTidal/Nekro-Chisa-Still-Eating)
- 感谢 [MimoKit](https://github.com/MimoKit) 移植的 GsCore 版本 —— [ChisaEating](https://github.com/MimoKit/ChisaEating)

---

## 🌟 插件能玩些什么？

1. **🎲 多世界随机摇号（现实 + 二次元一起抽）**  
   在群里发一句“吃什么”或“喝什么”，插件会按你在后台设定的权重，从 **三次元外卖** 以及 **鸣潮、原神、终末地** 等世界卡池里随机抽一道端上来。
   - **单品防重复 + 关键词冷却**：不仅不会连续抽到同一道菜，抽到类似“达美乐-xxx披萨”这种同系列菜品很多的品牌时，还能在接下来的 N 次（默认 10 次，可在 WebUI 自定义）触发里自动避开“达美乐”“披萨”等关键词，告别同一家店连抽刷屏。
   - **长句聊天不误触**：默认只对 10 字以内（自动忽略标点和空格，可在 WebUI 调整）的“吃什么 / 喝什么”短句响应，群友正常水群提到“晚上不知道吃什么好累啊”不会突然蹦出来打断聊天。
   - **冷热食细节 & 黑暗料理池**：抽到冰饮、雪糕会自动把“趁热吃”换成“趁凉吃”；想整活还可以直接发“来点黑暗料理”。

2. **🌍 指定世界 & 专属大厨召唤**  
   - **只想吃某个世界的菜**：发 `鸣潮特产`、`原神特饮`、`来点现实的食物` 等，就能精准锁定卡池。
   - **吃特定角色做的饭**：发 `召唤爱弥斯下厨` 或 `弗洛洛特供料理`，只抽 TA 亲手做的菜，还会附带专属厨师立绘或动图。

3. **🥷 干饭人半路截胡 & 防刷屏**  
   点菜太频繁时，除了会触发向导的吐槽和防刷屏冷却，还有概率让**千咲（或其他你自定义的干饭人）**直接杀出来把饭抢光，群聊整活效果拉满。

4. **☁️ 本体轻巧，图库按需一键进货**  
   插件代码和图片资源完全分开，安装本体秒装完事。基础图库（约 99.2MB）和扩展图包支持在 WebUI「千小妹商会」或群聊里一键下载，自带国内多节点智能测速 + GitHub 直连兜底，以及 SHA-256 校验，省心又安全。

5. **👑 群里直接加菜，不用翻服务器后台**  
   把自己的 QQ 号填进管理员白名单后，直接在群里发图文就能加菜、加大厨，还支持多图批量上传和 GIF 动图：
   - 加专属大厨料理：`小爱加菜 鸣潮 食物 【大远哥】土鸡蛋[图片]`（注意参数之间要加空格，前面带不带机器人唤醒词都可以）。
   - 加普通三次元菜品：`小爱加菜 三次元 食物 土鸡蛋[图片]`。
   - 加厨师立绘/动图：`上传厨师 莫宁[图片]`，以后抽到莫宁的菜就有概率把她的立绘/动图一起发出来。
   - 小技巧：把你收藏的深夜放毒美食动图加上厨师前缀入库，之后发 `召唤[厨师]下厨` 就能精准馋哭群友！

---

## 📷 实际效果演示

不同世界、不同厨师和不同点菜频率下，向导给出的文案和表情包都会跟着变化：

<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/23/2c88ad304e62a3bc9858bea39fdc0bcb.png" width="400" alt="效果演示1" style="margin: 10px;">
  <img src="https://s1.imagehub.cc/images/2026/08/23/f993d02f83418dd872b0ce94b6daa56a.png" width="400" alt="效果演示2" style="margin: 10px;">
  <img src="https://s1.imagehub.cc/images/2026/08/22/57a907b92b92d68b0d79641c08a16ffc.jpg" width="400" alt="效果演示3" style="margin: 10px;">
  <img src="https://s1.imagehub.cc/images/2026/08/22/da98c2c7b31409aa60210db1356d8313.png" width="400" alt="效果演示4" style="margin: 10px;">
</div>

---

## 🚀 安装与部署指南

### 第一步：安装插件本体
在 AstrBot 插件市场搜索 **千小妹还在吃** 一键安装，或者直接将本仓库克隆到 `data/plugins/` 目录下。

### 第二步：部署基础图库（任选一种方式）

**方式 A：WebUI 商城一键进货（最推荐）**
1. 打开 AstrBot 后台，进入本插件的 **「千小妹商会」** 页面。
2. 点击 **「🔄 刷新货架」** 拉取商品列表（首次进入会自动拉取）。
3. 找到 **【食品】**重要**基础资源包**（`fd0000`，约 99.2MB），点击 **「⬇️ 下载部署」**。
4. 系统会自动挑最快的国内镜像下载，校验完成后自动解压入库，页面上能直接看到进度。

**方式 B：在 QQ 群里发指令部署（适合管理员）**
1. 先在 AstrBot 插件配置的 **「👑 管理员账号白名单」** 里填入你的 QQ 号并保存。
2. 对机器人发送 `更新千小妹图库`。
3. 后台会自动下载并解压基础图包（约 99.2MB），期间可以发 `千小妹图库下载进度` 查看实时进度，下完就能直接开吃。

**方式 C：手动下载兜底（网络环境极差时用）**
1. 前往 [图库仓库 Releases](https://github.com/dddada123/astrbot_plugin_chisa_still_eating_photo/releases/tag/Chisa_Dlc_Store) 手动下载 **`fd0000.zip`**（约 99.2MB）。
2. 解压后，把里面的 `food`、`drink`、`chefs` 等文件夹放进 `data/plugin_data/astrbot_plugin_chisa_still_eating/` 目录。
3. 重启或重载插件即可。

---

## 🎮 常用指令速查表

| 指令 | 效果说明 |
| --- | --- |
| `千小妹还在吃帮助` / `千小妹速查` | 查看完整的帮助菜单或短指令速查（支持合并转发防刷屏） |
| `吃什么` / `喝什么` | 全宇宙随机摇号（默认仅响应 ≤ 10 字短句，正常长聊天不误触） |
| `来点现实的食物` / `来点现实的饮品` | 锁定三次元现实美食/饮品池 |
| `[别名]特产` / `[别名]特饮` | 锁定抽取指定世界的食物或饮品（例如：`鸣潮特饮`、`原神特产`） |
| `召唤[厨师名]下厨` / `[厨师名]特供料理` | 只抽该厨师做的专属料理（例如：`召唤爱弥斯下厨`、`弗洛洛特供料理`） |
| `来点黑暗料理` | 从黑暗料理池随机抽一道（吃出事概不负责） |
| `千小妹商会` | **[管理员]** 呼出 60 秒交互式云端进货菜单 |
| `更新千小妹图库` | **[管理员]** 拉取并部署 99.2MB 基础图库包 |
| `千小妹图库下载进度` | 查看后台图库下载的实时 MB 进度 |
| `加菜 [世界] [分类] [菜名] [图]` | **[管理员]** 直接在群里添加菜品入库 |
| `上传厨师 [厨师名] [图]` | **[管理员]** 直接在群里添加厨师立绘/动图 |

> **小提示**：`加菜`、`上传厨师` 以及点菜指令前面带着机器人昵称也能识别（比如 `小爱吃什么`、`小爱上传厨师 刻晴`），不用刻意加斜杠 `/`；像 `来点现实的食物`、`来点黑暗料理`、`召唤xx下厨` 这类意图很明确的指令也不受 10 字长度限制。

---

## 🌐 可视化 WebUI 后厨与皮肤工坊

打开 AstrBot 控制台进入本插件专属管理页，就能像逛网店一样管理图库、下载扩展包、给界面换皮肤——手机和平板打开也做了完整适配，窄屏下导航栏可横滑、商品卡自动单列排版，在手机上直接就能点选批量删图。

### 🎨 皮肤工坊与内置主题

除了 4 套内置皮肤，WebUI 还提供 **官方皮肤源** 和 **第三方 GitHub 皮肤工坊**：
- **所见即所得的印象色预览**：就算还没下载，皮肤卡片也能直接展示它的主题色块和作者简介，挑皮肤不用盲选；点“下载 / 更新”就能刷新最新配色、简介和高清背景。
- **多源共存不打架**：粘贴 `owner/repo` 或完整 GitHub 仓库地址就能订阅社区皮肤，官方和第三方资源分开存放，就算撞了同一个皮肤 ID 也不会互相覆盖或误删。
- **大图不卡、打开秒进**：WebUI 启动后优先把本地图库渲染出来，皮肤背景放在后台分块加载，就算网络波动或背景图很大，也不会卡在加载界面。
- **个性设置自动记忆**：支持 **0–100 级毛玻璃模糊度调节**，你选好的皮肤、来源和毛玻璃力度会自动保存，换设备或刷新后都能恢复，切换皮肤时千小妹还会冒出专属台词。

#### 官方皮肤商店源
官方持续维护的主题皮肤都在这里，打开即可一键刷新、下载和更新。
<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/30/1a36dbbdfbf295a3575be417b7a9b4a5.jpg" alt="新增官方皮肤商店源" width="900">
</div>

#### 第三方源皮肤工坊
输入社区创作者的 GitHub 仓库地址就能订阅他们的皮肤，支持同时收藏多个来源。
<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/30/ce7e416c11baa308f309f033fbb425a1.jpg" alt="支持第三方源皮肤工坊功能" width="900">
</div>

#### 已下载皮肤管理
下好的皮肤统一在这里切换、更新或清理，删除时按来源精准移除，不会误伤其他仓库。
<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/30/109ea2101bc88f29af7b740b4be6e36b.jpg" alt="自由管理已下载皮肤" width="900">
</div>

#### 内置四套官方皮肤

| 皮肤 | 风格说明 |
| --- | --- |
| 🍁 **红枫·凝露**（默认） | 枫叶暖橙 × 深红棕毛玻璃，红枫千小妹背景，温暖治愈的秋日氛围 |
| 🌊 **秧秧·玄翎** | 深邃蓝黑毛玻璃，契合秧秧气质，风里都藏着答案的味道~ |
| 🌙 **长夜·执剪** | 千咲经典黑红纯色夜间主题，利落耐看 |
| ☀️ **破晓·引线** | 纯白清爽日间模式，白天看图库清清爽爽 |

![红枫·凝露](https://s1.imagehub.cc/images/2026/08/29/75dea959c0710669fe88f38e3e7b7dc6.jpg)

![秧秧·玄翎](https://s1.imagehub.cc/images/2026/08/29/76ca35be8359a178fa4a22b279d055da.jpg)

---

### 🏬 千小妹商会 & 创意工坊

想给群里加新菜系、新厨师或新干饭人？不用到处找网盘，直接在「千小妹商会」逛街进货就行：

- **🛒 千小妹严选**：官方整理的精选图包，国内多镜像自动测速 + GitHub 直链兜底，带 SHA-256 校验，点一下就能下完入库。
- **🌐 创意工坊**：支持接入任意符合规范的社区 GitHub 图包仓库！常用的社区小店可以收进「我的工坊书架」，下次一点书签直达货架，官方与工坊的数据和封面缓存彼此隔离、互不串台。

<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/28/d93587375ed776ee0b51080f186630d4.png" alt="创意工坊界面展示" width="800">
</div>

*书架一键切换，收藏的社区工坊随点随看：*
<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/28/54344d88881832a63bc5bf405c1d5724.png" alt="创意工坊书签快速切换" width="800">
</div>

#### 🖥️ WebUI 商城逛街与实时进度
分类清晰、封面按需加载，下载时实时显示进度，并自带并发保护防重复点击卡死：

![商会总体界面](https://s1.imagehub.cc/images/2026/08/29/d621a819aff6d2d6a81397181f9279ec.png)

*下载进货时的实时进度播报：*
![WEBUI实时进度播报功能](https://s1.imagehub.cc/images/2026/08/27/7e642c09fa57a8219ca2f2914c671d7d.png)

#### 💬 QQ 群里也能远程进货
出门在外没开电脑？管理员直接在群聊或私聊发 `千小妹商会`，就能唤出 60 秒交互菜单选货下载。帮助文档和长商品清单还会自动用 **QQ 合并转发** 发送，告别长文刷屏。

![唤醒商会](https://s1.imagehub.cc/images/2026/08/27/63f51a133ab1bbf81d2b21319ea42f8b.png)

*选完通道后输入短指令（如 `进货[fd0001]`）即可开下：*
![进货进度播报](https://s1.imagehub.cc/images/2026/08/27/c2e0828a7a4530b1b8ce9a609bd0b2f5.png)

*遇到网络波动或断连时也会给出清晰提示：*
![断连反馈提醒](https://s1.imagehub.cc/images/2026/08/27/f29313ca64d2beda5e59dab57721a7fc.png)

---

### 🍳 后厨图库一站式管理

#### 🍔 食品 / 饮品 / 黑暗料理仓库
几百张美食图也能流畅懒加载浏览，支持在线上传、改名、筛选和批量删除。
<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/25/ac141dc770d67a865c51e01c22526f43.png" alt="食品库管理" width="800">
</div>

#### 🏃 自定义干饭人小队
在线新增抢饭角色、上传专属表情包、编辑截胡语录，不想让谁抢饭了也能一键清退。
<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/25/7f3952a36aafaa1a0014a4ae709b9e52.png" alt="自定义干饭人管理界面" width="800">
</div>

#### 🌸 导游表情包与批量清理
按“开心 / 惊恐 / 思考 / 无语”四类情绪分组管理导游表情，支持多选模式一键批量清理废图。
<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/25/b5c1d9484a4d7d36d1b487d273e83203.png" alt="导游MEME管理" width="800">
</div>

#### 👨‍🍳 专属大厨管理
厨师和菜品分开归档，上传时自动按标准命名，不用再手动折腾文件名。
<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/25/0665468bbafca4b26a703815a7d46dd3.png" alt="厨师管理" width="800">
</div>

#### 💬 右下角千咲气泡互动
页面右下角常驻软萌千小妹，平常可以戳一戳闲聊，你在上传菜品、招募干饭人、逛商店、删废图时，她还会根据场景冒出不同吐槽和反应。
<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/25/ab6d67eac02bc2e7f5cd840a065caef3.png" alt="千咲气泡互动" width="800">
</div>

---

## 🧰 创作者工具：千小妹后厨打包器

如果你想自己做图包或皮肤分享给别人，可以直接用配套的图形化打包器 **千小妹后厨**（稳定版 `3.0.17` / 开发版 `3.0.18β`）：
- 支持打包美食/饮品/角色 DLC、制作与更新皮肤商品、同步 GitHub Release、装潢商店横幅和批量补全皮肤简介/印象色。
- 打包器的详细安装和使用说明维护在独立工具项目中，这里仅提供下载入口和界面预览。

**稳定版打包器下载**：[Chisa_kitchen_manager_3.0.17.pyw](https://github.com/dddada123/astrbot_plugin_chisa_still_eating_photo/releases/download/%E5%8D%83%E5%B0%8F%E5%A6%B9%E5%90%8E%E5%8E%A8DLC%E4%BB%93%E5%BA%93%E7%AE%A1%E7%90%86%E5%B7%A5%E5%85%B7/Chisa_kitchen_manager_3.0.17.pyw) · 当前开发文件：`千小妹后厨3.0.18β.pyw`

*可视化制作图包和皮肤，打包上架一气呵成：*
<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/28/897b93c77eebc7651795f273ff86e1ed.png" alt="图形化打包器自由创作图库 打包上架一气呵成" width="800">
</div>

*支持释放本地硬盘空间而云端不下架，图库再多也不怕爆盘：*
<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/28/b09d2c439e9e35c15019d7ef7be5ce82.png" alt="本地释放空间，云端不下架" width="800">
</div>

*支持仓库比对、备份与还原，整理大仓库更安心：*
<div align="center">
  <img src="https://s1.imagehub.cc/images/2026/08/28/ee25fa85a539a8d47d18c4a0085c096a.png" alt="管理器支持仓库资源比对备份与还原" width="800">
</div>

---

## ⚙️ AstrBot 后台配置说明

在 AstrBot 插件配置页里可以直接调各种参数，绝大多数修改保存后立刻生效，不用重启：

- **防误触字数限制**：可自定义「宽泛触发最大字数限制」（默认 `10` 字，自动忽略标点空格，设为 `0` 关闭），防止群友正常长句聊天误触发“吃什么/喝什么”。
- **关键词冷却 & 防重复**：可分别设置单品防重复记忆长度（默认 `30`）、**关键词冷却触发次数（默认 `10`，可自由改成 `5` 或任意数字，`0` 为关闭）**、自定义冷却词表，以及是否自动识别 `品牌-菜名` 前缀进入冷却。
- **卡池权重与模式**：自由分配三次元和各二次元世界的抽取权重，或切换“只吃现实 / 只吃二次元 / 效忠当前世界”模式。
- **群聊黑白名单 & 防刷屏**：灵活开关指定群聊，调节 60 秒触发上限、抢饭彩蛋概率和摆烂复读冷却。
- **AI 拟人回复**：可选开启大模型接入，按设定概率用你自己的机器人人格现场互动报菜名。

---

## 🛠️ 手动目录与自定义 MOD 玩法（日常推荐直接用 WebUI）

习惯直接改文件夹的话，本插件完全支持“拖图片即生效”，不需要手改任何 JSON：

所有图库资源都存放在：`data/plugin_data/astrbot_plugin_chisa_still_eating/`

- **`food/`（食物）与 `drink/`（饮品）**：按 `common`（三次元）、`world1`~`world5` 分目录存放。想加菜直接拖进去就行；文件名写成 `【厨师名】菜名.png`（例如 `【香菱】水煮黑背鲈.png`），抽到时就会自动触发该厨师的专属台词和立绘。
- **`chefs/`（厨师立绘）**：放入与厨师同名的图片或 GIF（如 `香菱.jpg`）即可展示或替换。
- **`memes/`（导游情绪表情包）**：按世界分文件夹，内部放四种情绪图：
  - `like/`：正常推荐美食时发（开心/安利）
  - `scared/`：抽到黑暗料理时发（惊恐/嫌弃）
  - `think/`：触发摆烂复读时发（思考/发呆）
  - `speechless/`：触发防刷屏拦截时发（无语/制止）

### 🏃‍♂️ 例子：三步手动添加一个自定义“干饭人”
以添加《公主连结》的**佩可莉姆**为例：
1. **建文件夹**：在 `ganfanren/` 目录下新建文件夹 `佩可莉姆`。
2. **放表情包**：把佩可莉姆的抢饭图（支持 `.png` / `.jpg` / `.gif`）拖进去，放得越多随机效果越丰富。
3. **写抢饭台词**：在文件夹里新建 `words.txt`，一行写一句台词（比如：`欧伊西！这顿饭我佩可就收下啦！`）。

保存后插件会自动识别并让她加入抢饭小队（也可以在 WebUI 里直接指定让她出场）。

---

## 🤝 跨平台迁移与开源协议

本项目基于 [MIT License](LICENSE) 开源。  
非常欢迎 NoneBot、Koishi 等其他聊天机器人平台的开发者自行移植或二创！如果公开发布衍生项目，请在项目主页显眼位置（或机器人帮助菜单中）保留原项目出处：
1. 原项目 GitHub 仓库：(https://github.com/dddada123/astrbot_plugin_chisa_still_eating)
2. 原作者 Bilibili 主页：[Rua432 的哔哩哔哩空间](https://space.bilibili.com/501751)

---

## 📢 素材鸣谢与出处声明

本插件的好玩体验离不开各位创作者用爱发电的表情包和官方素材，在此诚挚感谢（排名不分先后）：

- **爱弥斯表情包**：感谢 B 站 UP 主 [凉梦喵啦啦啦](https://www.bilibili.com/video/BV1jN5z6VEYU/) 及 UP 主 [Stephen樽](https://www.bilibili.com/video/BV1GHfUBzEZd/) 的制作分享。
- **千咲表情包**：感谢 B 站 UP 主 [好好咲w](https://www.bilibili.com/video/BV1Fz5q6GEVA/) 的制作分享。
- **达妮娅表情包**：感谢 B 站 UP 主 [好好咲w](https://www.bilibili.com/video/BV1drAHzyEGY/) 的制作分享。
- **小小爱表情包**：感谢 B 站 UP 主 [铃兰花酱](https://www.bilibili.com/video/BV1PGDqBqEMD/) 的制作分享。
- **派蒙表情包**：素材源自 **《原神》官方 HOYOLAB 制作分享**。（我说原神牛逼有没有懂的）

*(注：以上表情包素材仅用于开源娱乐与学习交流，版权归原画师或官方所有。当前图库由作者手工整理，难免有缺漏，非常欢迎大家在讨论区或群里分享自己整理的图包一起补充！)*

---

## Star History

<a href="https://www.star-history.com/?repos=dddada123%2Fastrbot_plugin_chisa_still_eating&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=dddada123/astrbot_plugin_chisa_still_eating&type=date&theme=dark&legend=top-left&sealed_token=wY_JG6M4Z2Hxe-JW1zIx9PFpNM5RppbWqQE-ZfsvgXPpbCyTk0S9GwIwbH2V9UHsPycdbE_xJoqMKSEgcZvUoux7fo2hg_tMLcBiIuiWITJ4q03erUGIAg" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=dddada123/astrbot_plugin_chisa_still_eating&type=date&legend=top-left&sealed_token=wY_JG6M4Z2Hxe-JW1zIx9PFpNM5RppbWqQE-ZfsvgXPpbCyTk0S9GwIwbH2V9UHsPycdbE_xJoqMKSEgcZvUoux7fo2hg_tMLcBiIuiWITJ4q03erUGIAg" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=dddada123/astrbot_plugin_chisa_still_eating&type=date&legend=top-left&sealed_token=wY_JG6M4Z2Hxe-JW1zIx9PFpNM5RppbWqQE-ZfsvgXPpbCyTk0S9GwIwbH2V9UHsPycdbE_xJoqMKSEgcZvUoux7fo2hg_tMLcBiIuiWITJ4q03erUGIAg" />
 </picture>
</a>

## ☕ 赞助与支持（完全自愿）

本插件完全免费、永久开源。  
如果这个小插件给你的群聊带来了不少乐子，欢迎随缘投喂，请作者喝杯奶茶或者吃个甜甜圈~ ❤️

<div align="left">
  <img src="https://raw.githubusercontent.com/dddada123/astrbot_plugin_chisa_still_eating/main/assets/wechat_pay.png" width="200" height="200" alt="微信赞助码" style="margin-right: 20px;">
  <img src="https://raw.githubusercontent.com/dddada123/astrbot_plugin_chisa_still_eating/main/assets/alipay.png" width="200" height="200" alt="支付宝赞助码">
</div>
