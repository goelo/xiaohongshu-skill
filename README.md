# 小红书内容生成 Skill

一站式小红书内容生成工具：从长文生成小红书爆款标题和正文。

## 功能

- **标题生成**：基于 75 个验证过的爆款公式，智能匹配话题生成标题
- **正文转换**：将长文转换为小红书风格（短句 + 表情 + 标签）
- **字数控制**：自动控制在 1000 字以内
- **禁用词检查**：自动过滤商业黑话

## 安装

```bash
git clone git@github.com:goelo/xiaohongshu-skill.git
cd xiaohongshu-skill
pip install -r requirements.txt
```

## 使用方法

### 命令行使用

```bash
# 从文件生成
python src/main.py --input article.md --output xhs_content.md

# 从文本生成
python src/main.py --text "你的文章内容" --output xhs_content.md

# 只生成标题
python src/main.py --input article.md --title-only --topic "时间管理" --industry "职场"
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

## 配置

复制 `config.example.json` 为 `config.json` 并修改：

```json
{
  "word_limit": 1000,
  "emoji_frequency": 3,
  "tag_count": 5,
  "forbidden_words": ["赋能", "闭环", "痛点", "引领", "范式"]
}
```

## 标题公式类型

12 类心理触发器，75 个验证过的爆款公式：

| 类型 | 适合场景 |
|------|---------|
| 认知冲突 | 观点输出、科普、打破误区 |
| 好奇缺口 | 揭秘类、行业内幕 |
| 恐惧/损失 | 避坑类、警告类 |
| 身份代入 | 垂直人群、精准获客 |
| 数字锚定 | 方法论、清单类 |
| 结果承诺 | 教程类、变现类 |
| 社会证明 | 经验分享、逆袭故事 |
| 争议/挑衅 | 观点类、评论区互动 |
| 场景/条件 | 解决方案类 |
| 行动号召 | 态度类、行动指南 |
| 权威借力 | 方法论、案例拆解 |
| 互动/测试 | 测评类、投票类 |

## 正文转换规则

- 每段 1-2 句，频繁换行
- 每 2-3 段插入 1 个表情
- 专业术语转大白话
- 3-5 个标签
- 引导关注钩子
- 字数 ≤ 1000 字

## License

MIT
