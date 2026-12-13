# PPT 字体分析与拆层

拆件前按批准稿逐角色分析中西文字形、笔画、字重、字距、行距、基线、渐变、描边及光晕。用 scripts/font_inventory.py fonts.json "候选家族" 扫描本机字体，并检查实际字形。依赖 fontTools，适用于 Windows。

manifest 应关联字体计划，记录普通字的字体、字号、字距、墨迹框及基线。普通字采用原生编辑，无法可靠原生还原的书法字独立提取透明素材并记录编辑限制。高光和面板单独拆分，避免纯色覆盖纹理。

后续按 [contest-ppt-generator 的字体还原流程](https://github.com/libra-sys/contest-ppt-generator/blob/main/references/typography.md) 重组、导出并实际渲染，比对批准稿、修改前和修改后。保留无字对照以检查残影。
