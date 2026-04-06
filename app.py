"""
AI Learning Assistant - Flask 应用入口
"""

from flask import Flask, render_template, request, jsonify
from datetime import datetime
import os

from utils.ai_client import explain_code
from utils.storage import save_explanation, get_history, clear_history

try:
    import config
except ImportError:
    print("警告: 未找到 config.py，请复制 config.example.py 为 config.py 并配置 API Key")
    config = None

app = Flask(__name__)

@app.route("/")
def index():
    """首页 - 代码解释器"""
    return render_template("index.html")

@app.route("/practice")
def practice():
    """练习题页面"""
    return render_template("practice.html")

@app.route("/progress")
def progress():
    """学习进度页面"""
    history = get_history()
    return render_template("progress.html", history=history)

@app.route("/api/explain", methods=["POST"])
def api_explain():
    """API: 解释代码"""
    data = request.get_json()
    code = data.get("code", "").strip()
    language = data.get("language", "python")

    if not code:
        return jsonify({"error": "请输入代码"}), 400

    # 检查 API Key 是否配置
    if not config or config.CLAUDE_API_KEY == "your-api-key-here":
        # Mock 模式：返回模拟响应（用于测试）
        explanation = generate_mock_explanation(code, language)
    else:
        # 调用 AI API
        explanation = explain_code(code, language, config.CLAUDE_API_KEY)

    # 保存到历史记录
    save_explanation(code, language, explanation)

    return jsonify({
        "explanation": explanation,
        "timestamp": datetime.now().isoformat()
    })

@app.route("/api/history", methods=["GET"])
def api_history():
    """API: 获取学习历史"""
    history = get_history()
    return jsonify(history)

@app.route("/api/history", methods=["DELETE"])
def api_clear_history():
    """API: 清空历史"""
    clear_history()
    return jsonify({"message": "历史已清空"})

def generate_mock_explanation(code, language):
    """生成模拟解释（当没有 API Key 时使用）"""
    lines = code.split("\n")
    explanation = f"## 代码分析（Mock 模式）\n\n"
    explanation += f"**语言**: {language}\n"
    explanation += f"**行数**: {len(lines)}\n\n"
    explanation += "### 逐行解释\n\n"

    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped:
            continue
        explanation += f"**第 {i} 行**: `{stripped[:50]}{'...' if len(stripped) > 50 else ''}`\n"

        if "def " in stripped:
            explanation += "- 定义了一个函数\n"
        elif "import " in stripped or "from " in stripped:
            explanation += "- 导入模块\n"
        elif "=" in stripped and "==" not in stripped:
            explanation += "- 变量赋值\n"
        elif "print(" in stripped:
            explanation += "- 打印输出\n"
        elif "for " in stripped:
            explanation += "- 循环语句\n"
        elif "if " in stripped:
            explanation += "- 条件判断\n"
        else:
            explanation += "- 执行语句\n"

    explanation += "\n---\n"
    explanation += "**提示**: 配置 API Key 后可获得 AI 智能解释"

    return explanation

if __name__ == "__main__":
    if config:
        app.run(debug=config.DEBUG, port=config.PORT, host=config.HOST)
    else:
        app.run(debug=True, port=5000)
