"""
小红书正文转换器
将长文转换为小红书风格
"""

import json
import os
import re
from typing import List, Dict


class ContentConverter:
    def __init__(self, config_path: str = None):
        """初始化转换器"""
        if config_path is None:
            config_path = os.path.join(
                os.path.dirname(__file__), '..', 'config.example.json'
            )

        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = json.load(f)

        self.word_limit = self.config['word_limit']
        self.emoji_frequency = self.config['emoji_frequency']
        self.tag_count = self.config['tag_count']
        self.forbidden_words = self.config['forbidden_words']
        self.cta_hooks = self.config['cta_hooks']
        self.emoji_map = self.config['emoji_map']

    def convert(self, text: str, content_type: str = "default") -> str:
        """
        转换正文为小红书风格

        Args:
            text: 原始文本
            content_type: 内容类型（tutorial/tool_review/opinion/warning/default）

        Returns:
            小红书风格文本
        """
        # 1. 提取核心观点
        key_points = self._extract_key_points(text)

        # 2. 转换为短句
        short_paragraphs = self._convert_to_short_paragraphs(key_points)

        # 3. 插入表情
        with_emoji = self._add_emoji(short_paragraphs)

        # 4. 添加引导关注钩子
        with_cta = self._add_cta_hook(with_emoji, content_type)

        # 5. 生成标签
        tags = self._generate_tags(text)

        # 6. 组合最终内容
        final_content = with_cta + "\n\n" + " ".join(tags)

        # 7. 检查字数并压缩
        final_content = self._check_word_limit(final_content)

        # 8. 检查禁用词
        final_content = self._check_forbidden_words(final_content)

        return final_content

    def _extract_key_points(self, text: str) -> List[str]:
        """提取核心观点（简化版，实际应该更智能）"""
        # 按段落分割
        paragraphs = [p.strip() for p in text.split('\n') if p.strip()]

        # 过滤掉标题行
        paragraphs = [p for p in paragraphs if not p.startswith('#')]

        # 取前 3-5 个段落作为核心观点
        return paragraphs[:5]

    def _convert_to_short_paragraphs(self, points: List[str]) -> List[str]:
        """转换为短句（每段 1-2 句）"""
        short_paras = []

        for point in points:
            # 按句号分割
            sentences = re.split(r'[。！？]', point)
            sentences = [s.strip() for s in sentences if s.strip()]

            # 每 1-2 句组成一段
            for i in range(0, len(sentences), 2):
                para = '。'.join(sentences[i:i+2])
                if para:
                    short_paras.append(para + '。')

        return short_paras

    def _add_emoji(self, paragraphs: List[str]) -> str:
        """插入表情符号"""
        result = []
        emoji_list = list(self.emoji_map.values())
        emoji_index = 0

        for i, para in enumerate(paragraphs):
            result.append(para)

            # 每 N 段插入一个表情
            if (i + 1) % self.emoji_frequency == 0 and i < len(paragraphs) - 1:
                emoji = emoji_list[emoji_index % len(emoji_list)]
                result.append(f"\n{emoji}\n")
                emoji_index += 1
            else:
                result.append("\n")

        return ''.join(result)

    def _add_cta_hook(self, content: str, content_type: str) -> str:
        """添加引导关注钩子"""
        hook = self.cta_hooks.get(content_type, self.cta_hooks['default'])
        return content.strip() + f"\n\n{hook}"

    def _generate_tags(self, text: str) -> List[str]:
        """生成标签（简化版）"""
        # 这里应该根据内容智能生成标签
        # 简化版：返回通用标签
        default_tags = ['#干货分享', '#实用技巧', '#涨知识', '#建议收藏', '#经验分享']
        return default_tags[:self.tag_count]

    def _check_word_limit(self, content: str) -> str:
        """检查字数限制"""
        if len(content) <= self.word_limit:
            return content

        # 超出限制，压缩内容
        # 简化版：直接截断
        return content[:self.word_limit] + "..."

    def _check_forbidden_words(self, content: str) -> str:
        """检查并替换禁用词"""
        for word in self.forbidden_words:
            if word in content:
                # 简单替换为空格
                content = content.replace(word, '')

        return content

    def format_output(self, title: str, content: str) -> str:
        """格式化最终输出"""
        return f"{title}\n\n{content}"
