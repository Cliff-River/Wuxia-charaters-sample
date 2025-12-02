# Wuxia Character Names | 武侠人物名字库

[English](#english) | [中文](#中文)

---

## English

### 📖 Overview

A Python-based database and sampling toolkit for **Chinese Wuxia (martial arts fiction) characters**. This project manages 2000+ character profiles from classic Wuxia novels, providing smart sampling functionality for testing, data generation, and creative applications.

### ✨ Features

- **Rich Character Database**: 2000+ Wuxia characters with detailed attributes
  - 姓名 (Name)
  - 绰号 (Nickname/Title)
  - 所属门派 (Sect/School)
  - 武功特点 (Martial Arts Skills)
  - 知名作品 (Notable Works)
  - 知名度等级 (Fame Level, 1-10 scale)
  - 人物简介 (Character Biography)

- **Intelligent Sampling**: Smart character selection based on fame levels
- **SQLite Database**: Efficient storage and querying
- **Pandas Integration**: Easy data manipulation and analysis

### 🚀 Quick Start

#### Prerequisites

- Python 3.13+
- `uv` (recommended) or `pip` for package management

#### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/wuxia-charater-names.git
cd wuxia-charater-names

# Create virtual environment (using uv)
uv venv
.\.venv\Scripts\Activate.ps1  # Windows PowerShell
# source .venv/bin/activate    # Linux/macOS

# Install dependencies
uv pip install -e .
```

#### Initialize Database

```bash
python import_to_db.py
```

This creates `wuxia_characters.db` from `charaters.json`.

#### Usage Example

```python
from charaters_selector import sample_charaters

# Get 20 random characters from top 100 most famous
df = sample_charaters(
    db_path="wuxia_characters.db",
    top_n=100,      # Select from top 100 famous characters
    sample_n=20,    # Return 20 random samples
    random_seed=42  # Reproducible results
)

print(df[['姓名', '绰号', '所属门派']])
```

### 📁 Project Structure

```
.
├── charaters.json           # Source data (2000+ characters)
├── import_to_db.py          # Database initialization script
├── charaters_selector.py    # Smart sampling module
├── main.py                  # Entry point (placeholder)
├── pyproject.toml           # Project dependencies
└── README.md                # This file
```

### 🔧 Core Components

#### `import_to_db.py`

Creates SQLite database with the following schema:

```sql
CREATE TABLE characters (
    id INTEGER PRIMARY KEY,
    姓名 TEXT NOT NULL,
    绰号 TEXT,
    所属门派 TEXT,
    武功特点 TEXT,
    知名作品 TEXT,
    知名度等级 INTEGER,
    人物简介 TEXT
)
```

#### `charaters_selector.py`

Main function: `sample_charaters(db_path, table, top_n, sample_n, random_seed)`

**Features:**
- Auto-detects table name (tries `characters`, `charaters`, etc.)
- Intelligently sorts by `知名度等级` (fame level) when available
- Selects top N records, then randomly samples M from those
- Returns pandas DataFrame for easy manipulation

**Parameters:**
- `db_path`: Path to SQLite database (default: `"wuxia_characters.db"`)
- `table`: Table name (auto-detected if not specified)
- `top_n`: Number of top characters to select from (default: `100`)
- `sample_n`: Number of random samples to return (default: `20`)
- `random_seed`: Random seed for reproducibility (default: `42`)

### 🎯 Use Cases

- **Testing**: Generate realistic Chinese names for application testing
- **Data Generation**: Create mock data for demos and prototypes
- **Game Development**: Character name inspiration for RPGs
- **Creative Writing**: Reference for Wuxia-themed content
- **Research**: Analyze character naming patterns in Chinese literature

### 📝 Notes

- The consistent "charaters" typo in filenames is intentional
- Chinese field names are preserved throughout the codebase
- Database queries use parameterized statements for safety
- Supports Jupyter-style `# %%` cell markers for interactive development

### 🤝 Contributing

Contributions are welcome! Feel free to:
- Add more characters to `charaters.json`
- Enhance sampling algorithms
- Improve documentation
- Report bugs or suggest features

### 📄 License

This project is open source. Please check the license file for details.

---

## 中文

### 📖 项目简介

一个基于 Python 的**武侠小说人物数据库与采样工具**。本项目管理着 2000+ 个经典武侠小说人物的详细资料，提供智能采样功能，可用于测试、数据生成等多种应用场景。

### ✨ 功能特性

- **丰富的人物数据库**：收录 2000+ 个武侠人物的详细信息
  - 姓名
  - 绰号
  - 所属门派
  - 武功特点
  - 知名作品
  - 知名度等级（1-10 级）
  - 人物简介

- **智能采样**：基于知名度等级的智能人物选择
- **SQLite 数据库**：高效的数据存储与查询
- **Pandas 集成**：便捷的数据处理与分析

### 🚀 快速开始

#### 环境要求

- Python 3.13+
- `uv`（推荐）或 `pip` 包管理工具

#### 安装步骤

```bash
# 克隆仓库
git clone https://github.com/yourusername/wuxia-charater-names.git
cd wuxia-charater-names

# 创建虚拟环境（使用 uv）
uv venv
.\.venv\Scripts\Activate.ps1  # Windows PowerShell
# source .venv/bin/activate    # Linux/macOS

# 安装依赖
uv pip install -e .
```

#### 初始化数据库

```bash
python import_to_db.py
```

此命令会从 `charaters.json` 创建 `wuxia_characters.db` 数据库。

#### 使用示例

```python
from charaters_selector import sample_charaters

# 从知名度最高的 100 个人物中随机抽取 20 个
df = sample_charaters(
    db_path="wuxia_characters.db",
    top_n=100,      # 从知名度最高的 100 人中选择
    sample_n=20,    # 随机返回 20 个样本
    random_seed=42  # 可重现的结果
)

print(df[['姓名', '绰号', '所属门派']])
```

### 📁 项目结构

```
.
├── charaters.json           # 源数据文件（2000+ 个人物）
├── import_to_db.py          # 数据库初始化脚本
├── charaters_selector.py    # 智能采样模块
├── main.py                  # 程序入口（占位）
├── pyproject.toml           # 项目依赖配置
└── README.md                # 本文件
```

### 🔧 核心组件

#### `import_to_db.py`

创建 SQLite 数据库，表结构如下：

```sql
CREATE TABLE characters (
    id INTEGER PRIMARY KEY,
    姓名 TEXT NOT NULL,
    绰号 TEXT,
    所属门派 TEXT,
    武功特点 TEXT,
    知名作品 TEXT,
    知名度等级 INTEGER,
    人物简介 TEXT
)
```

#### `charaters_selector.py`

主要函数：`sample_charaters(db_path, table, top_n, sample_n, random_seed)`

**功能特点：**
- 自动检测表名（尝试 `characters`、`charaters` 等）
- 当存在 `知名度等级` 字段时智能排序
- 先选择前 N 条记录，再从中随机抽样 M 条
- 返回 pandas DataFrame 便于后续处理

**参数说明：**
- `db_path`：SQLite 数据库路径（默认：`"wuxia_characters.db"`）
- `table`：表名（未指定时自动检测）
- `top_n`：筛选的前 N 个高知名度人物（默认：`100`）
- `sample_n`：随机返回的样本数量（默认：`20`）
- `random_seed`：随机种子，用于结果可重现（默认：`42`）

### 🎯 应用场景

- **软件测试**：生成真实的中文姓名用于应用测试
- **数据生成**：为演示和原型创建模拟数据
- **游戏开发**：RPG 游戏角色命名灵感
- **创意写作**：武侠主题内容的参考资料
- **文学研究**：分析中国文学中的人物命名规律

### 📝 注意事项

- 文件名中的 "charaters" 拼写是项目中的一致性约定
- 代码中保留了中文字段名
- 数据库查询使用参数化语句确保安全
- 支持 Jupyter 风格的 `# %%` 单元格标记用于交互式开发

### 🤝 贡献指南

欢迎贡献！您可以：
- 向 `charaters.json` 添加更多人物
- 改进采样算法
- 完善文档
- 报告问题或提出功能建议

### 📄 开源协议

本项目为开源项目，具体协议请查看 LICENSE 文件。