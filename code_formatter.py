#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Code Formatter Skill
智能代码格式化工具
作者: Atlas AI Agent
版本: 1.0.0
"""

import sys
import os
import subprocess
import argparse
from pathlib import Path
from typing import List, Tuple
import re

class CodeFormatter:
    """代码格式化器"""

    def __init__(self):
        self.version = "1.0.0"

    def print_help(self):
        """打印帮助信息"""
        help_text = f"""
==========================================
✨ Code Formatter v{self.version}
==========================================

功能:
  📝 自动格式化代码
  🔧 支持多种语言 (Python, JS, TS, YAML, JSON)
  🎨 多种代码风格 (PEP8, Airbnb, Google)
  🔄 保存时自动格式化
  📊 代码质量检查

使用方法:
  {sys.argv[0]} <command> [options]

命令:
  format        格式化代码
  check         检查代码
  fix           修复问题
  config        配置管理
  help          显示此帮助

示例:
  {sys.argv[0]} format -f file.py --style pep8
  {sys.argv[0]} format -d ./src/
  {sys.argv[0]} check -f file.py
  {sys.argv[0]} fix -f file.py

支持的语言:
  - python      Python (PEP8, Google, Airbnb)
  - javascript  JavaScript (Airbnb, Standard)
  - typescript  TypeScript (Airbnb)
  - yaml        YAML
  - json        JSON
  - auto        自动检测

代码风格:
  - pep8         Python PEP8
  - google       Python Google
  - airbnb       JS/TS Airbnb
  - standard     JS Standard
  - default      默认风格

==========================================
"""
        print(help_text)

    def detect_language(self, file_path: str) -> str:
        """检测文件语言"""
        path = Path(file_path).resolve()
        ext = path.suffix.lower()

        language_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.jsx': 'javascript',
            '.tsx': 'typescript',
            '.yaml': 'yaml',
            '.yml': 'yaml',
            '.json': 'json',
            '.html': 'html',
            '.css': 'css',
            '.md': 'markdown',
        }

        return language_map.get(ext, 'unknown')

    def format_python(self, file_path: str, style: str = 'pep8', auto_save: bool = False):
        """格式化 Python 代码"""
        try:
            if style == 'google':
                # 使用 yapf 格式化
                cmd = ['yapf', '--in-place', '--style=google', file_path]
            else:
                # 默认使用 autopep8
                cmd = ['autopep8', '--in-place', '--aggressive', '--aggressive', file_path]

            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode == 0:
                print(f"✅ Python 格式化成功: {file_path}")
                return True
            else:
                print(f"❌ Python 格式化失败: {file_path}")
                print(f"错误: {result.stderr}")
                return False

        except FileNotFoundError:
            print("⚠️  未安装 autopep8/yapf")
            return False

    def format_javascript(self, file_path: str, style: str = 'airbnb', auto_save: bool = False):
        """格式化 JavaScript 代码"""
        try:
            if style == 'standard':
                cmd = ['npx', 'prettier', '--write', file_path]
            else:
                cmd = ['npx', 'prettier', '--write', '--single-quote', '--semi', '--print-width', '100', file_path]

            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode == 0:
                print(f"✅ JavaScript 格式化成功: {file_path}")
                return True
            else:
                print(f"❌ JavaScript 格式化失败: {file_path}")
                print(f"错误: {result.stderr}")
                return False

        except FileNotFoundError:
            print("⚠️  未安装 prettier")
            return False

    def format_typescript(self, file_path: str, style: str = 'airbnb', auto_save: bool = False):
        """格式化 TypeScript 代码"""
        try:
            if style == 'standard':
                cmd = ['npx', 'prettier', '--write', file_path]
            else:
                cmd = ['npx', 'prettier', '--write', '--single-quote', '--semi', '--print-width', '100', file_path]

            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode == 0:
                print(f"✅ TypeScript 格式化成功: {file_path}")
                return True
            else:
                print(f"❌ TypeScript 格式化失败: {file_path}")
                print(f"错误: {result.stderr}")
                return False

        except FileNotFoundError:
            print("⚠️  未安装 prettier")
            return False

    def format_yaml(self, file_path: str, auto_save: bool = False):
        """格式化 YAML 代码"""
        try:
            cmd = ['python3', '-c',
                   'import yaml, sys; yaml.safe_dump(yaml.safe_load(open(sys.argv[1])), sys.stdout, sort_keys=False, indent=2)'] + [file_path]

            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode == 0:
                with open(file_path, 'w') as f:
                    f.write(result.stdout)
                print(f"✅ YAML 格式化成功: {file_path}")
                return True
            else:
                print(f"❌ YAML 格式化失败: {file_path}")
                return False

        except Exception as e:
            print(f"❌ YAML 格式化错误: {e}")
            return False

    def format_json(self, file_path: str, auto_save: bool = False):
        """格式化 JSON 代码"""
        try:
            with open(file_path, 'r') as f:
                import json
                data = json.load(f)

            with open(file_path, 'w') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

            print(f"✅ JSON 格式化成功: {file_path}")
            return True

        except Exception as e:
            print(f"❌ JSON 格式化错误: {e}")
            return False

    def format_code(self, file_path: str, style: str = 'default', auto_save: bool = False):
        """格式化代码"""
        path = Path(file_path).resolve()

        if not path.exists():
            print(f"❌ 文件不存在: {file_path}")
            return False

        language = self.detect_language(str(path))

        if language == 'unknown':
            print(f"⚠️  未知文件格式: {file_path}")
            return False

        print(f"🔄 格式化 {language.upper()} 文件: {file_path}")

        # 根据语言格式化
        if language == 'python':
            return self.format_python(file_path, style, auto_save)
        elif language == 'javascript':
            return self.format_javascript(file_path, style, auto_save)
        elif language == 'typescript':
            return self.format_typescript(file_path, style, auto_save)
        elif language == 'yaml':
            return self.format_yaml(file_path, auto_save)
        elif language == 'json':
            return self.format_json(file_path, auto_save)
        else:
            print(f"⚠️  不支持格式化: {language}")
            return False

    def format_directory(self, dir_path: str, style: str = 'default', auto_save: bool = False, pattern: str = None):
        """格式化目录"""
        path = Path(dir_path).resolve()

        if not path.exists():
            print(f"❌ 目录不存在: {dir_path}")
            return

        print(f"🔄 格式化目录: {dir_path}")

        # 查找所有文件
        if pattern:
            files = list(path.rglob(pattern))
        else:
            files = list(path.rglob('*'))

        # 筛选文件
        excluded_exts = ['.git', '__pycache__', 'node_modules', '.venv', 'venv']
        files = [f for f in files if f.is_file() and not any(f.parts[i].startswith(excluded_exts[i]) for i in range(len(excluded_exts)) if i < len(f.parts))]

        print(f"   找到 {len(files)} 个文件")

        # 格式化每个文件
        success_count = 0
        for file_path in files:
            if self.format_code(str(file_path), style, auto_save):
                success_count += 1

        print(f"✅ 格式化完成: {success_count}/{len(files)} 个文件")

    def check_python(self, file_path: str):
        """检查 Python 代码质量"""
        try:
            result = subprocess.run(['flake8', file_path], capture_output=True, text=True)

            if result.returncode == 0:
                print(f"✅ Python 代码质量良好: {file_path}")
                return True
            else:
                print(f"⚠️  Python 代码质量问题:")
                print(result.stdout)
                return False

        except FileNotFoundError:
            print("⚠️  未安装 flake8")
            return False

    def check_javascript(self, file_path: str):
        """检查 JavaScript 代码质量"""
        try:
            result = subprocess.run(['eslint', file_path], capture_output=True, text=True)

            if result.returncode == 0:
                print(f"✅ JavaScript 代码质量良好: {file_path}")
                return True
            else:
                print(f"⚠️  JavaScript 代码质量问题:")
                print(result.stdout)
                return False

        except FileNotFoundError:
            print("⚠️  未安装 eslint")
            return False

    def check_code(self, file_path: str, verbose: bool = False):
        """检查代码质量"""
        path = Path(file_path).resolve()

        if not path.exists():
            print(f"❌ 文件不存在: {file_path}")
            return

        language = self.detect_language(str(path))

        if language == 'unknown':
            print(f"⚠️  未知文件格式: {file_path}")
            return

        print(f"🔍 检查 {language.upper()} 代码: {file_path}")

        # 根据语言检查
        if language == 'python':
            self.check_python(file_path)
        elif language == 'javascript':
            self.check_javascript(file_path)
        else:
            print(f"⚠️  暂不支持质量检查: {language}")

    def fix_python(self, file_path: str):
        """修复 Python 代码"""
        try:
            result = subprocess.run(['autopep8', '--in-place', '--aggressive', '--aggressive', file_path], capture_output=True, text=True)
            print(f"✅ Python 代码修复完成: {file_path}")
        except FileNotFoundError:
            print("⚠️  未安装 autopep8")

    def fix_javascript(self, file_path: str):
        """修复 JavaScript 代码"""
        try:
            result = subprocess.run(['npx', 'prettier', '--write', file_path], capture_output=True, text=True)
            print(f"✅ JavaScript 代码修复完成: {file_path}")
        except FileNotFoundError:
            print("⚠️  未安装 prettier")

    def fix_code(self, file_path: str):
        """修复代码"""
        path = Path(file_path).resolve()

        if not path.exists():
            print(f"❌ 文件不存在: {file_path}")
            return

        language = self.detect_language(str(path))

        print(f"🔧 修复 {language.upper()} 代码: {file_path}")

        if language == 'python':
            self.fix_python(file_path)
        elif language == 'javascript':
            self.fix_javascript(file_path)
        else:
            print(f"⚠️  暂不支持修复: {language}")

    def generate_config(self):
        """生成配置文件"""
        config = '''version: "2.0"

# Python 配置
python:
  style: pep8
  max_line_length: 88
  auto_fix: true

# JavaScript 配置
javascript:
  style: airbnb
  auto_fix: true

# 通用配置
general:
  verbose: false
  auto_save: true

# Git Hook 配置
git:
  enabled: true
  commit_hook: true
'''

        with open('.code-formatter.yaml', 'w') as f:
            f.write(config)

        print("✅ 配置文件已生成: .code-formatter.yaml")

    def show_config(self):
        """显示配置"""
        if Path('.code-formatter.yaml').exists():
            with open('.code-formatter.yaml', 'r') as f:
                print(f.read())
        else:
            print("⚠️  配置文件不存在，请先生成")

    def validate_config(self):
        """验证配置"""
        if Path('.code-formatter.yaml').exists():
            print("✅ 配置文件存在")
            self.show_config()
        else:
            print("⚠️  配置文件不存在，请先生成")

def main():
    parser = argparse.ArgumentParser(
        description='Code Formatter - 智能代码格式化工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  {0} format -f file.py --style pep8
  {0} format -d ./src/
  {0} check -f file.py
  {0} fix -f file.py
  {0} config --generate
""".format(sys.argv[0])
    )

    parser.add_argument('command', nargs='?', help='执行命令')
    parser.add_argument('-f', '--file', help='文件路径')
    parser.add_argument('-d', '--directory', help='目录路径')
    parser.add_argument('-s', '--style', help='代码风格', default='default')
    parser.add_argument('--auto-save', action='store_true', help='自动保存')
    parser.add_argument('-p', '--pattern', help='文件模式')
    parser.add_argument('-v', '--verbose', action='store_true', help='详细输出')
    parser.add_argument('--generate', action='store_true', help='生成配置')
    parser.add_argument('--show', action='store_true', help='显示配置')
    parser.add_argument('--validate', action='store_true', help='验证配置')

    args = parser.parse_args()

    if not args.command or args.command == 'help':
        formatter = CodeFormatter()
        formatter.print_help()
        return

    formatter = CodeFormatter()

    if args.command == 'format':
        if args.directory:
            formatter.format_directory(args.directory, args.style, args.auto_save, args.pattern)
        elif args.file:
            formatter.format_code(args.file, args.style, args.auto_save)
        else:
            print("❌ 错误: 请指定文件或目录")

    elif args.command == 'check':
        if args.file:
            formatter.check_code(args.file, args.verbose)
        else:
            print("❌ 错误: 请指定文件")

    elif args.command == 'fix':
        if args.file:
            formatter.fix_code(args.file)
        else:
            print("❌ 错误: 请指定文件")

    elif args.command == 'config':
        if args.generate:
            formatter.generate_config()
        elif args.show:
            formatter.show_config()
        elif args.validate:
            formatter.validate_config()
        else:
            formatter.generate_config()
            print("✅ 配置文件已生成")

    else:
        print(f"❌ 错误: 未知命令 '{args.command}'")
        formatter.print_help()

if __name__ == '__main__':
    main()
