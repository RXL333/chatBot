# 🤖 AI 聊天机器人

一个基于 OpenRouter API 的智能对话机器人，使用 Python 开发，支持多种 AI 模型接入，能够进行流畅的智能对话。

## 📌 项目简介

本项目是一个轻量级的 AI 聊天机器人框架，通过调用 OpenRouter API 实现与各种大语言模型的交互。它支持对话上下文记忆、token 使用统计、对话历史管理等功能，适合个人开发者学习和使用。

## ✨ 核心功能

- **多模型支持**：支持接入 OpenRouter 平台上的多种 AI 模型
- **对话上下文**：自动保存对话历史，支持多轮对话
- **Token 统计**：实时统计对话使用的 token 数量
- **历史管理**：支持清空对话历史，重新开始对话
- **灵活配置**：可通过参数自定义模型、温度、最大 token 数等
- **调试功能**：内置详细的调试信息输出，方便排查问题

## 🛠️ 技术栈

| 技术 | 说明 |
|------|------|
| Python | 编程语言 |
| requests | HTTP 请求库 |
| python-dotenv | 环境变量管理 |
| OpenRouter API | AI 模型接入平台 |

## 📋 环境要求

- Python 3.7+
- 支持的系统：Windows、macOS、Linux

## 🚀 安装步骤

### 1. 克隆项目

```bash
git clone https://github.com/your-username/chatbot.git
cd chatbot
```

### 2. 创建虚拟环境（推荐）

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

如果没有 requirements.txt，手动安装依赖：

```bash
pip install requests python-dotenv
```

### 4. 配置环境变量

在项目根目录创建 `.env` 文件，添加以下内容：

```env
OPENROUTER_API_KEY=your_api_key_here
```

### 5. 获取 API Key

1. 访问 [OpenRouter 官网](https://openrouter.ai/)
2. 注册账号
3. 在个人中心获取 API Key
4. 将 API Key 填入 `.env` 文件

## 💡 使用方法

### 基础使用

```python
from main import ChatBot

# 初始化聊天机器人
bot = ChatBot("your_api_key")

# 开始对话
response, usage = bot.chat("你好，请介绍一下自己")
print(response)

# 查看 token 使用情况
bot.show_usage()
```

### 命令行交互

```bash
python main.py
```

### 自定义模型

```python
# 使用不同的模型
bot = ChatBot(api_key, model="openai/gpt-4")
bot = ChatBot(api_key, model="anthropic/claude-3-opus")
```

### 自定义系统提示

```python
# 设置自定义系统提示
bot = ChatBot(api_key, system_prompt="你是一个专业的编程助手")
```

## 📁 项目结构

```
chatbot/
├── main.py          # 主程序文件
├── .env             # 环境变量配置（需自行创建）
├── .gitignore       # Git 忽略文件
└── README.md        # 项目说明文档
```

## 🔧 配置说明

### 模型参数

在 `ChatBot` 类初始化时可以传入以下参数：

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| api_key | str | 必填 | OpenRouter API Key |
| model | str | stepfun/step-3.5-flash:free | 使用的模型 |

### chat 方法参数

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| user_input | str | 必填 | 用户输入 |
| system_prompt | str | 你是一个有帮助的AI助手 | 系统提示词 |

### 可用模型推荐

| 模型名称 | 说明 |
|----------|------|
| stepfun/step-3.5-flash:free | 免费模型，速度快 |
| openai/gpt-4 | GPT-4 模型 |
| anthropic/claude-3-opus | Claude 3 Opus |
| google/gemini-pro | Google Gemini |

## 🔨 贡献指南

欢迎大家为项目贡献代码！请遵循以下步骤：

1. **Fork 本项目**
2. **创建特性分支**：`git checkout -b feature/your-feature`
3. **提交更改**：`git commit -m 'Add some feature'`
4. **推送分支**：`git push origin feature/your-feature`
5. **提交 Pull Request**

### 代码规范

- 使用 4 空格缩进
- 变量命名使用下划线分隔
- 添加必要的注释说明
- 确保代码能够正常运行

## 📄 许可证

本项目采用 MIT 许可证，详见 [LICENSE](LICENSE) 文件。

## 📧 联系方式

- 作者：Your Name
- 邮箱：your.email@example.com
- GitHub：[your-github-username](https://github.com/your-username)

## 🙏 致谢

感谢以下项目和服务：

- [OpenRouter](https://openrouter.ai/) - 提供 AI 模型接入服务
- [Python](https://www.python.org/) - 优秀的编程语言
- 所有为本项目提供帮助的开发者

---

如果你觉得这个项目对你有帮助，欢迎 Star ⭐ 支持！
