# Battery Data Studio

面向电池与材料实验的浏览器数据处理及绘图工具。整合 GC、DEMS 电压、XPS、EIS、FTIR、MS DAT 合并、UV–Vis 和 NMR 峰面积分析八个模块，并提供统一的主题与配色设置。

## 使用

下载仓库后用现代浏览器打开 `index.html`，按模块提示导入自己的数据。也可以运行：

```sh
python3 -m http.server 8000
```

随后访问 http://localhost:8000 。Plotly 和 SheetJS 由外部 CDN 加载，相应模块首次使用需要联网。工具通过浏览器文件接口读取用户选择的文件；仓库不包含实验原始数据、论文或个人附件。

## 修改与构建

- `modules/`：八个模块的可读 HTML 源码。
- `shell.html`：整合界面及跨模块主题设置。
- `scripts/build.py`：将模块嵌入整合页面。
- `index.html`：可直接使用的整合版。

修改模块或界面后运行 `python3 scripts/build.py`，提交源码及重新生成的 `index.html`。构建只需要 Python 3 标准库。

## 分析口径

处理参数与积分区间由使用者结合实验设定。NMR 模块默认以两个所选局部峰的基线校正面积计算 A₂/(A₁+A₂)×100%；能否解释为转化率，需结合峰归属、质子数和实验条件判断。请用自己的参考数据核对结果后用于论文或报告。

## 许可

本项目自有代码采用 MIT 许可证，见 [LICENSE](LICENSE)。外部依赖 Plotly.js 与 SheetJS 分别遵循其自身许可证，见 [THIRD_PARTY.md](THIRD_PARTY.md)。
