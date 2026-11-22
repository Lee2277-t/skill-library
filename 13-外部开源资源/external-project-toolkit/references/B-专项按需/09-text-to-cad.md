# 09 · text-to-cad：文字需求到参数化零件

- 来源：[earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad)
- 核对：2026-10-26，上游 README；本地未安装、未运行。
- 类型：CAD 插件、Skills 与 cadgen 运行时。B 档：实体产品和 3D 打印任务优先。

## 解决什么问题

生成 CAD 模型，可导出 STEP、GLB、STL、3MF，并支持制造检查和工程图。与游戏美术模型的目标不同，优先用于有尺寸、孔位和装配要求的零件。

## 如何接入

需 uv；首次启动需要下载运行时。上游推荐发布分支 `latest`，避免默认开发分支未发布变更：

```powershell
npx skills add earthtojake/text-to-cad#latest
```

完整插件与独立 Skills 选择一种。插件可启动 `cadgen mcp`；纯 Skills 路径通过 uv 调用 CAD，使用浏览器查看模型。默认遥测及关闭方式见上游说明。

## 可复制调用

> 用 text-to-cad 设计一个宽 80mm、深 60mm、厚 3mm 的安装底板，四角各有直径 4mm、孔心距相邻边 8mm 的通孔。输出参数化源码、STEP 和 STL，并核对单位与孔位。

## 建议验收

打开导出模型，测量外形、厚度与孔位，确认实体及导出有效；制造前另按实际工艺确认公差。
