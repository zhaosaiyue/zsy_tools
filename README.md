# zsy_tools

个人效率工具集，包含 Claude Code Skills 和日常开发小工具。

## Skills

在 Claude Code 对话中通过关键词触发，自动执行对应工作流。

| Skill | 触发词 | 说明 |
|-------|--------|------|
| [ai-testcase](skills/ai-testcase/) | 用例 / 测试用例 / 测试文档 / 测试方案 | 生成 Markdown 用例，按固定母版与必填信息创建或更新飞书测试文档 |
| [naming-convention](skills/naming-convention/) | 命名 / 重命名 / 规范审查 | 审查命名规范，或为新组件生成候选命名 |

## Tools

| 工具 | 说明 | 使用方式 |
|------|------|----------|
| [json_tool](tools/json_tool/) | JSON 格式化/修复，支持 URL编码、Unicode、转义自动处理 | `python json_tool.py` |
| [timestamp_converter.py](tools/timestamp_converter.py) | 时间戳与日期互转 | `python timestamp_converter.py` |

## 使用说明

`ai-testcase` 支持仅本地用例、仅测试文档、用例＋测试文档三种模式。仅本地用例输出 Markdown，无需飞书地址；用例＋测试文档默认只写飞书场景表，明确要求本地副本时才额外生成 Markdown；文档模式必须提供飞书目标位置、需求依据及用例内容和版本状态；允许先创建未评审草稿，环境和物料在执行前补齐，结果和结论在执行后填写。不生成排期，正文只保留测试必需信息，禁止重复和过程说明。测试文档规则见 [TEST_DOCUMENT.md](skills/ai-testcase/TEST_DOCUMENT.md)。
