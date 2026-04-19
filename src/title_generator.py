"""
小红书标题生成器
基于 75 个验证过的爆款公式生成标题
"""

import json
import os
from typing import List, Dict, Tuple


class TitleGenerator:
    def __init__(self, formulas_path: str = None):
        """初始化标题生成器"""
        if formulas_path is None:
            formulas_path = os.path.join(
                os.path.dirname(__file__), '..', 'templates', 'formulas.json'
            )

        with open(formulas_path, 'r', encoding='utf-8') as f:
            self.formulas = json.load(f)

    def generate(self, topic: str, industry: str = "", count: int = 5) -> List[Dict]:
        """
        生成标题

        Args:
            topic: 话题（讲什么）
            industry: 行业/领域（给谁看）
            count: 生成数量

        Returns:
            标题列表，每个包含：title, formula_id, formula_type, reason, example
        """
        # 根据话题属性匹配公式类型
        matched_types = self._match_formula_types(topic)

        # 从匹配的类型中选择公式
        selected_formulas = self._select_formulas(matched_types, count)

        # 生成定制标题
        results = []
        for formula in selected_formulas:
            title = self._generate_title(formula, topic, industry)
            results.append({
                'title': title,
                'formula_id': formula['id'],
                'formula_type': formula['type'],
                'formula_template': formula['template'],
                'reason': self._explain_choice(formula, topic),
                'example': formula['example']
            })

        return results

    def _match_formula_types(self, topic: str) -> List[str]:
        """根据话题属性匹配公式类型"""
        matched = []

        # 关键词匹配逻辑
        keywords_map = {
            '认知冲突': ['误区', '其实', '真相', '反常识', '打破', '颠覆'],
            '好奇缺口': ['揭秘', '内幕', '秘密', '不为人知', '不会告诉你'],
            '恐惧损失': ['避坑', '千万别', '警告', '错误', '危险', '后果'],
            '身份代入': ['新手', '小白', '宝妈', '职场', '创业者'],
            '数字锚定': ['方法', '步骤', '技巧', '清单', '窍门'],
            '结果承诺': ['天', '快速', '如何', '教程', '实现'],
            '社会证明': ['我是如何', '案例', '经历', '从...到'],
            '争议挑衅': ['真的', '到底', '还是', '么'],
            '场景条件': ['如果', '当', '之后'],
            '行动号召': ['停止', '开始', '别再', '戒掉'],
            '权威借力': ['教会', '帮助'],
            '互动测试': ['测一测', '敢不敢', '原则']
        }

        for formula_type, keywords in keywords_map.items():
            if any(kw in topic for kw in keywords):
                matched.append(formula_type)

        # 如果没有匹配到，返回通用类型
        if not matched:
            matched = ['数字锚定', '结果承诺', '好奇缺口']

        # 至少返回 3 种类型
        if len(matched) < 3:
            all_types = list(keywords_map.keys())
            for t in all_types:
                if t not in matched:
                    matched.append(t)
                if len(matched) >= 3:
                    break

        return matched

    def _select_formulas(self, matched_types: List[str], count: int) -> List[Dict]:
        """从匹配的类型中选择公式"""
        selected = []

        # 从每个类型中选择公式
        for formula_type in matched_types:
            type_formulas = [f for f in self.formulas if f['type'] == formula_type]
            if type_formulas:
                # 选择第一个公式（可以改进为更智能的选择）
                selected.append(type_formulas[0])

            if len(selected) >= count:
                break

        return selected[:count]

    def _generate_title(self, formula: Dict, topic: str, industry: str) -> str:
        """根据公式生成定制标题"""
        template = formula['template']

        # 简单的模板替换（实际应该更智能）
        title = template.replace('[话题]', topic)
        title = title.replace('[行业]', industry if industry else topic)
        title = title.replace('[结果]', f'{topic}成功')
        title = title.replace('[数字]', '3')

        # 确保标题 <= 20 字
        if len(title) > 20:
            title = title[:20]

        return title

    def _explain_choice(self, formula: Dict, topic: str) -> str:
        """解释为什么选择这个公式"""
        reasons = {
            '认知冲突': f'话题"{topic}"适合打破常规认知，制造停留',
            '好奇缺口': f'话题"{topic}"可以制造信息不对称，激发好奇',
            '恐惧损失': f'话题"{topic}"适合激活损失厌恶心理',
            '身份代入': f'精准圈定目标人群，提高点击率',
            '数字锚定': f'数字让信息具体化，降低决策成本',
            '结果承诺': f'承诺可量化结果，降低不确定感',
            '社会证明': f'真实案例建立信任',
            '争议挑衅': f'制造站队感，激活评论区',
            '场景条件': f'精准匹配用户当前状态',
            '行动号召': f'直接推动行动',
            '权威借力': f'借用权威提升可信度',
            '互动测试': f'激活参与感，提升互动率'
        }

        return reasons.get(formula['type'], '适合当前话题')

    def format_output(self, titles: List[Dict], topic: str, industry: str) -> str:
        """格式化输出"""
        output = f"## 你的话题：{topic}\n"
        if industry:
            output += f"## 你的行业：{industry}\n"
        output += "\n---\n\n"

        # 按类型分组
        by_type = {}
        for t in titles:
            type_name = t['formula_type']
            if type_name not in by_type:
                by_type[type_name] = []
            by_type[type_name].append(t)

        # 输出每个类型
        for type_name, type_titles in by_type.items():
            output += f"### {type_name}\n\n"
            for t in type_titles:
                output += f"**标题**：{t['title']}\n"
                output += f"- 公式 #{t['formula_id']}：{t['formula_template']}\n"
                output += f"- 原始爆款：「{t['example']}」\n"
                output += f"- 为什么选这个：{t['reason']}\n\n"

        # Top 3 推荐
        output += "---\n\n## Top 3 推荐\n\n"
        for i, t in enumerate(titles[:3], 1):
            output += f"{i}. **{t['title']}** — {t['reason']}\n"

        return output
