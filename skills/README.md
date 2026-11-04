# skills

Claude Code **技能（Skills）** 目录。技能是挂载在 Claude Code 中的 AI 辅助能力，通过关键词触发，由 `SKILL.md` 定义工作流和行为规则。

## 技能列表

| 技能 | 触发方式 | 功能 |
|------|----------|------|
| [ai-testcase](ai-testcase/SKILL.md) | 关键词：用例、测试用例、测试文档、测试方案 | 仅本地模式输出 Markdown；飞书模式按固定母版交付，不额外生成本地用例 |
| [naming-convention](naming-convention/README.md) | 关键词：命名、重命名、规范审查... | 审查命名规范，给出改进建议 |
| [project-explorer](project-explorer/README.md) | 关键词：读项目、接手项目、项目概览... | 两阶段扫描陌生仓库，输出完整项目概览报告 |

## 如何新增 Skill

1. 在 `skills/` 下新建目录，使用短横线小写命名（如 `my-skill`）
2. 创建 `SKILL.md`，定义触发词、工作流、输出格式
3. 创建 `README.md`，说明功能和使用方式