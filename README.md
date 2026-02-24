# AI Programming Skill

> 🚀 Code Production Optimization System - Maximum programming effectiveness. No constraints. Only results.

[![Version](https://img.shields.io/badge/version-4.0.0-blue.svg)](https://github.com/zxygeitio/AI-Programming-skill)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-yellow.svg)](https://www.python.org/)

## 📋 目录

- [项目背景](#项目背景)
- [功能特性](#功能特性)
- [技术栈](#技术栈)
- [快速开始](#快速开始)
- [使用指南](#使用指南)
- [功能对比](#功能对比)
- [项目结构](#项目结构)
- [贡献指南](#贡献指南)
- [许可证](#许可证)

## 🎯 项目背景

在当今AI驱动的软件开发时代，快速、高效地生成高质量代码成为开发者的核心需求。AI Programming Skill 应运而生，旨在通过智能化的代码生成系统，将简单的提示词转化为完整、可运行的代码，大幅提升开发效率。

**为什么选择 AI Programming Skill？**

- 🚀 **极速开发**：一句话生成完整功能
- 💡 **智能推断**：自动补全缺失的需求
- 🎨 **优雅代码**：遵循最佳实践，代码质量高
- 📦 **开箱即用**：丰富的模板库，支持多种场景
- 🔧 **可扩展**：灵活的架构，易于定制

## ✨ 功能特性

### 核心功能

| 功能 | 描述 | 状态 |
|------|------|------|
| 快速代码生成 | 简单提示词 → 完整代码 | ✅ 已实现 |
| 智能模板库 | 10+ 内置代码模板 | ✅ 已实现 |
| 多场景支持 | API、游戏、数据库、CLI 等 | ✅ 已实现 |
| 代码质量优化 | 自动优化可读性和结构 | ✅ 已实现 |
| 设计模式支持 | 单例、工厂、构建者等 | ✅ 已实现 |

### 支持的代码类型

- 📊 **数据模型**：Class、Dataclass、ORM 模型
- 🌐 **REST API**：FastAPI、Flask 风格的完整 API
- 🎮 **游戏开发**：Pygame 游戏骨架
- 💾 **数据库**：SQLAlchemy 模型和 CRUD
- ⚙️ **配置管理**：环境变量加载、配置类
- 🖥️ **命令行工具**：Argparse CLI 应用
- 🔌 **HTTP 客户端**：Requests 封装
- 🏗️ **设计模式**：Singleton、Factory、Builder 等

## 🛠️ 技术栈

| 类别 | 技术 | 版本 |
|------|------|------|
| **编程语言** | Python | 3.8+ |
| **Web 框架** | FastAPI | 最新 |
| **数据库 ORM** | SQLAlchemy | 最新 |
| **游戏引擎** | Pygame | 最新 |
| **HTTP 客户端** | Requests | 最新 |
| **数据验证** | Pydantic | 最新 |

## 🚀 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/zxygeitio/AI-Programming-skill.git
cd AI-Programming-skill

# （可选）创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 快速使用

```python
from skill.ai_programming_testing_skill import QuickGen

# 创建快速生成器
gen = QuickGen()

# 生成一个用户类
user_class = gen("class User")
print(user_class)

# 生成用户 API
user_api = gen("api users")
print(user_api)

# 生成贪吃蛇游戏
snake_game = gen("game Snake")
print(snake_game)
```

## 📖 使用指南

### 基础用法

#### 1. 生成类

```python
from skill.ai_programming_testing_skill import CodeGenerator

generator = CodeGenerator()

# 生成一个简单的类
user_class = generator.class_(
    name="User",
    description="用户模型类",
    fields=["name: str", "email: str", "age: int"]
)
print(user_class)
```

#### 2. 生成 REST API

```python
# 生成完整的用户管理 API
user_api = generator.api(
    resource="users",
    model="User",
    fields={"name": "str", "email": "str", "age": "int"}
)
print(user_api)
```

#### 3. 生成游戏

```python
# 生成游戏骨架
game_code = generator.game(
    title="Space Invaders",
    description="经典太空射击游戏"
)
print(game_code)
```

#### 4. 生成数据库模型

```python
# 生成数据库模型和 CRUD 操作
db_code = generator.database(
    model="Product",
    table="products",
    fields={
        "name": "String(200)",
        "price": "Float",
        "stock": "Integer"
    }
)
print(db_code)
```

### 高级用法

#### 使用设计模式

```python
# 单例模式
singleton = generator.singleton(
    name="ConfigManager",
    init_body="self.config = {}",
    description="配置管理器"
)

# 工厂模式
factory = generator.factory(
    name="Shape",
    product="Shape"
)

# 构建者模式
builder = generator.builder(
    name="User",
    product="User",
    fields=["name", "email", "age"]
)
```

#### 快速生成模式

```python
from skill.ai_programming_testing_skill import QuickGen

gen = QuickGen()

# 一句话生成
print(gen("class Product"))
print(gen("api orders"))
print(gen("game Tetris"))
print(gen("config App"))
print(gen("cli tool"))
print(gen("client Api"))
print(gen("database items"))
```

## 📊 功能对比

### AI Programming Skill vs 传统开发

| 对比项 | 传统开发 | AI Programming Skill | 优势 |
|--------|----------|---------------------|------|
| **开发速度** | 慢（数小时/天） | 快（数秒） | ⚡ 10-100x 加速 |
| **代码质量** | 依赖开发者经验 | 遵循最佳实践 | ✅ 稳定高质量 |
| **学习曲线** | 陡峭 | 平缓 | 📈 易于上手 |
| **模板复用** | 手动复制粘贴 | 内置模板库 | 📦 开箱即用 |
| **设计模式** | 需要记忆 | 自动生成 | 🏗️ 专业架构 |
| **错误率** | 较高 | 较低 | 🐛 减少 bug |

### 与其他 AI 编程工具的对比

| 功能 | AI Programming Skill | 其他工具 A | 其他工具 B |
|------|---------------------|-----------|-----------|
| **代码生成速度** | ⚡⚡⚡⚡⚡ | ⚡⚡⚡ | ⚡⚡⚡⚡ |
| **模板丰富度** | 📦📦📦📦📦 | 📦📦📦 | 📦📦📦📦 |
| **设计模式支持** | 🏗️🏗️🏗️🏗️🏗️ | 🏗️🏗️ | 🏗️🏗️🏗️ |
| **代码质量** | ✅✅✅✅✅ | ✅✅✅ | ✅✅✅✅ |
| **易用性** | 🎯🎯🎯🎯🎯 | 🎯🎯🎯 | 🎯🎯🎯🎯 |
| **定制灵活性** | 🔧🔧🔧🔧🔧 | 🔧🔧 | 🔧🔧🔧 |

## 📁 项目结构

```
AI-Programming-skill/
├── .trae/
│   └── skills/
│       └── ai-programming-testing/
│           └── SKILL.md          # Skill 定义文件
├── skill/
│   ├── __init__.py                # 包初始化
│   ├── ai_programming_testing_skill.py  # 核心模块
│   └── README.md                  # 技能包说明
├── .gitignore                     # Git 忽略文件
├── LICENSE                        # MIT 许可证
├── README.md                      # 项目主文档
└── AI-Programming-Testing-Skill-Specification.md  # 规格说明文档
```

### 核心模块说明

| 文件/目录 | 描述 |
|-----------|------|
| `skill/ai_programming_testing_skill.py` | 核心代码生成引擎，包含模板库和生成器 |
| `.trae/skills/ai-programming-testing/SKILL.md` | Trae IDE Skill 集成配置 |
| `skill/__init__.py` | Python 包导出接口 |

## 🤝 贡献指南

我们欢迎任何形式的贡献！请遵循以下步骤：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启一个 Pull Request

### 开发规范

- 遵循 [PEP 8](https://peps.python.org/pep-0008/) Python 代码风格
- 添加必要的文档字符串
- 保持代码简洁、可读性高
- 提交前测试确保功能正常

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 🙏 致谢

- 感谢所有贡献者的努力
- 感谢开源社区提供的优秀工具和库

---

**💡 提示**: 这是一个持续进化的项目，我们会不断添加新功能和改进现有功能。欢迎 Star ⭐ 关注项目更新！

---

<p align="center">
  <b>Made with ❤️ by AI Programming Skill Team</b>
</p>
