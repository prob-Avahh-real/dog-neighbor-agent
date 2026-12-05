# 进度 / Progress — dog-neighbor-agent

> 目标：给「新手狗妈的邻居」的提醒 / 帮助 / 科普 agent。
> 用户画像：一个人类，隔壁搬来一位新手狗妈（幼犬）。
> agent 回答「作为邻居，我需要了解的一切」：科普事实、时间线提醒、应急预案、邻里礼仪。
> 栈：Python + DeepSeek（OpenAI 兼容协议），无框架。延续 `agent-from-scratch` 五阶段教学路径（该路径已完整走过一轮，早期阶段快速回顾，新东西在领域层）。
> 参考工程：`~/Projects/active/ai/agent-from-scratch`（01–05 教学脚本 + 工具层 + 记忆层 + 已知坑清单）。

| 阶段 | 概念 | 产物 | 闸门 | 状态 |
|---|---|---|---|---|
| 0 | 环境 | `.venv` + requests/httpx | import + provider 可访问 | ✅ |
| 1 | 裸调 LLM（快速回顾） | `01_chat.py`，带「邻居助手」系统提示词 | 模型以邻居助手口吻回复 | ⬜ |
| 2 | 工具调用 | `02_tool.py`：`kb_lookup`（确定性查 KB） | LLM 用正确参数查词条 | ⬜ |
| 3 | ReAct 循环 | `03_react.py`：查 KB + 算疫苗/发育时间线，多步 | 循环正确终止 | ⬜ |
| 4 | 记忆 | `04_memory.py`：邻居狗档案（生日/名字/疫苗记录） | 重启进程后档案仍在 | ⬜ |
| 5 | 打磨 | `05_agent.py`：多工具 + 免模型路径 + 今日提醒 | 能真的拿去用 | ⬜ |

## 领域设计（五条硬原则，同 domain-agent-product skill）

1. **事实归引擎，语言归模型**：KB + 纯函数产出事实/时间线；LLM 只负责追问、解释、共情。模型可换、可无，结论不变。
2. **没有模型也必须完整可用**：CLI 直接查 KB、按生日算时间线（免模型路径）；无 key 时明确报 `llm_unavailable`。
3. **kind 分流**：`fact`（科普）| `timeline`（时间线→提醒）| `playbook`（应急预案）| `etiquette`（邻里礼仪）| `danger`（危险警示）。工具按 kind 过滤；**新增主题 = 新增 KB 条目 + 可选新 kind，主循环不动**。
4. **失败带 reason**：工具返回 `{ok, reason, hint}`，禁止静默失败。
5. **不确定就标不确定**：来源间剂量不一致时写范围（例：葱属中毒阈值不同来源 5~15 g/kg）。

## 知识库

`kb/knowledge.json`（schema_version 1）。每条词条：`id / kind / title / tags / content / neighbor_tip / source[]`（source 带 url + retrieved 日期）。种子 3 条已入库（疫苗时间线 / 社会化敏感期 / 危险食物），全部 2026-12-05 当日检索、来源可核：

- WSAVA 犬猫疫苗接种指南（2015 中文版 PDF / 2024 版要点）
- 上海市农业农村委员会（国内常见免疫程序）
- AVMA 社会化文献综述（2024-09）+ Purdue Croney 研究组 + UC Davis
- 科普中国（2017 剂量数据）+ ASPCA + Purina Institute + HKSEV

## 已知坑（别踩第二次）

直接引用 `agent-from-scratch/PROGRESS.md` 的「已知坑」一节（httpx 不能设 ALL_PROXY、`DEEPSEEK_API_KEY` 未 export、流式 tool_calls 按 index 分片累积、多 tool_calls 要 for 循环逐个回填、非交互 shell 不继承 ~/.zshrc 等），此处不重复。

## 说明

- 本项目不写根 `AGENTS.md`（受保护文件，需审批）；工程约束记在本文件与后续 README。
- 阶段闸门 = 真跑输出，不接受「应该能跑」。
