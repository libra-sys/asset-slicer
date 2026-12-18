---
name: asset-slicer
description: 把设计稿/图片/PDF 材料拆成可继续编辑的资产——出图→切图一体化流水线（artgen+detect/grid-detect）、独立图层、透明 PNG、PSD/SVG 分层，批量/网格切图（雪碧图、游戏 UI），SLG 外观主题批量探索与规格落位，PDF 转图+隐私打码，以及 PPT 配图可编辑化。当用户要抠图、切图、拆图层、去背景、批量切图、导出透明素材、出图后切片、游戏 UI 切图、PDF 材料进 PPT、PPT 配图可编辑化时使用。
metadata:
  agent_created: true
---

# 资产切片 / 切图（通用多模式）

一个 skill 覆盖「出图 + 拆图层 + 切图 + 规格化 + 批量外观工作流」。主场景是**游戏开发**，同时为 `contest-ppt-generator` 提供可编辑配图。

## PPT入口：整页稿与配图不能混用

新做PPT且只有参考图/概念图时，先交给 contest-ppt-generator 完成“参考分析 → 本项目整页PPT视觉稿 → 审查 → 字体匹配”，再进入本技能的语义拆层。封面/代表页定向后仍须补齐计划全稿。其他项目参考、产品概念图、插画、背景和组件板不能代替本项目整页稿。用户授权连续执行时不等待确认，但仍要生成和检查完整视觉稿。

按 [完整视觉阶段检查](../contest-ppt-generator/references/full-slide-workflow.md) 运行配套 `visual_gate.py`，并实际打开各页核验。已有本项目批准稿直接复用。下面模式E是素材出图捷径，只适用于独立素材任务，不是PPT从参考到交付的完整流程；通用裁切、雪碧图和单独抠图任务不受PPT阶段检查限制。


## 已批准稿的字体还原

完整视觉稿 → 字体与效果分析 → 本机字体匹配 → 独立素材拆分 → 原生文字重组 → 实际 PPT 渲染 → 对照修复 → 验证交付。执行 [字体还原流程](references/typography.md)。普通正文按批准稿选字形，书法字可独立透明提取。字体、字距和光效均以最终保存文件的实际渲染复核。下方历史默认字体、OCR 尺寸估算和模拟预览仅作辅助。

## 已批准 PPT 视觉稿的逐页拆分

用户已经确认整页视觉稿、要求像游戏 UI 一样拆成独立素材时，先读 [逐页拆分协议](references/approved-slide-slicing.md)。这条路线优先于下文自动批量出图、重新选风格、统一去背和整块填色的旧示例。

项目特定的已验证经验应记录在该项目自己的验证日志中；通用流程不包含个人材料、项目路径、页数或竞赛信息。

**切图节奏遵从用户最新明确指令。** 用户要求“一张一张来，我同意以后再下一张”时，完成当前页后等待批准；用户随后明确“不用等批准，拆完一个直接继续下一个”时，顺序逐页连续完成，不再设置批准暂停。新指令覆盖同一会话中的旧节奏偏好。

### PPT视觉稿拆层：语义拆件与算法裁切不是一回事

- `scripts/slice.py detect` 是本地内置的连通区域裁切算法：它只根据透明 alpha 区域中的连通边界裁出组件，**不会理解视觉语义，也不会自动判断按钮、面板、人物或证书各自的范围**。相连、重叠或仍带底色的对象可能被合并成一块。
- PPT整页视觉稿要“一元素一件”，先按逻辑对象识别并准备边界：优先查原始合成脚本和素材原件；否则以坐标叠加/蒙版/单件重建等方式逐个隔离对象，再用 `detect` 批量裁透明件。普通文字重建为原生文本框，证书/截图复用原件。
- `grid` / `grid-detect` 只适用于已确认的规则雪碧图或组件展板；**不得把整页PPT按固定行列切块当作逐元素拆分**。用户已拒绝本项目旧版4×3裁片，不能再把它作为有效交付。
- 算法裁切后逐件检查：一件对应一个有意义的对象、alpha真实透明、轮廓完整、没有粘连或残留底图；按manifest原位重组，再移动/隐藏代表组件检查底图无重影。若对象无法可靠隔离，明确标注限制并调整设计/制作方案，不以像素拼回或对象数量代替验收。

所以“内置算法会自动逐元素拆开吗”的答案是：**算法负责已隔离素材的边界裁切；语义识别和复杂视觉稿拆层需要前置分析与逐对象处理。**

**最快上手**：想出图并切成素材，直接看下面「⚡ 模式 E」——一条命令链跑完，不需要先想文案。

## 何时用
抠图去背景 / 拆成独立图层 / 批量或网格切图（雪碧图、游戏 UI）/ SLG 外观主题批量探索 / 给 PPT 配图做可编辑化 / **出图后自动切片** / PDF 材料转图进 PPT / **整页死图 PPT 的 OCR 复活**。

## 🔧 是否需要配置
**本地切图命令（trim / grid / detect / grid-detect / debg / dedup / adapt / batch）无需任何配置或API**，装好依赖即可用。
只有「AI语义拆层」才需要 API——走`contest-ppt-generator` 的配置（见其 `references/api-config.md`）。

## 模式
| 模式 | 用途 | 关键产出 |
|---|---|---|
| **A · 拆图层/PSD** | 设计稿 → 可编辑分层 | 独立图层 PNG、PSD / SVG 分层 |
| **B · 批量/网格切图** | 雪碧图、UI 批量 | 按网格 / 透明边界切片 |
| **C · SLG 外观工作流** | 主题探索→选型→规格落位 | 多候选独立编号 + 规格化资产 |
| **D · PPT 配图处理** | 给 PPT skill 配可替换配图 | 透明 PNG / 统一规格 |
| **E · 出图→切图流水线** | API 出图后自动切分，直接可切 | 出图 → detect/grid → cards |
| **F · 死图复活（OCR）** | 整页死图 PPT → 文字可编辑 | OCR → 抹字 → 重建文本框 |

>⚠️ **切图不是终点**。切件是**中游资产**，必须交给 `contest-ppt-generator`
> 落位成 .pptx 才算交付。完整闭环 = 出图 → 切图 → **落位** → 自检。
> 只交PNG 切片等于没做完。

> 整页合成图需要重建普通文字与独立素材。先查原合成脚本和原件；可直接复用的文本/证书不要再次识别或生成。缺少文字坐标时用模式F辅助；装饰可按已批准页采用无字组件展板路线。机械网格分区不能代替元素拆分。

## ⚡ 模式 E：出图 → 切图（可独立跑，不依赖文案环节）

**这是独立素材的出图与切图模式**：不是整页PPT视觉设计流程；PPT任务先完成上方整页视觉阶段。

```bash
# 1) 出图（自动先预估积分 → 同步优先，失败转异步并轮询）
python scripts/slice.py artgen \
  --prompt-file prompt.txt --name hero --size 1K --outdir ./out

# 批量出图（一次跑多张，各独立命名，默认 4 路并发）
python scripts/slice.py artgen --jobsjson jobs.json --outdir ./out --jobs 4
# jobs.json: [{"name":"a","prompt":"...","model":"gpt-image-2","size":"1K"}, ...]

# 2) 仅对确认可分离的近纯色素材底局部试验；下列容差是示意，不适用于整页复杂背景
python scripts/slice.py debg out/hero.png --tolerance 28 --trim -o out/hero_nobg.png
python scripts/slice.py detect out/hero_nobg.png --min-size 200   # ✅ 元素大小不一/位置随机
python scripts/slice.py grid-detect out/hero_nobg.png --force     # 规则雪碧图（⚠️深色底要 --mode dark）

# 3) 去重 + 规格化
python scripts/slice.py dedup out/hero_detect --outdir ./dups
python scripts/slice.py cards --input out/hero_detect --outdir ./cards --width 600 --height 840
```

### 模式E：先判断背景是否可安全分离

实测踩过：AI 出的图往往是「深色底 + 深色元素」（如深蓝底上的深蓝圆角图标块）。
此时元素与底图颜色接近，**alpha 通道和连通域都识别不到边界**：

| 直接 detect | 先 debg 再 detect |
|---|---|
| ❌ 识别 1 个元素（整张当成一块） | ✅ 正确识别 9 个元素（~570×580） |

**判断标准**：先判断是否为纯色可分离底。`dark background` / `deep navy` 并不代表能安全去背；渐变、建筑、光效与深蓝人物混合时，不要全页 `debg`。先做局部测试；真实证书、人物和正文不得因去背被破坏。

> `grid-detect` 对深色底图要用 `--mode dark`（找深色分隔线），否则默认的 `--mode light` 找不到缝。实测深底图即使 debg 后用 grid-detect 仍会误判（7×7），应按透明区域是否独立判断能否用 `detect`，不能只依据深浅选择。

### detect 参数怎么调（实测，别只会用默认值）

`--min-size` / `--min-area` / `--alpha-threshold` **必须按图的元素大小调**，默认值只适合大块面板：

| 参数 | 管什么 | 什么时候调 |
|---|---|---|
| `--min-size` | 元素**宽高**（像素） | 碎片太窄/太矮 → 调大 |
| `--min-area` | 元素**面积**（像素²） | 碎片宽高够但面积小（热力图格子、图表小柱子）→ 调大 |
| `--alpha-threshold` | alpha 二值化阈值 | 浅色描边没被识别 → 调小 |

**症状 → 病因**：
- `识别 0 个元素` → `min-size` / `min-area` 太大（大元素被一起滤掉）
- `识别 1 个元素` → 可能是不透明底、对象相接或单件本身；先看蒙版与对象语义，不能直接加大去背容差
- `识别数远多于预期` → 元素内部被笔画分割，或图里有大量小碎片 → 调大 `min-area`
- `大面板消失只剩内部碎片` → **debg 容差太大，把白卡片当背景吃掉了**，见下

### ⚠️ debg 容差不是越大越好（本轮最关键的一条）

实测用 `--tolerance 30` 时，**白卡片（255,255,255）和浅灰底（245,246,248）差异只有 ~10，
被一起当背景吃掉了** → dashboard 的 5 个完整面板被切成 9 个柱子/扇形碎片。

**正确做法：容差要远小于「元素与背景的实际色差」**。本例浅底扁平图曾使用 `--tolerance 4`，新素材需另测。

| 容差 | dashboard 结果 |
|---|---|
| 30 |❌ 9 个碎片（柱子、扇形、小格子），面板没了 |
| **4** | ✅ **5 个完整面板**，尺寸与原图布局完全对上 |

### 浅底扁平图标类的参数起点
```bash
python scripts/slice.py debg   raw/x.png --tolerance 4 --trim -o raw/x_nobg.png
python scripts/slice.py detect raw/x_nobg.png --min-size 100 --alpha-threshold 30 --min-area 60000 -o slices/x
```

**重切使用新的版本目录或按 manifest 明确替换本轮产物**，避免新旧文件混计；不递归清空已有批准素材。

### 切完必做：拼一张 contact sheet 自查

切完不要只看「识别 N 个」就收工——**拼成一张网格图肉眼过一遍**，才能发现某个元素粘连、缺角、被腰斩。10 行代码搞定：

```python
import os, glob
from PIL import Image, ImageDraw
files = sorted(glob.glob(r'slices/x/e*.png'))
cols, cell, pad = 5, 220, 14
rows = (len(files)+cols-1)//cols
sheet = Image.new('RGB', (cols*(cell+pad)+pad, rows*(cell+pad+26)+pad), (245,246,248))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGBA'); im.thumbnail((cell-20, cell-20))
    bg = Image.new('RGBA', (cell, cell), (255,255,255,255))
    bg.paste(im, ((cell-im.width)//2, (cell-im.height)//2), im)
    x = pad+(i % cols)*(cell+pad); y = pad+(i//cols)*(cell+pad+26)
    sheet.paste(bg.convert('RGB'), (x, y))
    d.rectangle([x, y, x+cell, y+cell], outline=(200,203,208))
    d.text((x+4, y+cell+6), os.path.basename(f)[:14], fill=(60,64,72))
sheet.save(r'slices/x_contact.png')
```

**artgen 已内建的三条实测铁律**（不写进去就会踩）：
1. **必须带 `provider` 字段**，否则 400。取值只有 `openai / google / quotaflow / alibaba / bytedance`；脚本已按 model 自动映射，也可用 `--provider-name` 强制指定。
2. **自动先调 `estimate-credits` 预估**，`canGenerate=false` 直接退出不烧积分。
3. **轮询必须容错**——实测 1K 出图 60–90 秒，且轮询会偶发 read timeout，脚本已内置重试。

**用户允许批量且不要求逐张批准时，可并发**：曾实测单张 API 1K 出图 **3–10 分钟**（同步端点常超时转异步），
串行 6 张 ≈ 1 小时。`artgen` 已内置 `--jobs N`（默认 **4**）线程池并发，
`--jobs 1` 才是串行。生成速度取决于服务、模型和网络；批量并发数应结合服务限制配置。

## 模式 F/G：整图PPT的文字与组件重建

执行 [逐页拆分协议](references/approved-slide-slicing.md)，先查原素材、字体和合成脚本。OCR用于辅助找字与位置，不作为事实或字体依据。

- 字体按真实字形与文字墨迹匹配；不用固定英文字宽系数反推中文，不按OCR框封顶字号，不以自动缩字掩盖排版问题。
- 背景修补依据局部内容选择原件、受控蒙版或重建。外圈也可能含笔画、装饰和光晕，不能假定安全，更不统一填纯色。
- 人物/面板/图标独立分件，字效保真，普通文字原生；不把整体插画拆成无意义碎片。
- 真实渲染后与批准视觉稿逐页看图比对，再检查可编辑性、残影、遮挡和边缘。计数、边界与alpha检查不能替代审美验收。

[历史案例档案](references/legacy-ocr-cases.md)保留原记录，只供回查，不是当前项目默认参数或通用成功经验。

## 材料流水线（PPT 配图 / 归档材料专用）

```bash
# PDF 逐页转 PNG（2x 缩放，投影清晰）；--only 过滤 zip 内文件名
python scripts/slice.py pdf2png --path ./materials --outdir ./mats

# 隐私打码（按比例，不写死像素）；多块用分号隔开
python scripts/slice.py mask --input ./mats --outdir ./mats_masked \
  --ratios "0.545,0.045,1.0,0.108;0.545,0.108,1.0,0.140"

# 批量等比统一规格卡片 + manifest.json（contain，不拉伸）
python scripts/slice.py cards --input ./mats_masked --outdir ./cards --width 600 --height 840

# 按 spec.json 落位留白 / 安全区 / 九宫格（--guides 画参考线）
python scripts/slice.py spec --input ./cards --outdir ./final --spec spec.json --guides
```

⚠️ **打码原则**：按材料用途和用户隐私要求处理个人信息；公开发布前默认移除直接身份标识。
⚠️ **按比例定位，不要写死像素**——不同 PDF 转图尺寸不同，写死必打歪。

## 通用铁律
- **拆图层必须写清规则**（独立图层、背景、顺序、可继续编辑），不能只说「帮我拆图层」。
- **三个易混淆边界**：裁透明空边 ≠ 去素材黑底；外侧留白 ≠ 内部内容安全区；切成九份 ≠ 拉伸后不变形。

## 处理流程
1. **先定义差异（批量前）**：同主题出可比较的「解法」差异（符号 / 材质 / 轮廓 / 装饰密度），不是换 N 种颜色。
2. **一次交代、候选独立管理**：主题 + 参考 + 方向清单 + 组件用途 + 候选数 + 项目要求一次给全；各组件编号（头像框 / 气泡 / 名牌），跑偏只重做对应项、保留已选。
3. **人工选型（放回使用场景）**：按实际显示尺寸看——能否建立身份感 / 是否留足文字空间 / 昵称徽章是否拥挤；缩到实际尺寸再评主题识别与整套协调。
4. **规格处理（配置化）**：见 `references/spec.md`（目标像素 / 裁切框 / 四边留白 / 对齐点 / 内容安全区 / 九宫格边距）。取单件 → 裁透明空边 → 等比适配 → 留白对齐；**保住轮廓，不为铺满而拉伸**。
5. **检查交付**：自检图层偏移 / 尺寸变化 / 顺序错误 / 白底残留 / 元素误删；透明边缘、长文本、深浅背景、引擎实装分别测。固定装饰保形，伸缩区域测试。

## 工具
- **统一入口**：`scripts/slice.py`，13 个子命令

| 分类 | 命令 | 说明 |
|---|---|---|
| **切图** | `trim` | 裁透明空边 |
| | `grid` | 网格切图（已知行列） |
| | **`detect`** | 连通域算法切图（大小不一/位置随机首选） |
| | **`grid-detect`** | 智能网格检测（自动推断行列） |
| | **`debg`** | 边缘种子洪水填充去背景（保元素内部同色） |
| | **`dedup`** | 感知哈希去重 |
| | `adapt` / `batch` | 等比适配 + 留白对齐 / 批量处理目录 |
| **材料** | **`pdf2png`** | PDF 逐页转 PNG |
| | **`mask`** | 隐私打码（按比例） |
| | **`cards`** | 批量统一规格卡片 + manifest |
| | `spec` | 按 spec.json 落位留白/安全区/九宫格 |
| **出图** | **`artgen`** | 调图片生成 API，出图结果可直接被 detect/grid 切 |

- **依赖**：Pillow（必需）、numpy（debg/artgen）、scipy（detect 加速）、imagehash（dedup）、pymupdf（pdf2png）
- 去背 / 语义拆层可走 AI API 或本地 `rembg`

## 选型速查
| 素材形态 | 用哪个 |
|---|---|
| API 出图后要切元素 | `artgen` → `detect` / `grid-detect` |
| 元素大小不一、位置随机 | `detect`（连通域算法切图） |
| 规则雪碧图 / 已知行列 | `grid` |
| 规则但不知行列（AI 生成图） | `grid-detect` |
| 纯色底要去透明（保内部同色） | `debg` |
| 复杂背景要抠图 | rembg / AI 抠图（`debg` 不行） |
| 切完想去重 | `dedup` |
| PDF 材料要进 PPT | `pdf2png` → `mask` → `cards` |
| 整页死图 PPT 要文字可编辑 | 模式 F：OCR → 抹字 → 重建（切图无效） |
| 统一尺寸/留白对齐 | `adapt` / `batch` / `cards` / `spec` |

## 参考
- 算法实现要点与 GitHub 出处：`references/algorithms.md`
- 规格定义（配置化）：`references/spec.md`
