"""
测试内容转换器
"""

import sys
import os

# 添加 src 目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from content_converter import ContentConverter


def test_basic_conversion():
    """测试基本转换功能"""
    converter = ContentConverter()

    test_text = """
# 时间管理的秘密

很多人觉得时间管理就是要把每一分钟都安排得满满当当，其实这是一个误区。真正的时间管理不是让你更忙，而是让你更有效率。

首先，你需要明确自己的优先级。什么是最重要的事情？什么是可以延后的？把时间花在最重要的事情上，而不是最紧急的事情上。

其次，学会说不。很多人之所以忙碌，是因为他们不会拒绝别人的请求。学会说不，保护自己的时间。

最后，给自己留白。不要把每一分钟都排满，给自己一些思考和休息的时间。这样你才能保持长期的高效率。
"""

    result = converter.convert(test_text, "tutorial")
    print("=== 转换结果 ===")
    print(result)
    print(f"\n字数：{len(result)}")


def test_word_limit():
    """测试字数限制"""
    converter = ContentConverter()

    # 生成一个超长文本
    long_text = "这是一个测试段落。" * 300

    result = converter.convert(long_text)
    print(f"\n=== 字数限制测试 ===")
    print(f"原文字数：{len(long_text)}")
    print(f"转换后字数：{len(result)}")
    print(f"是否符合限制：{len(result) <= 1000}")


def test_forbidden_words():
    """测试禁用词检查"""
    converter = ContentConverter()

    test_text = """
这个方案可以赋能你的团队，形成业务闭环，解决核心痛点，引领行业范式转变。
"""

    result = converter.convert(test_text)
    print(f"\n=== 禁用词检查测试 ===")
    print(f"原文：{test_text}")
    print(f"转换后：{result}")

    forbidden_found = any(word in result for word in converter.forbidden_words)
    print(f"是否包含禁用词：{forbidden_found}")


if __name__ == '__main__':
    test_basic_conversion()
    test_word_limit()
    test_forbidden_words()
