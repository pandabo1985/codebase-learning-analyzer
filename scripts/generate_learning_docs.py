#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python helper: 为 Python 项目生成学习文档骨架。

这个脚本是 codebase-learning-analyzer 的可选辅助工具，只适用于 Python 仓库。
"""

import os
import sys
import ast
import argparse
from pathlib import Path
from collections import defaultdict
from typing import Dict, List


class LearningDocsGenerator:
    """生成学习文档"""

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()
        self.project_name = self.project_path.name
        self.modules = []
        self.entry_points = []
        self.key_classes = []

    def generate(self, output_dir: str = None):
        """生成所有学习文档"""
        if output_dir is None:
            output_dir = self.project_path
        else:
            output_dir = Path(output_dir)
            output_dir.mkdir(parents=True, exist_ok=True)

        print(f"[INFO] 生成学习文档到: {output_dir}")

        # 分析项目
        self._analyze_project()

        # 生成各类文档
        self._generate_project_summary(output_dir)
        self._generate_qa_document(output_dir)

        print(f"[INFO] 文档生成完成")

    def _analyze_project(self):
        """分析项目结构"""
        print(f"[INFO] 分析项目: {self.project_path}")

        python_files = list(self.project_path.rglob('*.py'))
        python_files = [f for f in python_files if '__pycache__' not in str(f)]

        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                tree = ast.parse(content, filename=str(file_path))
                rel_path = file_path.relative_to(self.project_path)

                # 查找入口点
                for node in ast.walk(tree):
                    if isinstance(node, ast.If):
                        if isinstance(node.test, ast.Compare):
                            if any(isinstance(n, ast.Name) and n.id == '__name__'
                                   for n in ast.walk(node.test)):
                                self.entry_points.append(str(rel_path))
                                break

                # 查找关键类
                for node in ast.iter_child_nodes(tree):
                    if isinstance(node, ast.ClassDef):
                        self.key_classes.append({
                            'name': node.name,
                            'file': str(rel_path),
                            'line': node.lineno,
                            'methods': [m.name for m in node.body if isinstance(m, ast.FunctionDef)]
                        })

                self.modules.append(str(rel_path))

            except Exception as e:
                print(f"[WARN] 无法分析 {file_path}: {e}")

    def _generate_project_summary(self, output_dir: Path):
        """生成项目概述文档"""
        lines = []
        lines.append(f"# {self.project_name}\n")

        lines.append("## 项目概述\n")
        lines.append(f"这是 {self.project_name} 项目的学习文档，帮助快速理解项目的核心原理和实现。\n")

        lines.append("## 项目结构\n")
        lines.append(f"- 总模块数: {len(self.modules)}")
        lines.append(f"- 入口文件数: {len(self.entry_points)}")
        lines.append(f"- 核心类数: {len(self.key_classes)}\n")

        if self.entry_points:
            lines.append("## 入口文件\n")
            for entry in self.entry_points[:5]:
                lines.append(f"- `{entry}`")
            lines.append("")

        if self.key_classes:
            lines.append("## 核心类\n")
            for cls in self.key_classes[:10]:
                lines.append(f"### {cls['name']}\n")
                lines.append(f"**位置**: `{cls['file']}:{cls['line']}`\n")
                if cls['methods']:
                    lines.append(f"**方法**: {', '.join(cls['methods'][:5])}")
                    if len(cls['methods']) > 5:
                        lines.append(f" ... 还有 {len(cls['methods']) - 5} 个方法")
                lines.append("")

        lines.append("## 技术栈\n")
        lines.append("请根据项目实际情况补充：\n")
        lines.append("- Python 版本: ")
        lines.append("- 主要依赖: ")
        lines.append("- 框架: \n")

        lines.append("## 快速开始\n")
        lines.append("```bash")
        lines.append("# 安装依赖")
        lines.append("pip install -r requirements.txt")
        lines.append("")
        lines.append("# 运行项目")
        lines.append("python main.py")
        lines.append("```\n")

        lines.append("## 学习路径\n")
        lines.append("1. 阅读本文档了解项目整体结构")
        lines.append("2. 查看 `ARCHITECTURE.md` 了解架构设计")
        lines.append("3. 查看 `FLOWCHART.md` 了解执行流程")
        lines.append("4. 查看 `LEARNING_QA.md` 快速查找常见问题\n")

        # 保存文档
        output_file = output_dir / 'PROJECT_SUMMARY.md'
        output_file.write_text('\n'.join(lines), encoding='utf-8')
        print(f"[INFO] 已生成: {output_file}")

    def _generate_qa_document(self, output_dir: Path):
        """生成 Q&A 文档"""
        lines = []
        lines.append(f"# {self.project_name} - 常见问题\n")

        lines.append("## 基础问题\n")

        lines.append("### Q: 这个项目是做什么的？\n")
        lines.append("A: [请根据项目实际情况补充]\n")

        lines.append("### Q: 项目的核心功能有哪些？\n")
        lines.append("A: [请根据项目实际情况补充]\n")

        lines.append("### Q: 如何快速运行项目？\n")
        lines.append("A: ")
        lines.append("```bash")
        lines.append("# 1. 安装依赖")
        lines.append("pip install -r requirements.txt")
        lines.append("")
        lines.append("# 2. 运行")
        if self.entry_points:
            lines.append(f"python {self.entry_points[0]}")
        else:
            lines.append("python main.py")
        lines.append("```\n")

        lines.append("## 架构问题\n")

        lines.append("### Q: 项目的整体架构是什么样的？\n")
        lines.append("A: 详见 `ARCHITECTURE.md` 文档。\n")

        if self.key_classes:
            lines.append("### Q: 有哪些核心类？\n")
            lines.append("A: 主要包括：\n")
            for cls in self.key_classes[:5]:
                lines.append(f"- `{cls['name']}` ({cls['file']}:{cls['line']})")
            lines.append("")

        lines.append("## 流程问题\n")

        lines.append("### Q: 代码的执行流程是怎样的？\n")
        lines.append("A: 详见 `FLOWCHART.md` 文档中的流程图。\n")

        lines.append("### Q: 数据是如何流转的？\n")
        lines.append("A: [请根据项目实际情况补充]\n")

        lines.append("## 实现问题\n")

        lines.append("### Q: 核心算法是如何实现的？\n")
        lines.append("A: [请根据项目实际情况补充]\n")

        lines.append("### Q: 如何扩展新功能？\n")
        lines.append("A: [请根据项目实际情况补充]\n")

        lines.append("## 调试问题\n")

        lines.append("### Q: 如何调试代码？\n")
        lines.append("A: ")
        lines.append("```python")
        lines.append("# 使用 pdb 调试")
        lines.append("import pdb; pdb.set_trace()")
        lines.append("")
        lines.append("# 或使用 IDE 断点调试")
        lines.append("```\n")

        lines.append("### Q: 常见错误有哪些？\n")
        lines.append("A: [请根据项目实际情况补充]\n")

        # 保存文档
        output_file = output_dir / 'LEARNING_QA.md'
        output_file.write_text('\n'.join(lines), encoding='utf-8')
        print(f"[INFO] 已生成: {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description="Python helper: generate learning-doc skeletons for a Python project."
    )
    parser.add_argument("project_path", help="Path to a Python project")
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory for generated docs (default: project root)",
    )
    args = parser.parse_args()

    if not Path(args.project_path).exists():
        print(f"[ERROR] 项目路径不存在: {args.project_path}")
        sys.exit(1)

    generator = LearningDocsGenerator(args.project_path)
    generator.generate(args.output)


if __name__ == '__main__':
    main()
