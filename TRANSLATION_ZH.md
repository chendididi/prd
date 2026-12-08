# prd-review 技能 完整中文翻译

> 本文档将本技能全部核心文件逐句翻译为中文，供完整阅读。原件未改动。
> 覆盖范围：`SKILL.md`、`references/*.md`、`report-html/render_report.py`、`report-html/report-template.html`（界面文案）、`agents/openai.yaml`、`examples/review.json`。

---

# 一、SKILL.md（技能入口定义）

## 文件头部（Frontmatter）

- **name**: prd-review → 技能名
- **description**（触发声明）: 深度评审 PRD 与需求文档的业务逻辑。当用户要求对 PRD、需求文档、产品规格、功能提案或业务流程文档进行深度业务评审时使用；触发关键词：PRD评审、需求评审、深度评审PRD、评审需求文档、检查需求完整性、发现需求遗漏/冲突/歧义/不可测试点。聚焦理解业务模式、模块、数据关系、流程、权限、状态、规则，找出错误/遗漏/冲突/歧义/实现风险/不可测试点，输出带修改建议的评审报告；**不要**当作格式或模板合规打分器。
- **license**: MIT

## PRD Review（PRD 评审）

- This skill performs a deep PRD and requirements quality audit. It is for understanding and challenging the business logic in a requirement document, **not for** checking whether a document follows a fixed template.
  → 本技能对 PRD 和需求进行深度的质量审计。目的是**理解并质疑**需求文档中的业务逻辑，而**不是**检查文档是否遵循某个固定模板。

## Core Intent（核心意图）

- Review whether the requirement is correct, clear, consistent, complete, implementable, and testable.
  → 评审需求是否 正确、清晰、一致、完整、可实现、可测试。

- Before criticizing, build a business understanding:（在提出批评前，先建立业务理解：）
  - Business goal and system boundary → 业务目标与系统边界
  - Actors, roles, and permissions → 参与者、角色与权限
  - Business objects and data relationships → 业务对象与数据关系
  - Module responsibilities and module boundaries → 模块职责与模块边界
  - Core workflows and state transitions → 核心流程与状态流转
  - Cross-module dependencies and side effects → 跨模块依赖与副作用
  - Normal, exception, boundary, retry, rollback, and audit rules → 正常 / 异常 / 边界 / 重试 / 回滚 / 审计 规则

- Distinguish explicitly between:（明确区分以下四类：）
  - **Stated**: directly present in the source document → **已陈述**：在源文档中直接写明的
  - **Inferred**: reasonable inference from the document → **推断**：从文档合理推断出来（但未明说）
  - **Missing**: required for implementation or testing but absent → **缺失**：实现或测试所需、但文档没有
  - **Question**: must be confirmed by product/business owner → **待确认**：必须由产品/业务负责人确认

## When To Use（何时使用）

用户要求以下情况时使用本技能：
- Deeply review a PRD or requirement document → 深度评审一份 PRD 或需求文档
- Find business logic errors, omissions, contradictions, or ambiguity → 找出业务逻辑错误、遗漏、矛盾或歧义
- Evaluate module relationships, internal rules, and cross-module flows → 评估模块关系、内部规则和跨模块流程
- Check whether developers and testers can implement and verify the requirement → 检查开发与测试人员能否实现并验证该需求
- Produce detailed modification advice, not just a score → 产出详细的修改建议，而不只是一个分数

- Do not use this as the primary skill when the user only wants grammar cleanup, document formatting, or a fixed delivery checklist review.
  → 当用户只想做语法清理、文档排版或按固定交付清单检查时，**不要**把它作为主要技能使用。

## Required Workflow（必需的工作流程）

### 1. Ingest source material（读取源材料）
- 读取用户提供的文档，**保留章节名和位置**（便于后续引用定位）。
- 对 DOCX/PDF 输入，用合适的文档工具提取文字。
- 记录读不懂的图、外部链接、缺失的附件、或纯图片的流程图。

### 2. Load review framework（装载评审框架）
- 在第一次实质性评审前，读 `references/review-framework.md`。
- 在给发现分类前，读 `references/issue-taxonomy.md`。
- 在写最终报告前，读 `references/report-template.md`。
- 若用户要 HTML 报告，在生成结构化 JSON 和渲染前，读 `references/report-html-guide.md`。
- **只在需要时**读取这些附加参考文件：
  - `references/module-review-template.md`：做单模块评审时用。
  - `references/cross-module-checklist.md`：做模块交互与一致性检查时用。
  - `references/business-rule-checklist.md`：做规则、状态、数据、权限、异常检查时用。
  - `references/requirement-quality-checklist.md`：做清晰性、一致性、优先级、术语、数据定义、歧义检查时用。

### 3. Build business model first（先建立业务模型）
- 总结业务目标、系统边界、参与者、对象、模块、流程、状态、数据依赖与权限。
- 把每个重要点标记为 已陈述 / 推断 / 缺失 / 待确认。
- 若业务模型无法建立，**先报告阻塞点**，再给出详细发现。

### 4. Perform module-level review（执行模块级评审）
- 对每个模块，识别职责、输入、输出、依赖、规则、状态、权限、正常流、异常流、以及缺失的决策。
- 找出内部矛盾、未充分定义的规则、不完备的状态、歧义措辞、测试缺口。
- 检查业务规则是否被显式定义，需求描述是否足够无歧义，能让设计、开发、QA 达成一致理解。

### 5. Perform cross-module review（执行跨模块评审）
- 检查下游使用数据之前，上游是否已存在该数据。
- 检查字段定义、冲突处理、权限、重试、状态名、副作用的**一致性**。
- 检查术语、功能描述、数据定义、优先级标签、优先级标准的一致性。
- 检查一个模块的数据改动是否影响其他模块，以及这些影响是否被写明。

### 6. Assess implementation and testing risk（评估实现与测试风险）
- 找出无法确定性实现的规则。
- 找出从当前文档推导不出验收标准或测试用例的情况。
- 找出外部系统、数据迁移、并发、审计、回滚、安全方面的风险。

### 7. Write findings with fixes（写出带修复建议的发现）
- 每条重要发现都必须包含：为什么重要、影响、具体建议、（有用时）建议的替换/新增文案。
- 不要只说"缺验收标准"；要写出**具体场景**，并给出**可测试的措辞**。
- 把悬而未决的业务决策，放到单独的 "Questions For Product"（待产品确认问题）板块。

### 8. Produce the deliverables（产出交付物）
- 按 `references/report-template.md` 写 Markdown 报告。
- 若用户要 HTML 报告：再生成结构化 `review.json`（schema 见 `report-html-guide.md`），并用 `report-html/render_report.py` 渲染成单文件 HTML。**保持 Markdown 与 HTML 对同一批发现内容一致。**

## Output Expectations（输出期望）

最终报告应对产品、研发、测试三方都是**可执行**的。应包含：
- Overall conclusion: whether the requirement is ready for design/development/testing → 总体结论：该需求是否已准备好进入设计/开发/测试
- Business understanding: concise model of the domain as read from the document → 业务理解：从文档读出的领域简明模型
- Key risks: the highest impact logic, data, permission, or testability risks → 关键风险：影响最大的逻辑、数据、权限、可测试性风险
- Module-level findings → 模块级发现
- Cross-module findings → 跨模块发现
- Detailed findings table → 详细发现表
- Suggested document changes, including suggested wording for high-value fixes → 建议的文档修改，包括对高价值修复的建议措辞
- Questions for product/business owner → 待产品/业务负责人确认的问题
- Suggested test scenarios → 建议的测试场景

- Scoring is optional. If a score is useful, keep it secondary to the findings and rationale.
  → **评分是可选的**。若评分有用，让它作为发现与理由的**次要补充**。

- The default deliverable is the Markdown report. When the user asks for HTML output (e.g. "输出 HTML 报告", "生成可视化的评审报告"), also produce the matching `review.json` and render a single-file HTML report. Keep both views consistent.
  → 默认交付物是 Markdown 报告。当用户要求 HTML 输出（例如"输出 HTML 报告"、"生成可视化的评审报告"）时，同时产出对应的 review.json 并渲染成单文件 HTML 报告；保持两种视图一致。

## Review Discipline（评审纪律）

1. Do not invent facts. Label inferences. → 不要编造事实，要标注推断。
2. Do not stop at template gaps. Find business and rule gaps. → 不要停留在模板缺口的表面，去寻找业务和规则缺口。
3. Do not treat screenshots or diagrams as sufficient when the underlying rules are not specified. → 当底层规则未写明时，不要把截图或图当作充分依据。
4. Do not require a single universal template; adapt the review to the document's domain. → 不要要求一个普适的固定模板；让评审适配文档所属领域。
5. Prefer precise, cited findings over broad criticism. → 宁可要精准、有出处的发现，也不要泛泛的批评。
6. Use source section names, line numbers, headings, or quoted short phrases to locate issues. → 用源文档的章节名、行号、标题或引用的短句来定位问题。
7. Keep the tone firm, specific, and constructive. → 保持语气坚决、具体、有建设性。

---

# 二、references/review-framework.md（深度需求评审框架）

## Review Philosophy（评审理念）

- 评审从"重建需求所描述的业务系统"开始。一份需求可能在形式上很完整，但它仍然是错误的、矛盾的、无法实现或无法测试的。评审者应当去寻找这些更深层的风险。
- 核心问题：
  > 产品负责人、工程师、测试人员和干系人，能否从这份文档读到**同一套理解**，并在**没有任何隐藏假设**的前提下构建出预期行为？

## Business Model To Extract（要提取的业务模型）

| 模型域 | 要识别的内容 |
|--------|-------------|
| 业务目标 | 系统或功能为何存在、应达成什么结果 |
| 范围 | 包含的能力、不包含的能力、假设 |
| 参与者 | 人类用户、管理员、操作员、外部系统、定时任务 |
| 业务对象 | 核心实体、标识符、生命周期、归属、唯一性 |
| 模块 | 功能区域、职责、边界 |
| 数据关系 | 父子关系、依赖、派生、同步、归属 |
| 工作流 | 主路径、分支点、重试、失败路径、完成标准 |
| 状态 | 实体状态、流转触发、终态、非法流转 |
| 权限 | 谁可查看、创建、更新、删除、审批、覆盖、导出 |
| 副作用 | 通知、日志、外部调用、数据传播、缓存失效 |
| 审计与恢复 | 可追溯性、历史、回滚、补偿、人工修复 |

对每个重要的模型陈述，标记为：
- **Stated（已陈述）**：文档中直接写明。
- **Inferred（推断）**：从上下文看似合理，但未明说。
- **Missing（缺失）**：必需但缺失。
- **Question（待确认）**：无法确定，需要决策。

## Review Passes（评审扫描遍次）

### 1. Structural Pass（结构扫描）
检查文档是否有足够材料理解产品：背景与目标、范围与非范围、模块描述、工作流、业务规则、数据规则、权限、异常处理、验收标准。
> 这一遍不是最终评审，只揭示"深入评审是否有足够输入"。

### 2. Module Pass（单模块扫描）
孤立地评审每个模块：
- 模块解决什么问题？
- 需要什么输入？
- 产生什么输出或副作用？
- 拥有哪些对象？
- 依赖哪些其他模块？
- 增删改查由什么规则支配？
- 哪些参与者能操作它？
- 可能有哪些异常？
- 成与败如何被验证？

### 3. Cross-Module Pass（跨模块扫描）
评审模块间交互：
- 每个下游依赖是否都有上游生产者？
- 名称和标识符是否一致使用？
- 冲突与覆盖规则是否跨模块一致？
- 状态是否跨模块连贯流转？
- 副作用与传播规则是否明确？
- 用户能否通过多条路径进入同一操作，却得到不同结果？
- 权限是否在所有入口被一致强制？

### 4. Requirement Clarity And Consistency Pass（需求清晰性与一致性扫描）
评审需求能否被产品、设计、工程、QA、干系人一致理解：
- 业务规则是否明确定义而非仅暗示？
- 术语是否跨章节一致使用？
- 功能描述在概览、流程、UI、规则、验收中是否一致？
- 数据定义是否跨模块统一？
- 优先级标签与优先级标准是否定义且一致使用？
- 是否存在相互矛盾的需求？
- 每条需求是否足够无歧义，可供设计、开发、测试？
> 使用 `requirement-quality-checklist.md` 做详细检查。

### 5. Rule Completeness Pass（规则完整性扫描）
逐条评估业务规则：
- 触发条件
- 前置条件
- 主路径动作
- 失败分支
- 边界条件
- 幂等性
- 并发行为
- 数据持久化
- 审计日志
- 用户可见的反馈
- 可测试性

### 6. Risk Pass（风险扫描）
识别会造成错误实现、生产缺陷或项目延期的风险：
- 歧义需求
- 缺失的产品决策
- 冲突的业务逻辑
- 数据损坏或不一致
- 安全与权限漏洞
- 外部依赖假设
- 迁移或兼容性缺口
- 缺失可观测性/审计
- 不可测试的验收标准

## Evidence Standard（证据标准）

每条重要发现都应引用文档中的证据：
- 章节标题
- 行号（如可用）
- 表格行或字段名
- 源文档的短句
- 截图/图引用（若文字不可得）

避免长引用，只用短句作为锚点。

## Recommended Review Depth（推荐的评审深度）

对长文档，优先级排序：
1. 核心业务流程
2. 数据归属与依赖
3. 权限与安全边界
4. 冲突、覆盖、重试、回滚、删除规则
5. 验收与测试缺口
6. 措辞与格式问题

---

# 三、references/issue-taxonomy.md（问题分类学）

## Severity（严重度）

| 严重度 | 含义 |
|--------|------|
| Blocker（阻塞） | 因核心规则、范围决策、数据模型或工作流缺失或矛盾，需求**不能安全进入设计或开发**。 |
| Critical（严重） | 很可能导致错误实现、数据错误、安全风险、主流程失败或重大返工。 |
| Major（主要） | 很可能导致歧义、实现不一致、测试覆盖缺口或不可忽略的返工。 |
| Minor（次要） | 局部措辞、术语、格式或清晰度问题，不影响对主行为的理解。 |
| Question（待决） | 需要产品/业务决策，评审者不应猜测。 |

## Issue Types（问题类型）

| 类型 | 何时使用 |
|------|----------|
| 业务逻辑错误 | 所述规则错误、不可能实现或与预期业务结果矛盾。 |
| 规则冲突 | 两条或以上规则产生不兼容的行为。 |
| 规则缺失 | 必要的条件、分支、边界或结果缺失。 |
| 表述歧义 | 存在多种合理解释。 |
| 数据关系缺口 | 实体关系、归属、唯一性、同步或生命周期不清晰。 |
| 状态缺口 | 状态值、流转、非法状态或终态缺失或不一致。 |
| 权限缺口 | 角色、授权、可见性、覆盖或敏感操作控制缺失或不一致。 |
| 异常缺口 | 失败路径、重试、超时、取消、回滚或补偿缺失。 |
| 跨模块不一致 | 不同模块对同一概念使用不同名称、规则、状态或副作用。 |
| 外部依赖缺口 | 另一个系统、API、环境或人工流程的必要行为不清晰。 |
| 可测试性缺口 | QA 无法推导出确定性的测试或预期结果。 |
| 实现风险 | 需求遗留了架构、并发、性能、迁移或运维风险未解决。 |
| 文字缺陷 | 错别字、表述不清、重复句或误导性术语。 |

## Finding Format（发现字段格式）

| 字段 | 指引 |
|------|------|
| ID | 稳定标识，如 `BR-CR-001` |
| 严重度 | 阻塞 / 严重 / 主要 / 次要 / 待决 |
| 类型 | 上述问题类型之一 |
| 模块 | 受影响模块，或"跨模块" |
| 位置 | 章节、行、表格或源短语 |
| 发现 | 具体问题 |
| 为什么重要 | 业务、实现、数据、安全或 QA 影响 |
| 建议 | 具体修复方向 |
| 建议文案 |（可选）可直接粘贴的措辞 |
| 测试场景 |（可选）QA 应覆盖的测试场景 |

## Severity Calibration（严重度校准）

出现以下情况时**升级**严重度：
- 问题影响主用户流程。
- 问题可能损坏或丢失数据。
- 问题可能绕过权限或泄露敏感数据。
- 工程师无法做出确定性实现决策。
- QA 无法验证该行为。
- 多个模块依赖这条不明确的规则。

出现以下情况时**降级**严重度：
- 问题是局部的且解释明显。
- 不影响实现行为。
- 纯编辑性问题。

---

# 四、references/module-review-template.md（单模块评审模板）

对每个重要功能模块使用本模板。

## Module Summary（模块摘要）

| 字段 | 说明 |
|------|------|
| 模块名 | 来自文档的名称 |
| 职责 | 模块拥有什么 |
| 参与者 | 谁使用或操作它 |
| 业务对象 | 被创建、查看、更新、删除、导入、导出的对象 |
| 输入 | 用户输入、上游数据、外部系统数据 |
| 输出 | 记录、状态变化、任务、通知、外部调用 |
| 依赖 | 模块、服务、参考数据、配置 |
| 下游影响 | 影响的其他模块或系统 |

## Internal Rule Checks（内部规则检查）

检查：
- 增删改查规则
- 必填字段与校验
- 标识符唯一性
- 状态变化
- 搜索/过滤规则
- 冲突检测
- 权限约束
- 批量操作
- 错误处理与用户提示
- 审计要求
- 数据保留或历史

## Review Questions（评审问题）

- 模块边界是否清晰？
- 模块是否拥有它修改的数据？
- 所有操作是否只对允许的角色开放？
- 校验规则是否完整且一致？
- 每个决策的所有分支是否都被描述？
- 失败与重试是否被指明？
- 在行为取决于用户消息的地方，用户消息是否被指明？
- QA 能否从描述写出确定性测试？

## Module Finding Output（模块发现的输出）

对每个模块输出：
1. 对模块的理解。
2. 从文档提取的关键规则。
3. 发现的问题。
4. 缺失的决策。
5. 建议的修改。
6. 建议的测试场景。

---

# 五、references/cross-module-checklist.md（跨模块检查清单）

在模块级评审之后使用本清单。**很多严重需求缺陷只有在模块被连接起来时才显露。**

## Data Dependency（数据依赖）

- 每个被消费的对象是否都有明确的生产者？
- 对象创建顺序是否清晰？
- 依赖是强制的还是可选的？
- 上游数据缺失时会发生什么？
- 哪个模块是"真源"（source of truth）？
- 派生值是被重新计算、复制还是引用？
- 更新是否传播到依赖模块？
- 删除、覆盖、导入是否在下游得到反映？

## Identifier And Terminology Consistency（标识符与术语一致性）

- 同一字段名在任何地方都是同一含义。
- 同一对象没有被不同模块用不同名称称呼。
- 示例和占位符不与真实格式冲突。
- ID、代码、序列号、VIN、MAC、SEID、用户 ID、任务 ID、批次 ID 的唯一性范围清晰。

## Conflict Handling（冲突处理）

对比创建、编辑、导入、转移、重试、覆盖流程中的规则：
- 什么算冲突？
- 一个匹配字段就够，还是所有标识符都必须匹配？
- 零个、一个、多个冲突时分别发生什么？
- 谁能覆盖？
- 覆盖是新建记录还是更新现有记录？
- 旧值是否保留用于审计？
- 下游绑定是否被更新？

## State And Lifecycle（状态与生命周期）

- 状态名是否跨模块共享？
- 流转触发是否明确？
- 非法流转是否被阻止？
- 终态是否已定义？
- 重试与取消是否可能？
- 部分成功状态是否被处理？
- 失败的子任务是否可恢复？

## Permission And Entry Points（权限与入口）

- 同一操作是否可通过多个页面、API、导入或后台任务进入？
- 所有入口是否强制同一套权限与校验规则？
- 仅管理员操作是否被清晰标注？
- 敏感数据是否被掩码或限制？
- 特权操作是否要求审计日志？

## External Systems（外部系统）

- 哪个外部系统接收数据？
- 调用是同步还是异步？
- 超时或失败时发生什么？
- 重试是自动还是手动？
- 是否需要幂等？
- 用户如何被告知？
- 如何对账？

## Testing Across Modules（跨模块测试）

- QA 能否创建真实的端到端数据？
- 上游前置条件是否被记录？
- 负向场景是否可测试？
- 能否执行数据清理或回滚？
- 集成成功/失败信号是否可观测？

---

# 六、references/business-rule-checklist.md（业务规则检查清单）

用于逐条评估规则。

## Rule Anatomy（规则构成）

一条完整业务规则通常包含：

| 部分 | 问题 |
|------|------|
| 触发 | 规则何时运行？ |
| 参与者 | 谁或什么发起它？ |
| 前置条件 | 什么必须已经为真？ |
| 输入 | 需要什么数据？ |
| 校验 | 什么让输入有效或无效？ |
| 成功行为 | 成功后变化了什么？ |
| 失败行为 | 校验或执行失败时发生什么？ |
| 用户反馈 | 用户看到什么消息或状态？ |
| 副作用 | 影响哪些其他记录、模块或系统？ |
| 审计 | 必须记录什么？ |
| 重复行为 | 同一操作重复时怎么办？ |
| 并发 | 两个用户/任务同时操作时怎么办？ |
| 边界 | 最小/最大、空、重复、过期、锁定、缺失、部分等情形 |
| 测试基准 | QA 如何验证其通过或失败正确？ |

## Common Missing Rule Areas（常见的规则缺失区域）

### 校验
必填字段、格式、长度、允许字符、唯一性、参考数据有效性、跨字段依赖、时间有效性

### 权限
查看、创建、编辑、删除、导出/下载、导入、覆盖、重试、重置/解绑、审批、配置

### 错误处理
空结果、重复数据、多冲突、外部 API 失败、超时、部分成功、非法状态、过期令牌/验证码、账号锁定、权限不足

### 数据完整性
真源、事务边界、原子性、幂等、回滚、补偿、历史保留、审计日志、对账

### 安全
认证、授权、敏感操作二次认证、锁定、限流、反枚举、数据掩码、最小权限、管理员覆盖审计

## Suggested Acceptance Criteria Pattern（建议的验收标准模式）

对重要规则，建议可测试的验收标准，采用 Given-When-Then 形式：
```text
Given（给定）[前置条件]
When（当）[参与者/动作/输入]
Then（那么）[预期系统行为]
And（并且）[数据/状态/副作用]
And（并且）[用户可见反馈]
```
对数据操作，包含：
```text
- 现有数据条件
- 操作
- 预期记录变化
- 预期冲突行为
- 预期审计/历史
- 预期下游影响
```

---

# 七、references/requirement-quality-checklist.md（需求质量检查清单）

用于显式评估需求的清晰性与一致性，是业务规则、模块、跨模块清单的补充。

## Business Rule Clarity（业务规则清晰性）

检查每条重要业务规则是否都有：
- 清晰的触发条件
- 前置条件与适用角色
- 输入数据与校验标准
- 成功行为与结果状态/数据变化
- 失败行为与用户可见反馈
-（相关处）异常、边界、重试、回滚、补偿规则
- 可观测的验收标准或测试基准

当一条规则只被截图、流程图、UI 标签、示例或局部段落暗示，而未陈述为确定性行为时，标记为一条发现。

## Consistency Checks（一致性检查）

### 术语一致性
- 同一业务对象在全文用同一名称。
- 同义词要么避免，要么在术语表中定义。
- 缩写、代码、ID、状态、角色、模块、字段名含义稳定。
- UI 标签、API/数据名称、业务术语不会静默指向不同概念。

### 功能描述一致性
- 同一功能在概览、流程、UI、规则、验收各节行为一致。
- 一个模块声明的规则不被另一模块、入口或异常流否定。
- 创建、编辑、导入、转移、重试、覆盖、删除、下载遵循一致逻辑，除非差异被显式说明理由。
- 截图、流程图与文字描述同一行为。

### 数据定义一致性
- 每个字段有一个定义、一个格式、一个来源、一个归属、必填/选填状态、一个唯一性范围。
- 用户 ID、角色 ID、任务 ID、批次 ID、SN、MAC、VIN、SEID、订单 ID、客户 ID、设备 ID 等标识符不被复用为不同含义。
- 派生字段与复制字段标识其真源。
- 数据示例与声明的格式和校验规则一致。

### 优先级一致性
- 优先级标签在使用前定义，如 P0/P1/P2、Must/Should/Could、或 高/中/低。
- 同一优先级级别在跨模块意味着同样的紧急度与交付预期。
- 优先级与业务紧要度、依赖、发布范围、验收预期一致。
- 优先级不与声明的范围、路线图或依赖顺序冲突。
- 可选功能不被描述为发布阻塞项，除非显式说明理由。

### 矛盾检测（Contradiction Detection）
在以下之间寻找矛盾：
- 业务目标与详细规则
- 主流程与异常流程
- 模块描述与跨模块行为
- 权限规则与可用 UI 操作
- 数据创建规则与数据导入/转移规则
- 状态定义与允许的动作
- 验收标准与功能描述
- 文字描述与图/截图

## Ambiguity Checks（歧义检查）

需求在两个合理读者能以不同方式实现或测试时即为歧义。检查：
- 模糊动词：支持、处理、优化、改善、管理、处理、同步、校验、正常、异常。
- 未定义阈值：快速、大量、近期、频繁、超时、重试几次。
- 未指明参与者：系统、用户、管理员、操作员、平台、后台。
- 未指明对象：数据、记录、任务、状态、结果、配置。
- 未指明时机：之后、之前、完成时、最终、周期性地。
- 未指明范围：所有、部分、当前环境、目标环境、相关数据。
- 未指明冲突行为：覆盖、跳过、合并、阻止、重试、人工处理。
- 未指明权限：谁能查看、创建、编辑、删除、下载、导入、转移、覆盖、重试、审批。

对每条歧义发现，包含：
- 相互竞争的解读
- 歧义为何重要
- 建议的决策或措辞
- 一条可测试的验收标准

## Output Guidance（输出指引）

当质量问题显著时，在报告中包含专门一节：
```markdown
## 需求清晰性与一致性
| 检查项 | 结论 | 关键问题 | 建议 |
|--------|------|----------|------|
| 业务规则 | | | |
| 术语 | | | |
| 功能一致性 | | | |
| 数据定义 | | | |
| 优先级 | | | |
| 矛盾 | | | |
| 歧义 | | | |
```

---

# 八、references/report-template.md（报告模板）

用此结构写最终评审报告。当用户要求的格式不同时调整标题。

```markdown
# 需求业务深度评审报告

## 1. 总体结论
- 评审对象：
- 评审范围：
- 是否建议进入设计/开发/测试：
- 最大风险：
- 优先修复项：

## 2. 业务理解
### 2.1 业务目标
| 类型 | 内容 |
|------|------|
| 已陈述 | |
| 推断 | |
| 缺失 | |
| 待确认 | |

### 2.2 业务对象与数据关系
| 对象 | 含义 | 关键标识 | 来源/归属模块 | 依赖关系 | 生命周期/状态 |
|------|------|----------|----------------|----------|---------------|

### 2.3 模块地图
| 模块 | 职责 | 上游依赖 | 下游影响 | 关键风险 |
|------|------|----------|----------|----------|

### 2.4 核心流程
- 流程 1：
- 流程 2：

## 3. 核心风险摘要
| 风险 | 影响 | 优先级 | 建议 |
|------|------|--------|------|

## 4. 模块级评审
### 4.x 模块名称
**理解：**
**关键规则：**
**发现的问题：**
**建议修改：**
**建议测试场景：**

## 5. 跨模块问题
| ID | 严重程度 | 涉及模块 | 问题 | 影响 | 建议 |
|----|----------|----------|------|------|------|

## 6. 需求清晰性与一致性
| 检查项 | 结论 | 主要问题 | 建议 |
|--------|------|----------|------|
| 业务规则是否清晰定义 | | | |
| 术语使用是否一致 | | | |
| 功能描述是否前后一致 | | | |
| 数据定义是否统一 | | | |
| 优先级定义是否一致 | | | |
| 是否存在相互矛盾的需求 | | | |
| 需求描述是否无歧义 | | | |

## 7. 详细问题清单
| ID | 严重程度 | 类型 | 模块 | 位置 | 问题 | 为什么重要 | 修改建议 |
|----|----------|------|------|------|------|------------|----------|

## 8. 建议补充/修改文案
### 8.x 文案标题
建议插入位置：
```text
建议文案
```

## 9. 待产品确认问题
| ID | 问题 | 背景 | 可选决策 | 影响 |
|----|------|------|----------|------|

## 10. 建议测试场景
| 模块 | 场景 | 前置条件 | 操作 | 期望结果 |
|------|------|----------|------|----------|
```

## Writing Guidance（写作指引）

- 把最重要的风险放在靠前位置。
- 不要把阻塞项只埋在长表格里。
- 使用源文档的具体模块名。
- 提议措辞时，使其具体到可直接粘贴进 PRD。
- 若文档很大，对低风险模块做摘要，对高风险模块深入。

---

# 九、references/report-html-guide.md（HTML 报告输出指南）

评审完成后，可将结构化结果渲染成**单文件、可交互的 HTML 报告**（概览、业务理解、模块评审、跨模块、问题清单、修改文案、待确认、测试场景 八个标签页，支持按模块/严重程度筛选）。

## 推荐流程

评审完成后**并行产出两份产物，保持内容一致**：
1. **Markdown 报告**（按 `report-template.md`）——便于阅读与粘贴进文档系统。
2. **结构化 JSON** `review.json`——驱动 HTML 渲染，也便于后续复用。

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

脚本会校验 JSON（顶层必填 `title/verdict/reason/findings`，每条发现必填 `id/severity/module/type/title`，severity 必须是 Blocker/Critical/Major/Minor/Question 之一），再把数据注入模板的 `<script id="data">` 块并更新 `<title>`。产出为**无外部依赖的单文件 HTML**，可直接用浏览器打开或分发。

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

## 与 Markdown 报告的对应关系

HTML 各标签页与 `report-template.md` 章节一一对应：概览 ↔ §1/§3，业务理解 ↔ §2，模块评审 ↔ §4，跨模块与一致性 ↔ §5/§6，问题清单 ↔ §7，修改文案 ↔ §8，待确认 ↔ §9，测试场景 ↔ §10。同一份评审结论，Markdown 与 HTML 应渲染一致，避免出现两套口径。

---

# 十、report-html/render_report.py（渲染脚本）

> 本脚本把 review.json 渲染成单文件 HTML 报告。
> 用法：python render_report.py review.json review-report.html [report-template.html]
> 模板默认取本脚本同目录下的 report-template.html。

核心逻辑（直译）：
1. 校验 JSON：顶层必须有 `title/verdict/reason/findings`；每条 finding 必须有 `id/severity/module/type/title`；severity 必须是 Blocker/Critical/Major/Minor/Question 之一。缺了即报错退出。
2. 把整个 data JSON 用 `json.dumps(..., ensure_ascii=False).replace("</", "<\\/")` 序列化（转义 `</` 防止突破 `<script>` 标签）。
3. 用正则把序列化后的 JSON 注入模板的 `<script id="data" type="application/json">...</script>` 块。
4. 用正则把 `<title>` 替换为报告的 title。
5. 写输出文件，并打印"已生成 xxx（共 N 条发现）"。

---

# 十一、report-html/report-template.html（HTML 模板界面文案）

> 这是渲染后的单文件 HTML 的界面文字（用户实际看到的），翻译如下。

- 页面标题：PRD 评审报告
- 侧栏分组：模块 / 严重程度
- 严重程度中文标签：Blocker→阻塞，Critical→严重，Major→主要，Minor→次要，Question→待决
- 证据标记中文：Stated→原文明示，Inferred→合理推断，Missing→缺失，Question→待确认
- 清晰性相关类型：规则冲突、表述歧义、规则缺失、文字缺陷
- 八个标签页：概览 / 业务理解 / 模块评审 / 跨模块与一致性 / 问题清单 / 修改文案 / 待确认 / 测试场景
- 概览页组件：结论（verdict）、发现总数、严重程度分布（环形图）、模块分布（条形图）、问题类型、优先修复项（Blocker/Critical）
- 业务理解页：业务理解、业务对象与数据关系（表：对象/标识/生命周期/关系/证据）+ 证据标记说明（原文明示：能定位到条款；合理推断：写明依据，不直接当作系统规则；缺失：缺哪条规则、哪项实现或测试无法确定；待确认：需要业务回答的具体问题）
- 模块评审页：按模块列出发现（含严重度徽章、编号、标题、影响）
- 跨模块与一致性页：跨模块问题 + 需求清晰性与一致性（含规则冲突/表述歧义/规则缺失/文字缺陷）
- 问题清单页：详细问题清单表格（表头：编号/等级/问题/类型/模块/原文位置）
- 修改文案页：列出带建议文案的发现，提供"复制文案"按钮
- 待确认页：待产品确认的问题表（表头：编号/等级/需要确认的问题/相关发现）
- 测试场景页：建议测试场景表（表头：编号/模块/场景与预期结果/相关发现）
- 抽屉（详情弹层）：证据与复现、影响与结论、待业务确认、建议修改文案（含复制按钮）、验收场景；关闭、Esc 关闭
- 过滤提示：当前筛选：xxx；清除筛选
- 空态文案："当前筛选下没有内容。" / "暂未提供模块说明" / "报告没有提供业务理解。" / "没有发现。" / "没有跨模块问题。" / "当前筛选下没有建议文案。" / "报告里没有发现项。请用 render_report.py 把 review.json 写入本模板。"

---

# 十二、agents/openai.yaml（Agent 定义）

- **display_name**: PRD 深度评审
- **short_description**: 深入理解 PRD 和需求文档，发现业务规则、模块关系、异常流程与可测试性问题。
- **default_prompt**: 使用 prd-review 深度评审当前需求文档。请先理解业务模式、模块功能、数据关系和模块间规则，再指出错误、遗漏、冲突、歧义和不可测试问题，并给出详细修改建议和建议补充文案。

---

# 十三、examples/review.json（示例：订单日报数仓需求评审）

> 顶层字段与中文含义：
- title（标题）：订单日报数仓需求说明（RS）评审报告
- version（版本）：RS v1.3（虚构示例）
- scope（评审范围）：§2 日报指标、§3 导出、§4 验收
- verdict（总体结论）：指标口径确定前，暂不建议进入开发
- reason（结论依据）：日报指标与验收基准对"归日"规定了互斥的日期字段，核心口径无法定案；退款重试规则还可能造成重复扣减。其余问题可与设计并行处理。

- business.objects（业务对象）：
  1. 订单，标识 order_id，生命周期"已创建 → 支付成功 → 已退款"，关系"一个订单对应零到多笔退款"，证据=已陈述
  2. 退款，标识 refund_id，生命周期"申请 → 重试 → 成功/失败"，关系"属于一个订单，是否允许部分退款原文未说明"，证据=推断
  3. 日报指标，标识 metric_date + metric_name，生命周期"每日生成；迟到数据与重跑是否改写历史未说明"，关系"由订单与退款汇总而来"，证据=缺失

- modules（模块）：
  - 日报指标：按日汇总订单数与金额，依赖 订单、退款
  - 退款扣减：退款后调整指标，依赖 日报指标
  - 导出：按筛选条件导出明细，依赖 日报指标
  - 通知：日报生成后发送通知，依赖 日报指标

- cross（跨模块问题）：[日报指标, 验收] 指标按支付成功日归日，验收基准按创建日归日，上下游口径在交接处失效。关联 RS-01。

- findings（发现，逐条）：
  - **RS-01**（Blocker，规则冲突，模块=日报指标，位置 §2.1/§4.1，证据=已陈述）：日报指标与验收基准的归日字段互斥。影响：开发即使准确实现日报规则也无法通过原定验收。待确认：日报要回答"哪天支付成功了多少单"，还是"哪天创建的订单最终有多少支付成功"？建议：在指标定义处写入"订单按【已确认的日期字段】和【业务时区】归日"。测试：用跨日订单（5月1日23:58创建、5月2日00:02支付）。
  - **RS-02**（Critical，异常处理缺口，模块=退款扣减，位置 §2.4，证据=缺失）：允许退款重试，但扣减规则没有幂等约束。影响：超时重试可能让同一笔退款被扣减两次。待确认：渠道侧对同一退款单号的幂等窗口是多久？建议：以 refund_id 作为唯一去重键，同一 refund_id 只扣减一次。测试：同一 refund_id 连续推送两次，日报只扣减一次。
  - **RS-03**（Major，表述歧义，模块=导出，位置 §3.2，证据=推断）：导出时筛选范围有两种合理解释（当前页 vs 当前筛选下全部结果）。影响：开发与测试各取一种理解，返工和验收遗漏。建议：导出范围为当前筛选条件下全部记录，单次上限【N】行。测试：筛选结果共3页，点导出，文件行数等于筛选结果总数。
  - **RS-04**（Minor，文字缺陷，模块=日报指标，位置 §4.2 表头，证据=已陈述）：验收表头沿用旧字段名（下单日期 vs 创建日期）。影响：只影响阅读。建议：表头统一为"创建日期"。
  - **RS-05**（Question，规则缺失，模块=通知，位置 §5，证据=待确认）：非工作日是否发送日报通知未定。影响：证据不足以代替业务作答。待确认：非工作日是否发送？若发送是否沿用同一收件人？建议：日报通知在【工作日/每日】发送。测试：周六日报生成后，按确认的规则检查通知是否发送。

---

# 全文完

> 至此，`prd-review` 技能的全部文件已完成中文翻译。下一步可从 `SKILL.md` 开始逐步讲解各文件的原理与用法。
