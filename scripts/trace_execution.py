#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python helper: 粗略追踪 Python 函数调用链并输出 Mermaid 流程图。

这个脚本是 codebase-learning-analyzer 的可选辅助工具，只适用于 Python 仓库。
"""

import ast
import sys
import argparse
from pathlib import Path
from collections import defaultdict
from typing import Dict, List, Set


class ExecutionTracer:
    """追踪函数执行流程"""

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()
        self.functions = {}  # 函数名 -> (文件路径, 行号, AST节点)
        self.call_graph = defaultdict(list)  # 函数 -> 调用的函数列表

    def trace(self, target_function: str):
        """追踪目标函数的执行流程"""
        print(f"[INFO] 追踪函数: {target_function}")

        # 1. 扫描所有 Python 文件，构建函数索引
        self._build_function_index()

        # 2. 查找目标函数
        if target_function not in self.functions:
            print(f"[ERROR] 未找到函数: {target_function}")
            return None

        # 3. 分析调用关系
        self._analyze_calls()

        # 4. 生成调用链
        call_chain = self._build_call_chain(target_function)

        print(f"[INFO] 追踪完成")
        return call_chain

    def _build_function_index(self):
        """构建函数索引"""
        python_files = list(self.project_path.rglob('*.py'))
        print(f"[INFO] 扫描 {len(python_files)} 个文件")

        for file_path in python_files:
            if '__pycache__' in str(file_path):
                continue

            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                tree = ast.parse(content, filename=str(file_path))

                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        self.functions[node.name] = (file_path, node.lineno, node)
                    elif isinstance(node, ast.ClassDef):
                        for item in node.body:
                            if isinstance(item, ast.FunctionDef):
                                full_name = f"{node.name}.{item.name}"
                                self.functions[full_name] = (file_path, item.lineno, item)

            except Exception as e:
                print(f"[WARN] 无法解析文件 {file_path}: {e}")

    def _analyze_calls(self):
        """分析函数调用关系"""
        for func_name, (file_path, lineno, node) in self.functions.items():
            for child in ast.walk(node):
                if isinstance(child, ast.Call):
                    if isinstance(child.func, ast.Name):
                        called_func = child.func.id
                        self.call_graph[func_name].append(called_func)
                    elif isinstance(child.func, ast.Attribute):
                        called_func = child.func.attr
                        self.call_graph[func_name].append(called_func)

    def _build_call_chain(self, target_function: str, visited=None, depth=0, max_depth=5) -> List:
        """构建调用链"""
        if visited is None:
            visited = set()

        if depth > max_depth or target_function in visited:
            return []

        visited.add(target_function)
        chain = []

        if target_function in self.functions:
            file_path, lineno, node = self.functions[target_function]
            rel_path = file_path.relative_to(self.project_path)

            chain.append({
                'function': target_function,
                'file': str(rel_path),
                'line': lineno,
                'calls': []
            })

            # 递归构建子调用链
            for called_func in self.call_graph.get(target_function, []):
                if called_func in self.functions:
                    sub_chain = self._build_call_chain(called_func, visited.copy(), depth + 1, max_depth)
                    if sub_chain:
                        chain[0]['calls'].extend(sub_chain)

        return chain

    def generate_flowchart(self, call_chain: List, output_file: str = None) -> str:
        """生成 Mermaid 流程图"""
        lines = []
        lines.append("# 执行流程图\n")

        if not call_chain:
            lines.append("未找到调用链\n")
            return '\n'.join(lines)

        # 生成 Mermaid 图
        lines.append("```mermaid")
        lines.append("graph TD")

        node_counter = [0]
        node_map = {}

        def add_nodes(chain, parent_id=None):
            for item in chain:
                node_counter[0] += 1
                node_id = f"N{node_counter[0]}"
                func_name = item['function']
                file_ref = f"{item['file']}:{item['line']}"

                node_map[func_name] = node_id
                lines.append(f"    {node_id}[\"{func_name}<br/>{file_ref}\"]")

                if parent_id:
                    lines.append(f"    {parent_id} --> {node_id}")

                if item['calls']:
                    add_nodes(item['calls'], node_id)

        add_nodes(call_chain)
        lines.append("```\n")

        # 添加详细说明
        lines.append("## 调用链详情\n")

        def add_details(chain, level=0):
            indent = "  " * level
            for item in chain:
                lines.append(f"{indent}- **{item['function']}** (`{item['file']}:{item['line']}`)")
                if item['calls']:
                    add_details(item['calls'], level + 1)

        add_details(call_chain)

        report = '\n'.join(lines)

        # 输出到文件
        if output_file:
            output_path = Path(output_file)
            output_path.write_text(report, encoding='utf-8')
            print(f"[INFO] 流程图已保存到: {output_path}")

        return report


def main():
    parser = argparse.ArgumentParser(
        description="Python helper: trace a function call chain in a Python project."
    )
    parser.add_argument("project_path", help="Path to a Python project")
    parser.add_argument(
        "--function",
        required=True,
        dest="target_function",
        help="Function or Class.method name to trace",
    )
    parser.add_argument(
        "--output",
        default="FLOWCHART.md",
        help="Path to the generated flowchart file (default: FLOWCHART.md)",
    )
    args = parser.parse_args()

    if not Path(args.project_path).exists():
        print(f"[ERROR] 项目路径不存在: {args.project_path}")
        sys.exit(1)

    tracer = ExecutionTracer(args.project_path)
    call_chain = tracer.trace(args.target_function)

    if call_chain:
        tracer.generate_flowchart(call_chain, args.output)


if __name__ == '__main__':
    main()
