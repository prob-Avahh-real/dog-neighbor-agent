# dog-neighbor-agent

给新手狗妈的邻居用的提醒与科普：事实在知识库，语言以后才交给模型。

## 用途与 Target 判定

| 平台 | 需要? | 方式 |
|------|-------|------|
| 移动端 | 不适用 | 知识库与本地脚本，不是手机 App |
| 智能硬件 | 不适用 | 无穿戴输入 |

## 命令

```bash
python3 -m unittest discover -s tests -p "test_*.py"
```

## Harness / Loop（助手）

- 遵循根 `/Users/skat/AGENTS.md` Harness + Loop
- Guide = 本文件；Sensor = `python3 -m unittest discover -s tests -p "test_*.py"`
- 同类失误第二次 → 规则或测试（棘轮）

## 验证环 / Done

```bash
python3 -m unittest discover -s tests -p "test_*.py"
```

**Done 示例**：上面的验证命令通过。目标表里标成可选或未实现的壳可以搁置。
