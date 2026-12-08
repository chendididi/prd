---
name: prd-review
description: "深度评审 PRD 与需求文档的业务逻辑，支持通用 PRD 与数仓 RS 两种模式。Use when the user asks for deep business review of PRDs, requirement documents, product specs, feature proposals, or business process docs；触发关键词：PRD评审、需求评审、深度评审PRD、评审需求文档、检查需求完整性、发现需求遗漏/冲突/歧义/不可测试点、数仓RS检视、RS评审、需求传递文档检视。聚焦理解业务模式、模块、数据关系、流程、权限、状态、规则，找出错误/遗漏/冲突/歧义/实现风险/不可测试点，输出带修改建议的评审报告；不要当作格式或模板合规打分器。数仓 RS 模式额外按六类关键实施点、18 项标准活动与 8 类测试方法输出覆盖明细。"
license: MIT
---

# PRD Review

This skill performs a deep PRD and requirements quality audit. It is for understanding and challenging the business logic in a requirement document, not for checking whether a document follows a fixed template.

## Core Intent

Review whether the requirement is correct, clear, consistent, complete, implementable, and testable.

Before criticizing, build a business understanding:

- Business goal and system boundary
- Actors, roles, and permissions
- Business objects and data relationships
- Module responsibilities and module boundaries
- Core workflows and state transitions
- Cross-module dependencies and side effects
- Normal, exception, boundary, retry, rollback, and audit rules

Distinguish explicitly between:

- **Stated**: directly present in the source document
- **Inferred**: reasonable inference from the document
- **Missing**: required for implementation or testing but absent
- **Question**: must be confirmed by product/business owner

## When To Use

Use this skill when the user asks to:

- Deeply review a PRD or requirement document
- Find business logic errors, omissions, contradictions, or ambiguity
- Evaluate module relationships, internal rules, and cross-module flows
- Check whether developers and testers can implement and verify the requirement
- Produce detailed modification advice, not just a score

Do not use this as the primary skill when the user only wants grammar cleanup, document formatting, or a fixed delivery checklist review.

## RS Review Mode（数仓 RS 检视模式）

RS（Requirement Specification / 需求传递文档）指业务或产品交给数仓开发、测试的需求传递文档。通用 PRD 继续走原流程；当用户明确要求“数仓 RS 检视 / RS 评审 / 需求传递文档检视”，或文档以数仓实施为主（报告类型、数据流、模型、ETL、调度、DQ、血缘、初始化）时，进入本模式。

### 模式触发

- 用户要求检视数仓 RS、需求传递文档、需求传递单。
- 用户提到“RS 检视”“RS 评审”“按 18 项标准活动检视”。
- 文档内容以数仓实施为主。

### 规则入口

- `references/rs-template.md`：RS 正式模板与填写样例（已按示例主题打好样）、文档骨架、字段清单、L 编码映射、结构检视清单。
- `references/rs-review-rules.md`：RS 结构、六类关键实施点、18 项标准活动、覆盖明细、三个判断。
- `references/rs-test-methods.md`：8 类测试方法与测试要点写法。
- 继续复用 `references/review-framework.md`、`references/issue-taxonomy.md`、`references/report-template.md`。

### 执行顺序（不得跳步）

1. 读取 RS 正文和可读附件，记录文档版本、章节、表格行及材料范围。
2. 检视 RS 结构和填写情况。
3. 从全文提取六类关键实施点，识别实际变更及系统范围。
4. 逐项判断 18 项标准活动是否适用；对适用活动，检查每一条具体标准。
5. 双向核对关键实施点和详细设计，再检查跨模块、上下游、消费方及结账影响。
6. 将关键实施点、适用活动和风险映射到测试要点。
7. 输出覆盖明细、问题清单、待业务确认事项，以及是否可进入设计、开发或测试的结论和理由。

### 关键约束

- 正式模板与填写样例已固化在 `references/rs-template.md`（按示例主题打好样）。按模板逐项比对章节、表格、字段；模板自身缺陷（编号重复、L 编码两套映射、`XXX`/`省略` 占位）不归咎于被检 RS，但 RS 沿用缺陷要记录。模板不可用或用户指定其他模板时，标注“模板完整性待核验”，继续检查可见空项；填写样例只能用于理解填写深度，不能定义必填项。
- 附件不可读时标注“材料待核验”，不把未读到的内容判定为文档缺失。
- 分开记录“适用性 / 条款覆盖 / 问题严重度”三个判断。
- 覆盖明细必须能反查：关键实施点 → 活动/条款编号 → 适用依据 → RS 原文位置 → 发现或缺口 → 问题 ID → 测试要点。
- 同一根因使用同一问题 ID，可被多个条款引用。
- 血缘第 2 条原文为“核算规则变化需要”，内容未写完，标记“标准待补全”，仅暂缓该子条款判定。
- 报告增加 RS 专用章节（见 `report-template.md`）；HTML 报告复用同一份 `review.json`，通过可选 `rs` 字段渲染。

## Required Workflow

1. **Ingest source material**
   - Read the user-provided document(s), preserving section names and locations.
   - For DOCX/PDF inputs, extract text with the appropriate document tooling.
   - Note unreadable diagrams, external links, missing attachments, or image-only flowcharts.

2. **Load review framework**
   - Read `references/review-framework.md` before the first substantive review.
   - Read `references/issue-taxonomy.md` before classifying findings.
   - Read `references/report-template.md` before writing the final report.
   - If the user wants an HTML report, read `references/report-html-guide.md` before producing the structured JSON and rendering.
   - If the request is a data-warehouse RS review, also read `references/rs-template.md`, `references/rs-review-rules.md` and `references/rs-test-methods.md`, and follow the RS execution order above.
   - Read additional reference files only when needed:
     - `references/module-review-template.md` for per-module review.
     - `references/cross-module-checklist.md` for module interaction and consistency checks.
     - `references/business-rule-checklist.md` for rules, states, data, permission, and exception checks.
     - `references/requirement-quality-checklist.md` for clarity, consistency, priority, terminology, data definition, and ambiguity checks.

3. **Build business model first**
   - Summarize the business goal, system boundary, actors, objects, modules, flows, states, data dependencies, and permissions.
   - Mark each important point as Stated, Inferred, Missing, or Question.
   - If the business model cannot be built, report blockers before issuing detailed findings.

4. **Perform module-level review**
   - For each module, identify responsibilities, inputs, outputs, dependencies, rules, states, permissions, normal flow, exception flow, and missing decisions.
   - Find internal contradictions, underspecified rules, incomplete states, ambiguous wording, and test gaps.
   - Check whether business rules are explicitly defined and whether requirement descriptions are unambiguous enough for design, development, and QA.

5. **Perform cross-module review**
   - Check whether upstream data exists before downstream use.
   - Check consistency of field definitions, conflict handling, permissions, retries, status names, and side effects.
   - Check consistency of terminology, feature descriptions, data definitions, priority labels, and priority criteria.
   - Check whether data changes in one module affect other modules and whether those effects are specified.

6. **Assess implementation and testing risk**
   - Identify rules that cannot be implemented deterministically.
   - Identify acceptance criteria or test cases that cannot be derived from the current document.
   - Identify external system, data migration, concurrency, audit, rollback, and security risks.

7. **Write findings with fixes**
   - Every important finding must include why it matters, impact, specific recommendation, and a suggested replacement/addition when useful.
   - Do not merely say "missing acceptance criteria"; name the concrete scenario and propose testable wording.
   - Put open business decisions into a separate "Questions For Product" section.

8. **Produce the deliverables**
   - Write the Markdown report per `references/report-template.md`.
   - If the user wants an HTML report, also build a structured `review.json` (schema in `references/report-html-guide.md`) and render it to a single-file HTML via `report-html/render_report.py`. Keep the Markdown and HTML views of the same findings consistent.
   - Reference each finding's `location` (section/line/short quote) in both deliverables.

## Output Expectations

The final report should be actionable for product, engineering, and QA.

Include:

- Overall conclusion: whether the requirement is ready for design/development/testing.
- Business understanding: concise model of the domain as read from the document.
- Key risks: the highest impact logic, data, permission, or testability risks.
- Module-level findings.
- Cross-module findings.
- Detailed findings table.
- Suggested document changes, including suggested wording for high-value fixes.
- Questions for product/business owner.
- Suggested test scenarios.

For RS mode, additionally include: RS structure check result, six key implementation points, 18-activity applicability and subclause coverage detail, test coverage, pending business confirmations, and priority fixes.

Scoring is optional. If a score is useful, keep it secondary to the findings and rationale.

The default deliverable is the Markdown report. When the user asks for HTML output (e.g., "输出 HTML 报告", "生成可视化的评审报告"), also produce the matching `review.json` and render a single-file HTML report with `report-html/render_report.py` (see `references/report-html-guide.md`). Keep both views consistent.

## Review Discipline

- Do not invent facts. Label inferences.
- Do not stop at template gaps. Find business and rule gaps.
- Do not treat screenshots or diagrams as sufficient when the underlying rules are not specified.
- Do not require a single universal template; adapt the review to the document's domain.
- Prefer precise, cited findings over broad criticism.
- Use source section names, line numbers, headings, or quoted short phrases to locate issues.
- Keep the tone firm, specific, and constructive.
