# PRD Review — 需求文档深度评审技能

深度评审 PRD / 需求文档 / 需求传递文档（RS）的业务逻辑，发现业务规则错误、遗漏、冲突、歧义与不可测试点，并给出可落地的修改建议。**不是**格式或模板合规打分器。

支持两种模式：

- **通用 PRD 模式**：理解业务目标、系统边界、角色、对象、模块、流程、状态、权限、数据关系与异常路径，逐模块 + 跨模块检视，输出各问题的证据、影响、修改文案与待业务确认项。
- **数仓 RS 检视模式**：面向业务交给数仓开发/测试的需求传递文档（RS/需求传递单）。按 **六类关键实施点**（报告类型 / 数据流 / 内外接口 / 数据量 / 调度 / 关联影响）、**18 项标准活动**与 **8 类测试方法**，输出覆盖明细、测试覆盖、待业务确认与可否进入设计/开发/测试的结论。

## 目录结构

```
prd-review/
├── SKILL.md                      # 技能入口（skill 元数据 + 完整说明）
├── TRANSLATION_ZH.md             # 方法论文档（中文）
├── references/                   # 评审框架与规则
│   ├── review-framework.md       # 评审框架：业务建模/模块/跨模块/风险/证据
│   ├── issue-taxonomy.md         # 问题类型与严重等级（Blocker/Critical/Major/Minor/Question）
│   ├── report-template.md        # 报告模板（通用 + RS 附加章节）
│   ├── report-html-guide.md      # HTML 报告 JSON 结构与渲染说明
│   ├── requirement-quality-checklist.md
│   ├── module-review-template.md
│   ├── cross-module-checklist.md
│   ├── business-rule-checklist.md
│   ├── rs-template.md            # 数仓 RS 正式模板（示例主题打样）
│   ├── rs-review-rules.md        # 数仓 RS 检视规则：六类关键实施点 / 18 项活动 / 覆盖明细
│   └── rs-test-methods.md        # 8 类测试方法与测试要点写法
├── report-html/                  # HTML 报告渲染
│   ├── report-template.html      # 默认渲染模板
│   ├── review-report.html        # 已填充示例
│   └── render_report.py          # review.json → 单文件 HTML
├── agents/                       # 子代理配置
│   └── openai.yaml
└── examples/                     # 虚构示例（供理解填写深度，非真实数据）
    ├── review.json               # JSON 结构示例
    ├── rs-example.md             # 最小化虚构 RS
    └── rs-example-review.*       # 针对虚构 RS 的检视报告（md/json/html）
```

## 使用方法

1. 把本技能放到技能的加载目录（CodeAgentCLI 等技能库）。
2. 让模型执行 `/prd-review <文档路径>` 即可触发。
3. 输出默认是 Markdown 报告；需要可视化时要求"输出 HTML 报告"，会生成单文件 HTML。

### HTML 报告渲染

```bash
cd prd-review/report-html
python render_report.py review.json review-report.html [report-template.html]
```

`review.json` 字段结构见 `references/report-html-guide.md`；数仓 RS 检视会在 `json` 中增加 `rs` 对象，渲染含"RS 检视"标签页。

## 数仓 RS 检视模式说明

对"需求传递文档 / 需求传递单 / 交给数仓的需求说明"，按以下顺序执行（不得跳步）：

1. 读取 RS 正文与可读附件，记录版本、章节、表格行、材料范围。
2. 检视 RS 结构与填写情况（对照 `references/rs-template.md`）。
3. 提取六类关键实施点，识别实际变更与系统范围。
4. 逐项判断 18 项活动是否适用；适用项检查每一条标准。
5. 双向核对关键实施点与详细设计，再检查跨模块、上下游、消费方与结账影响。
6. 将关键实施点、适用活动与风险映射到测试要点。
7. 输出覆盖明细、问题清单、待业务确认事项与结论。

评审方法详见 `references/review-framework.md`、`references/rs-review-rules.md`、`references/rs-test-methods.md`。

## 许可

MIT（见 `SKILL.md` 头部元数据）。

> **说明**：`examples/` 下均为**虚构**示例，用于演示评审方法与填写深度，不包含任何真实业务、人员、系统或需求数据。若你 fork 后在本机生成过针对真实文档的评审报告，请勿提交到公开仓库。
