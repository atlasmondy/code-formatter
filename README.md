# Code Formatter Skill

智能代码格式化工具，支持多种语言和代码风格。

## 功能

- 📝 自动格式化代码
- 🔧 支持多种语言（Python, JS, TS, HTML, CSS, YAML, JSON）
- 🎨 多种代码风格（Google, PEP8, Airbnb, 楼层 2.0）
- 🔄 保存时自动格式化
- 📊 代码质量检查
- 🎯 修复常见问题

## 安装

```bash
# 通过 ClawHub 安装
clawdhub install code-formatter

# 或直接使用
python3 code_formatter.py
```

## 使用方法

### 1. 基础格式化

```bash
# 格式化单个文件
./code_formatter.py format -f file.py

# 格式化整个目录
./code_formatter.py format -d ./src/

# 自动格式化并保存
./code_formatter.py format -f file.py --auto-save
```

### 2. 多种代码风格

```bash
# Python PEP8
./code_formatter.py format -f file.py --style pep8

# Python Google
./code_formatter.py format -f file.py --style google

# JavaScript Airbnb
./code_formatter.py format -f file.js --style airbnb

# TypeScript Airbnb
./code_formatter.py format -f file.ts --style airbnb
```

### 3. 检查代码质量

```bash
# 检查代码
./code_formatter.py check -f file.py

# 检查整个目录
./code_formatter.py check -d ./src/

# 查看问题列表
./code_formatter.py check -f file.py --verbose
```

### 4. 修复常见问题

```bash
# 自动修复
./code_formatter.py fix -f file.py

# 修复整个项目
./code_formatter.py fix -d ./src/

# 自动格式化 + 修复
./code_formatter.py format -f file.py --auto-save --fix
```

### 5. 配置文件

```bash
# 生成配置文件
./code_formatter.py config --generate

# 查看配置
./code_formatter.py config --show

# 验证配置
./code_formatter.py config --validate
```

## 支持的语言

### 编程语言
- ✅ Python (PEP8, Google, NumPy, YAPF)
- ✅ JavaScript (Airbnb, Standard)
- ✅ TypeScript (Airbnb, Standard)
- ✅ Java (Google, Checkstyle)
- ✅ Go (gofmt)
- ✅ Rust (Rustfmt)
- ✅ C++ (clang-format)

### 配置文件
- ✅ YAML
- ✅ JSON
- ✅ XML
- ✅ HTML/CSS
- ✅ Markdown

## 代码风格示例

### Python (PEP8)

**格式化前**:
```python
def hello (world) :
    print (world)
    return True
```

**格式化后**:
```python
def hello(world):
    print(world)
    return True
```

### JavaScript (Airbnb)

**格式化前**:
```javascript
const hello=(world)=>{console.log(world);return true;}
```

**格式化后**:
```javascript
const hello = (world) => {
  console.log(world);
  return true;
};
```

### YAML

**格式化前**:
```yaml
app:
  name: myapp
  port:8080
  env:
    development:true
```

**格式化后**:
```yaml
app:
  name: myapp
  port: 8080
  env:
    development: true
```

## 高级功能

### 1. 提交前检查

```bash
# 检查暂存区的文件
./code_formatter.py check --staged

# 提交前自动格式化
./code_formatter.py format --staged --auto-save
```

### 2. Git Hook 集成

```bash
# 生成 pre-commit hook
./code_formatter.py git-hook --install

# 自动格式化提交的代码
git add .
git commit -m "format code"
```

### 3. CI/CD 集成

```bash
# GitHub Actions
./code_formatter.py check -d ./src/ -o check-results.json

# GitLab CI
./code_formatter.py check -d ./src/ --exit-code
```

### 4. 批量处理

```bash
# 批量格式化项目中的所有 Python 文件
./code_formatter.py format -d ./src/ --pattern "*.py"

# 批量修复 JS 文件
./code_formatter.py fix -d ./src/ --pattern "*.js"
```

### 5. 配置模板

```bash
# 生成 Python 配置
./code_formatter.py config --template python

# 生成 JavaScript 配置
./code_formatter.py config --template javascript

# 生成 TypeScript 配置
./code_formatter.py config --template typescript
```

## 配置文件示例

### .code-formatter.yaml

```yaml
version: "2.0"

# Python 配置
python:
  style: pep8
  max_line_length: 88
  import_order:
    - standard_library
    - third_party
    - local_firmware

# JavaScript 配置
javascript:
  style: airbnb
  use_tabs: false
  indent_size: 2

# TypeScript 配置
typescript:
  style: airbnb
  strict: true

# 通用配置
general:
  auto_fix: true
  show_diff: true
  verbose: false
```

## 代码质量检查

### 检查项目

```bash
# 检查单个文件
./code_formatter.py check -f file.py

# 检查整个目录
./code_formatter.py check -d ./src/

# 输出详细报告
./code_formatter.py check -d ./src/ --verbose
```

### 常见问题

1. **未使用的导入**: `import unused`
2. **缺少类型提示**: `def func() -> None:`
3. **未使用的变量**: `x = 1`
4. **格式问题**: 不符合代码风格

### 修复建议

```bash
# 自动修复
./code_formatter.py fix -f file.py

# 生成修复计划
./code_formatter.py check -f file.py --plan
```

## 依赖

- `autopep8` - Python 格式化
- `black` - Python 黑暗模式格式化
- `yapf` - Python Google 风格
- `isort` - 导入排序
- `prettier` - JS/TS 格式化
- `js-beautify` - JS 格式化
- `eslint` - 代码质量检查
- `mypy` - 类型检查

**安装依赖**:
```bash
# Python
pip3 install autopep8 black yapf isort

# JavaScript
npm install -g prettier js-beautify eslint
```

## 性能

- **格式化速度**: ~1000 行/秒
- **内存占用**: ~50 MB
- **文件大小**: 无

## 限制

- ⚠️ **不支持模板引擎** - Jinja2, Handlebars
- ⚠️ **不支持旧版本** - Python < 3.6
- ⚠️ **需要正确安装依赖**

## 示例

### 完整工作流

```bash
# 1. 检查代码
./code_formatter.py check -d ./src/

# 2. 自动修复问题
./code_formatter.py fix -d ./src/

# 3. 格式化代码
./code_formatter.py format -d ./src/

# 4. 提交
git add .
git commit -m "format code"
```

### 自动格式化

```bash
# 安装 Git Hook
./code_formatter.py git-hook --install

# 修改代码并提交
echo "def test(): pass" > test.py
git add test.py
git commit -m "add test"
```

### CI/CD 集成

```yaml
# .github/workflows/lint.yml
name: Code Formatting

on: [push, pull_request]

jobs:
  format:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install code formatter
        run: pip install autopep8 black yapf isort

      - name: Format code
        run: autopep8 --in-place --aggressive --aggressive -r .

      - name: Check formatting
        run: black --check .

      - name: Run linter
        run: flake8 .
```

## 常见问题

### 格式化失败
- 检查文件权限
- 确保依赖已安装
- 查看详细错误日志

### 不符合预期
- 检查配置文件
- 更新代码风格配置
- 使用默认配置

### 速度慢
- 限制处理文件数量
- 禁用 verbose 模式
- 使用缓存

## 许可证

MIT License

## 支持

- 问题反馈: https://github.com/yourusername/code-formatter/issues
- 文档: https://docs.example.com/code-formatter
- 邮件: support@example.com

## 更新日志

### v1.0.0 (2026-03-20)
- ✨ 初始版本发布
- ✅ 支持多语言格式化
- ✅ 多种代码风格
- ✅ 代码质量检查
- ✅ 自动修复功能
- ✅ Git Hook 集成

---

**让代码更整洁、更专业！** ✨
