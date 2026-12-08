# HTML 报告输出指南

评审完成后，可将结构化结果渲染成单文件、可交互的 HTML 报告（概览、业务理解、模块评审、跨模块、问题清单、修改文案、待确认、测试场景 八个标签页，支持模块/严重程度筛选）。数仓 RS 模式在 `review.json` 含 `rs` 字段时额外显示“RS 检视”标签页；不含该字段的旧报告保持原样。

## 推荐流程

评审完成后并行产出两份产物，保持内容一致：

1. **Markdown 报告**（按 `report-template.md`）——便于阅读与粘贴进文档系统。
2. **结构化 JSON** `review.json` ——驱动 HTML 渲染，也便于后续复用。

然后用脚本把 JSON 渲染为单文件 HTML。

## 目录与用法

| 文件 | 作用 |
|------|------|
| `report-html/report-template.html` | 空白渲染模板（默认模板） |
| `report-html/review-report.html` | 已填充示例数据的成品样例 |
| `report-html/render_report.py` | 渲染脚本 |
| `examples/review.json` | 合法的 JSON 结构示例 |

```bash
# 在 skill 目录下执行；模板省略即用 report-html/report-template.html
python report-html/render_report.py <review.json> <输出.html>
# 指定模板
python report-html/render_report.py examples/review.json review-report.html report-html/report-template.html
```

脚本会校验 JSON（顶层必填 `title/verdict/reason/findings`，每条发现必填 `id/severity/module/type/title`，severity 必须是 Blocker/Critical/Major/Minor/Question 之一），再把数据注入模板的 `<script id="data">` 块并更新 `<title>`。产出为无外部依赖的单文件 HTML，可直接用浏览器打开或分发。

## review.json 结构

```jsonc
{
  "title": "评审报告标题",
  "version": "文档版本",           // 可选
  "scope": "评审范围（章节）",      // 可选
  "verdict": "总体结论（一句）",
  "reason": "结论依据（一段）",
  "business": {                    // 可选，页面"业务理解"
    "summary": "业务理解摘要",
    "objects": [                   // 业务对象与数据关系
      { "name": "对象名", "id": "关键标识", "life": "生命周期/状态", "rel": "依赖关系", "basis": "Stated|Inferred|Missing|Question" }
    ]
  },
  "modules": [                     // 可选，页面"模块评审"的模块说明
    { "name": "模块名", "duty": "职责", "dep": "依赖" }
  ],
  "cross": [                       // 可选，页面"跨模块与一致性"
    { "modules": ["模块A", "模块B"], "text": "跨模块问题描述", "ref": "关联发现编号" }
  ],
  "findings": [                    // 必填
    {
      "id": "RS-01",
      "severity": "Blocker",       // Blocker|Critical|Major|Minor|Question
      "module": "所属模块",
      "type": "问题类型",          // 规则冲突/表述歧义/规则缺失/文字缺陷 等
      "location": "原文位置（章节/行号/短引）",
      "basis": "Stated|Inferred|Missing|Question",
      "title": "问题标题",
      "evidence": "证据与复现",    // 可选
      "impact": "影响与结论",      // 可选
      "question": "待业务确认",    // 可选
      "fix": "建议修改文案",       // 可选，提供后可复制
      "test": "建议验收场景"       // 可选
    }
  ]
}
```

所有字段均需为字符串（`basis`/`severity` 用规定枚举值），数字型内容以字符串表达。

## RS 模式扩展字段（可选）

数仓 RS 检视时，在同一份 `review.json` 中增加可选的 `rs` 对象。旧报告不含该字段时，HTML 不显示“RS 检视”标签页，保持向后兼容。

```jsonc
{
  "rs": {
    "template": {
      "formal": "待提供",              // 正式模板状态
      "sample": "待提供",              // 填写样例状态
      "integrity": "模板完整性待核验",  // 已比对 | 模板完整性待核验
      "materials": "正文可读；附件X待核验",
      "items": [
        { "item": "模板项", "status": "整项缺失|有标题但内容空白|仅写“不涉及”但无原因|已写“不涉及”且理由充分|已有实质内容", "location": "原文位置", "note": "说明" }
      ]
    },
    "keyPoints": [
      { "no": "K1", "name": "对应报告类型", "change": "变化说明或不涉及原因", "location": "原文位置", "activities": ["01","14"], "question": "待确认事项" }
    ],
    "activities": [
      {
        "id": "10.3", "name": "调度变化影响评估", "scope": "ALL",
        "applicability": "适用|不适用且有依据|待确认", "basis": "适用依据",
        "coverage": "满足|部分满足|缺失|待核验", "location": "RS 原文位置",
        "gap": "发现或缺口", "findingId": "RS-01", "tests": ["T-01"]
      }
    ],
    "tests": [
      { "id": "T-01", "change": "关联变更（关键实施点/条款）", "method": "测试方法", "precondition": "前置条件", "input": "输入", "action": "操作", "expected": "可判定预期结果", "findingId": "RS-01" }
    ],
    "pending": [
      { "id": "Q-01", "question": "待确认问题", "background": "背景", "owner": "需要谁确认", "impact": "影响" }
    ],
    "priorityFixes": [
      { "order": "1", "findingId": "RS-01", "severity": "Blocker", "fix": "修复建议", "mustBeforeNext": "进入下一阶段前必须完成的事项" }
    ]
  }
}
```

`rs` 内的 `activities` 对应报告模板 §13 的覆盖明细；`tests` 对应 §14；`pending` 对应 §15；`priorityFixes` 对应 §16。Markdown 与 HTML 必须来自同一份结论。

## 与 Markdown 报告的对应关系

HTML 各标签页与 `report-template.md` 章节一一对应：概览 ↔ §1/§3，业务理解 ↔ §2，模块评审 ↔ §4，跨模块与一致性 ↔ §5/§6，问题清单 ↔ §7，修改文案 ↔ §8，待确认 ↔ §9，测试场景 ↔ §10。同一份评审结论，Markdown 与 HTML 应渲染一致，避免出现两套口径。
