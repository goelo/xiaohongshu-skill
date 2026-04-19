"""
小红书内容生成主入口
"""

import argparse
import sys
import os

# 添加 src 目录到路径
sys.path.insert(0, os.path.dirname(__file__))

from title_generator import TitleGenerator
from content_converter import ContentConverter


def main():
    parser = argparse.ArgumentParser(description='小红书内容生成工具')

    # 输入参数
    parser.add_argument('--input', type=str, help='输入文件路径')
    parser.add_argument('--text', type=str, help='直接输入文本')

    # 输出参数
    parser.add_argument('--output', type=str, help='输出文件路径')

    # 模式参数
    parser.add_argument('--title-only', action='store_true', help='只生成标题')
    parser.add_argument('--content-only', action='store_true', help='只转换正文')

    # 标题生成参数
    parser.add_argument('--topic', type=str, help='话题（标题生成用）')
    parser.add_argument('--industry', type=str, default='', help='行业（标题生成用）')
    parser.add_argument('--title-count', type=int, default=5, help='生成标题数量')

    # 正文转换参数
    parser.add_argument('--content-type', type=str, default='default',
                        choices=['tutorial', 'tool_review', 'opinion', 'warning', 'default'],
                        help='内容类型')

    # 配置文件
    parser.add_argument('--config', type=str, help='配置文件路径')

    args = parser.parse_args()

    # 读取输入
    if args.input:
        with open(args.input, 'r', encoding='utf-8') as f:
            input_text = f.read()
    elif args.text:
        input_text = args.text
    else:
        print("错误：必须提供 --input 或 --text 参数")
        sys.exit(1)

    # 初始化生成器
    title_gen = TitleGenerator()
    content_conv = ContentConverter(args.config) if args.config else ContentConverter()

    result = ""

    # 只生成标题
    if args.title_only:
        if not args.topic:
            print("错误：--title-only 模式需要提供 --topic 参数")
            sys.exit(1)

        titles = title_gen.generate(args.topic, args.industry, args.title_count)
        result = title_gen.format_output(titles, args.topic, args.industry)

    # 只转换正文
    elif args.content_only:
        result = content_conv.convert(input_text, args.content_type)

    # 完整生成（标题 + 正文）
    else:
        # 从文本中提取话题（简化版：取第一行作为话题）
        lines = input_text.strip().split('\n')
        topic = lines[0].replace('#', '').strip() if lines else "未知话题"

        # 生成标题
        titles = title_gen.generate(topic, args.industry, 3)
        best_title = titles[0]['title'] if titles else topic

        # 转换正文
        content = content_conv.convert(input_text, args.content_type)

        # 组合输出
        result = f"## 🔥 推荐标题（Top 3）\n\n"
        for i, t in enumerate(titles[:3], 1):
            result += f"{i}. **{t['title']}** — {t['formula_type']} — {t['reason']}\n"

        result += f"\n---\n\n## 📱 小红书正文\n\n{best_title}\n\n{content}\n"

        result += f"\n---\n\n## 📊 原文信息\n\n"
        result += f"- 原标题：{topic}\n"
        result += f"- 字数：{len(content)} 字\n"

    # 输出结果
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(result)
        print(f"✅ 内容已生成，保存到：{args.output}")
    else:
        print(result)


if __name__ == '__main__':
    main()
