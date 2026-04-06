"""
本地 JSON 数据存储
"""

import json
import os
from datetime import datetime
from pathlib import Path

# 数据目录
DATA_DIR = Path(__file__).parent.parent / "data"
PROGRESS_FILE = DATA_DIR / "progress.json"
QUESTIONS_FILE = DATA_DIR / "questions.json"


def _ensure_data_dir():
    """确保数据目录存在"""
    DATA_DIR.mkdir(exist_ok=True)


def _load_json(filepath: Path, default=None):
    """加载 JSON 文件"""
    if not filepath.exists():
        return default if default is not None else []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return default if default is not None else []


def _save_json(filepath: Path, data):
    """保存 JSON 文件"""
    _ensure_data_dir()
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def save_explanation(code: str, language: str, explanation: str):
    """
    保存代码解释到历史记录

    Args:
        code: 原始代码
        language: 编程语言
        explanation: AI 解释结果
    """
    history = _load_json(PROGRESS_FILE, [])

    entry = {
        "id": len(history) + 1,
        "type": "code_explanation",
        "code": code,
        "language": language,
        "explanation": explanation,
        "timestamp": datetime.now().isoformat()
    }

    history.append(entry)
    _save_json(PROGRESS_FILE, history)


def get_history() -> list:
    """
    获取学习历史

    Returns:
        历史记录列表
    """
    return _load_json(PROGRESS_FILE, [])


def clear_history():
    """清空学习历史"""
    _save_json(PROGRESS_FILE, [])


def save_question(question: str, answer: str, difficulty: str = "easy"):
    """
    保存练习题

    Args:
        question: 题目内容
        answer: 参考答案
        difficulty: 难度 (easy/medium/hard)
    """
    questions = _load_json(QUESTIONS_FILE, [])

    entry = {
        "id": len(questions) + 1,
        "question": question,
        "answer": answer,
        "difficulty": difficulty,
        "timestamp": datetime.now().isoformat()
    }

    questions.append(entry)
    _save_json(QUESTIONS_FILE, questions)


def get_questions(difficulty: str = None) -> list:
    """
    获取练习题列表

    Args:
        difficulty: 可选，按难度筛选

    Returns:
        练习题列表
    """
    questions = _load_json(QUESTIONS_FILE, [])
    if difficulty:
        questions = [q for q in questions if q.get("difficulty") == difficulty]
    return questions
