# AI 编程学习助手

帮助大学生通过 AI 辅助学习软件开发的 Web 应用。

## 功能

- **代码解释器**：粘贴代码，AI 逐行解释
- **练习题**：内置编程练习题库
- **学习进度**：记录和查看学习历史

## 快速开始

### 1. 环境准备

确保已安装 Python 3.8+。

### 2. 安装依赖

```bash
cd ai-learning-assistant

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境（Windows）
venv\Scripts\activate

# 激活虚拟环境（Mac/Linux）
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 3. 配置 API Key（可选）

如果你想使用 AI 解释功能：

1. 访问 [Claude Console](https://console.anthropic.com/) 获取 API Key
2. 编辑 `config.py`，填入你的 API Key：

```python
CLAUDE_API_KEY = "sk-ant-xxx..."
```

如果没有配置 API Key，将使用 Mock 模式（模拟解释）。

### 4. 启动应用

```bash
python app.py
```

浏览器访问 http://127.0.0.1:5000

## 项目结构

```
ai-learning-assistant/
├── app.py              # Flask 应用入口
├── config.py           # 配置文件（需填入 API Key）
├── config.example.py   # 配置模板
├── requirements.txt    # Python 依赖
├── static/             # 静态文件（CSS/JS）
├── templates/          # HTML 模板
├── data/               # 本地数据存储（JSON）
└── utils/              # 工具模块
    ├── ai_client.py    # AI API 封装
    └── storage.py      # 数据存储封装
```

## 使用指南

### 代码解释

1. 选择编程语言
2. 粘贴你想理解的代码
3. 点击"解释代码"
4. 阅读 AI 的逐行解释

### 学习历史

- 所有代码解释自动保存
- 在"学习进度"页面查看历史
- 可以清空历史记录

## 技术栈

- **后端**：Python + Flask
- **前端**：HTML + TailwindCSS + 原生 JavaScript
- **AI**：Claude API (Anthropic)
- **存储**：本地 JSON 文件

## 后续开发计划

- [ ] AI 智能出题（根据学习历史生成个性化练习）
- [ ] 代码收藏功能
- [ ] 学习统计图表
- [ ] 错题本功能

## 许可证

MIT License
