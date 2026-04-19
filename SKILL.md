---
name: xiaohongshu
version: 1.0.0
description: 小红书内容生成工具。从长文生成小红书爆款标题+正文。基于75个验证过的爆款公式生成标题，自动转换正文为小红书风格（短句+表情+标签）。
metadata:
  requires:
    bins: ["python3"]
  openclaw:
    emoji: "📱"
---

# 小红书内容生成 Skill

## 核心功能

1. **标题生成**：基于 75 个验证过的爆款公式，根据话题和行业智能匹配生成标题
2. **正文转换**：将长文转换为小红书风格（短句 + 表情 + 标签 + 引导关注）

## 使用方法

### 命令行

```bash
# 完整生成（标题 + 正文）
python src/main.py --input article.md --output xhs_content.md

# 只生成标题
python src/main.py --title-only --topic "时间管理" --industry "职场"

# 只转换正文
python src/main.py --input article.md --content-only
```

### Python API

```python
from src.title_generator import TitleGenerator
from src.content_converter import ContentConverter

# 生成标题
title_gen = TitleGenerator()
titles = title_gen.generate(topic="时间管理", industry="职场")

# 转换正文
converter = ContentConverter()
xhs_content = converter.convert(original_text="你的文章内容")
```

## 标题公式

75 个公式分为 12 类心理触发器：

- **认知冲突型**：打破已有认知，适合观点输出
- **好奇缺口型**：信息不对称焦虑，适合揭秘类
- **恐惧/损失型**：不点就亏，适合避坑类
- **身份代入型**："说的就是我"，适合垂直人群
- **数字锚定型**：降低认知成本，适合方法论
- **结果承诺型**：具体结果+时间，适合教程类
- **社会证明型**：案例驱动，适合经验分享
- **争议/挑衅型**：制造站队感，适合观点类
- **场景/条件型**：精准匹配状态，适合解决方案
- **行动号召型**：推动行动，适合态度类
- **权威借力型**：名人/案例背书，适合方法论
- **互动/测试型**：激活参与感，适合测评类

## 正文转换规则

| 原文风格 | 小红书风格 |
|---------|-----------|
| 长段落（3-5句） | 每段 1-2 句，频繁换行 |
| 正经标题 | 口语化、带情绪的短标题 |
| 无表情符号 | 每 2-3 段插 1 个表情 |
| 专业术语 | 大白话翻译 |
| 隐性 CTA | 明确的互动引导 |

**字数铁律**：正文必须 ≤ 1000 字（含表情和标签）

**禁用词**：赋能、闭环、痛点、引领、范式

## 配置

复制 `config.example.json` 为 `config.json` 自定义配置：

```json
{
  "word_limit": 1000,
  "emoji_frequency": 3,
  "tag_count": 5,
  "forbidden_words": ["赋能", "闭环", "痛点", "引领", "范式"]
}
```
