#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python helper: 粗略分析 Python 项目的模块、类、函数和导入关系。

这个脚本是 codebase-learning-analyzer 的可选辅助工具，只适用于 Python 仓库。
"""

import ast
import os
import sys
import argparse
from pathlib import Path
from collections import defaultdict
from typing import Dict, List, Set, Tuple


class ArchitectureAnalyzer:
    """分析 Python 项目架构"""

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()
        self.modules = {}  # 模块名 -> 文件路径
        self.imports = defaultdict(set)  # 模块 -> 导入的模块集合
        self.classes = defaultdict(list)  # 模块 -> 类列表
        self.functions = defaultdict(list)  # 模块 -> 函数列表

    def analyze(self):
        """执行完整的架构分析"""
        print(f"[INFO] 分析项目: {self.project_path}")

        # 1. 扫描所有 Python 文件
        python_files = self._find_python_files()
        print(f"[INFO] 找到 {len(python_files)} 个 Python 文件")

        # 2. 分析每个文件
        for file_path in python_files:
            self._analyze_file(file_path)

        print(f"[INFO] 分析完成")
        return self

    def _find_python_files(self) -> List[Path]:
        """查找所有 Python 文件"""
        python_files = []
        for root, dirs, files in os.walk(self.project_path):
            # 跳过常见的非代码目录
            dirs[:] = [d for d in dirs if d not in {
                '__pycache__', '.git', '.venv', 'venv',
                'env', 'node_modules', '.pytest_cache'
            }]

            for file in files:
                if file.endswith('.py'):
                    python_files.append(Path(root) / file)

        return python_files

    def _analyze_file(self, file_path: Path):
        """分析单个 Python 文件"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            tree = ast.parse(content, filename=str(file_path))
            module_name = self._get_module_name(file_path)
            self.modules[module_name] = file_path

            # 分析导入
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        self.imports[module_name].add(alias.name.split('.')[0])
                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        self.imports[module_name].add(node.module.split('.')[0])

            # 分析类和函数
            for node in ast.iter_child_nodes(tree):
                if isinstance(node, ast.ClassDef):
                    self.classes[module_name].append({
                        'name': node.name,
                        'lineno': node.lineno,
                        'methods': [m.name for m in node.body if isinstance(m, ast.FunctionDef)]
                    })
                elif isinstance(node, ast.FunctionDef):
                    self.functions[module_name].append({
                        'name': node.name,
                        'lineno': node.lineno
                    })

        except Exception as e:
            print(f"[WARN] 无法分析文件 {file_path}: {e}")

    def _get_module_name(self, file_path: Path) -> str:
        """获取模块名称"""
        rel_path = file_path.relative_to(self.project_path)
        parts = list(rel_path.parts[:-1]) + [rel_path.stem]
        if parts[-1] == '__init__':
            parts = parts[:-1]
        return '.'.join(parts) if parts else '__main__'

    def generate_report(self, output_file: str = None) -> str:
        """生成架构分析报告"""
        lines = []
        lines.append(f"# {self.project_path.name} 架构分析\n")

        # 项目概览
        lines.append("## 项目概览\n")
        lines.append(f"- 总模块数: {len(self.modules)}")
        lines.append(f"- 总类数: {sum(len(v) for v in self.classes.values())}")
        lines.append(f"- 总函数数: {sum(len(v) for v in self.functions.values())}\n")

        # 核心模块
        lines.append("## 核心模块\n")
        # 按导入次数排序，找出被依赖最多的模块
        import_counts = defaultdict(int)
        for imports in self.imports.values():
            for imp in imports:
                import_counts[imp] += 1

        top_modules = sorted(import_counts.items(), key=lambda x: x[1], reverse=True)[:10]
        if top_modules:
            lines.append("### 最常被导入的模块\n")
            for module, count in top_modules:
                lines.append(f"- `{module}` (被导入 {count} 次)")
            lines.append("")

        # 模块详情
        lines.append("## 模块详情\n")
        for module_name in sorted(self.modules.keys()):
            file_path = self.modules[module_name]
            rel_path = file_path.relative_to(self.project_path)

            lines.append(f"### {module_name}\n")
            lines.append(f"**文件**: `{rel_path}`\n")

            # 导入的模块
            if module_name in self.imports and self.imports[module_name]:
                lines.append("**导入**:")
                for imp in sorted(self.imports[module_name]):
                    lines.append(f"- {imp}")
                lines.append("")

            # 类
            if module_name in self.classes and self.classes[module_name]:
                lines.append("**类**:")
                for cls in self.classes[module_name]:
                    lines.append(f"- `{cls['name']}` (行 {cls['lineno']})")
                    if cls['methods']:
                        lines.append(f"  - 方法: {', '.join(cls['methods'])}")
                lines.append("")

            # 函数
            if module_name in self.functions and self.functions[module_name]:
                lines.append("**函数**:")
                for func in self.functions[module_name][:5]:  # 只显示前5个
                    lines.append(f"- `{func['name']}` (行 {func['lineno']})")
                if len(self.functions[module_name]) > 5:
                    lines.append(f"- ... 还有 {len(self.functions[module_name]) - 5} 个函数")
                lines.append("")

        # 依赖关系图
        lines.append("## 模块依赖关系图\n")
        lines.append("```mermaid")
        lines.append("graph TD")

        # 只显示项目内部的依赖关系
        internal_modules = set(self.modules.keys())
        for module in sorted(internal_modules)[:20]:  # 限制显示数量
            module_id = module.replace('.', '_').replace('-', '_')
            for imp in self.imports.get(module, []):
                imp_id = imp.replace('.', '_').replace('-', '_')
                if any(imp in m for m in internal_modules):
                    lines.append(f"    {module_id}[{module}] --> {imp_id}[{imp}]")

        lines.append("```\n")

        report = '\n'.join(lines)

        # 输出到文件
        if output_file:
            output_path = Path(output_file)
            output_path.write_text(report, encoding='utf-8')
            print(f"[INFO] 报告已保存到: {output_path}")

        return report


def main():
    parser = argparse.ArgumentParser(
        description="Python helper: analyze module/class/function structure and imports."
    )
    parser.add_argument("project_path", help="Path to a Python project")
    parser.add_argument(
        "--output",
        default="ARCHITECTURE.md",
        help="Path to the generated report file (default: ARCHITECTURE.md)",
    )
    args = parser.parse_args()

    if not Path(args.project_path).exists():
        print(f"[ERROR] 项目路径不存在: {args.project_path}")
        sys.exit(1)

    analyzer = ArchitectureAnalyzer(args.project_path)
    analyzer.analyze()
    analyzer.generate_report(args.output)


if __name__ == '__main__':
    main()
