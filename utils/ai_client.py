"""
AI API 客户端封装
"""

import anthropic


def explain_code(code: str, language: str, api_key: str) -> str:
    """
    调用 Claude API 解释代码

    Args:
        code: 要解释的代码
        language: 编程语言
        api_key: Claude API Key

    Returns:
        AI 生成的解释文本
    """
    client = anthropic.Anthropic(api_key=api_key)

    prompt = f"""请解释以下 {language} 代码，面向编程新手大学生：

```{language}
{code}
```

请按以下格式返回：
1. 代码整体功能概述（1-2句话）
2. 逐行或逐段解释（关键概念需说明）
3. 涉及的编程概念总结
4. 一个小练习建议

请用中文回答，语言通俗易懂。"""

    try:
        message = client.messages.create(
            model="claude-3-sonnet-20240229",
            max_tokens=2000,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        return message.content[0].text
    except Exception as e:
        return f"API 调用失败: {str(e)}\n\n请检查 API Key 是否正确，或稍后重试。"
