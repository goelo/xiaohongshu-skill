# 小红书内容生成示例

## 示例 1：从文件生成完整内容

假设你有一篇公众号文章 `article.md`：

```markdown
# AI 工具让你效率翻倍的 5 个技巧

最近很多人问我，AI 工具这么多，到底该怎么用才能真正提高效率？

今天分享 5 个我每天都在用的技巧，帮你把 AI 工具用到极致。

第一，用 AI 做信息筛选。每天海量信息，人工看不过来，让 AI 帮你筛选重点。

第二，用 AI 做内容初稿。不要从零开始写，让 AI 给你一个框架，你再优化。

第三，用 AI 做数据分析。Excel 表格看花眼？让 AI 帮你找规律。

第四，用 AI 做会议纪要。开完会不想整理？AI 自动生成要点。

第五，用 AI 做学习助手。看不懂的概念，让 AI 用大白话解释。

这 5 个技巧，每天能帮你省下 2 小时。
```

运行命令：

```bash
python src/main.py --input article.md --output xhs_content.md
```

生成结果 `xhs_content.md`：

```markdown
## 🔥 推荐标题（Top 3）

1. **AI工具效率翻倍的5个技巧** — 数字锚定 — 数字让信息具体化，降低决策成本
2. **为什么AI工具不会告诉你的建议** — 好奇缺口 — 话题"AI 工具让你效率翻倍的 5 个技巧"可以制造信息不对称，激发好奇
3. **如何不加班，就能在30天里效率翻倍** — 结果承诺 — 承诺可量化结果，降低不确定感

---

## 📱 小红书正文

AI工具效率翻倍的5个技巧

最近很多人问我，AI 工具这么多，到底该怎么用？

💡

今天分享 5 个我每天都在用的技巧。

第一，用 AI 做信息筛选。每天海量信息，人工看不过来。

🔥

第二，用 AI 做内容初稿。不要从零开始写，让 AI 给你框架。

第三，用 AI 做数据分析。Excel 表格看花眼？

💡

第四，用 AI 做会议纪要。开完会不想整理？

第五，用 AI 做学习助手。看不懂的概念，让 AI 用大白话解释。

📌 关注我，每周一个实操教程，不废话只讲干货

#干货分享 #实用技巧 #涨知识 #建议收藏 #经验分享

---

## 📊 原文信息

- 原标题：AI 工具让你效率翻倍的 5 个技巧
- 字数：XXX 字
```

## 示例 2：只生成标题

```bash
python src/main.py --title-only --topic "时间管理" --industry "职场"
```

输出：

```
## 你的话题：时间管理
## 你的行业：职场

---

### 数字锚定

**标题**：时间管理的3个步骤
- 公式 #27：[话题] 的 [数字] 个步骤
- 原始爆款：「搞懂小红书运营的 10 个步骤」
- 为什么选这个：数字让信息具体化，降低决策成本

### 结果承诺

**标题**：如何不加班，就能在30天里时间管理成功
- 公式 #33：如何不 [讨厌的事]，就能在 [时间] 里达到 [结果]
- 原始爆款：「如何不付 KOL 广告费，就能在一个月内从小红书变现」
- 为什么选这个：承诺可量化结果，降低不确定感

---

## Top 3 推荐

1. **时间管理的3个步骤** — 数字让信息具体化，降低决策成本
2. **如何不加班，就能在30天里时间管理成功** — 承诺可量化结果，降低不确定感
```

## 示例 3：只转换正文

```bash
python src/main.py --input article.md --content-only --content-type tutorial
```

## 示例 4：Python API 使用

```python
from src.title_generator import TitleGenerator
from src.content_converter import ContentConverter

# 生成标题
title_gen = TitleGenerator()
titles = title_gen.generate(topic="AI工具使用", industry="职场", count=3)

for t in titles:
    print(f"标题：{t['title']}")
    print(f"公式：{t['formula_template']}")
    print(f"理由：{t['reason']}\n")

# 转换正文
converter = ContentConverter()
original_text = "你的长文内容..."
xhs_content = converter.convert(original_text, content_type="tutorial")
print(xhs_content)
```
