# OpenStax 教材原图与许可

书名：*University Physics Volume 3*。图像来源：OpenStax / Rice University。用途：本教程的非商业自学。查阅日期：2026-12-08。

**版权署名：Copyright Rice University, OpenStax。** 所用教材图及本文保存的裁切版本遵循 [Creative Commons Attribution-NonCommercial-ShareAlike 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)：非商业使用、保留署名；改编图按相同许可分享。[教材前言的许可及艺术作品复用说明](https://openstax.org/books/university-physics-volume-3/pages/preface) 是本次选图的许可依据。此处许可标记针对这些外来图及其改编版本，项目其他来源按各自说明处理。

| 教材图号 | 本教程位置 | 保留内容 | 原文 |
| --- | --- | --- | --- |
| 9.12 | 08 费米气，态密度小节 | 全图；g(E)、f(E) 与已占据态 | [第 9.4 节](https://openstax.org/books/university-physics-volume-3/pages/9-4-free-electron-model-of-metals) |
| 9.15 | 09 Bloch，平面波耦合小节 | 全图；二、四、多原子能级 | [第 9.5 节](https://openstax.org/books/university-physics-volume-3/pages/9-5-band-theory-of-solids) |
| 9.18 | 11 半导体，电子与空穴小节 | 全图；逐行空位移动 | [第 9.6 节](https://openstax.org/books/university-physics-volume-3/pages/9-6-semiconductors-and-doping) |
| 9.29(a) | 17 超导，Meissner 小节 | 仅示意面板 (a)；去除面板 (b) 的照片 | [第 9.8 节](https://openstax.org/books/university-physics-volume-3/pages/9-8-superconductivity) |

采用 OpenStax 在线版本，以**章节、图号**定位，不混填另一版 PDF 的页码。图像资源固定到 OpenStax 的 20260604.144757 归档。详细 URL、源文件 SHA-256、本地文件 SHA-256、像素尺寸、裁切框和改动说明见 [manifest.json](manifest.json)。

图内英文及科学内容保留；只在图外添加中文标题、读图解释、符号映射和适用范围。原下载 WebP 转换为 PNG 不再引入有损压缩。9.29(a) 的裁切框为源图 896×427 像素中的 [0,0,460,427]，保留完整磁力线、常态/超导态标签及面板 (a)；不复制照片面板的第三方作品。

本地文件在 figures/。普通 `npm run build` 不联网；需要重新导入已固定资源时，先安装 Pillow，再在根目录执行：

```powershell
python tools/import_reference_figures.py
```

导入器校验已记录的源 SHA-256；上游文件变化时停止，须先人工审阅来源和许可。随后执行构建、快速检查与图像浏览器检查。不要直接修改已导入的图片。
