/**
 * AI Learning Assistant - 主 JavaScript 文件
 */

document.addEventListener('DOMContentLoaded', function() {
    // 代码解释功能
    const explainBtn = document.getElementById('explain-btn');
    const codeInput = document.getElementById('code-input');
    const languageSelect = document.getElementById('language');
    const explanationOutput = document.getElementById('explanation-output');
    const loadingIndicator = document.getElementById('loading');

    if (explainBtn) {
        explainBtn.addEventListener('click', async function() {
            const code = codeInput.value.trim();
            const language = languageSelect.value;

            if (!code) {
                alert('请输入代码');
                return;
            }

            // 显示加载状态
            explainBtn.disabled = true;
            explainBtn.textContent = '解释中...';
            loadingIndicator.classList.remove('hidden');
            explanationOutput.innerHTML = '<p class="text-gray-400">AI 正在思考...</p>';

            try {
                const response = await fetch('/api/explain', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        code: code,
                        language: language
                    })
                });

                const data = await response.json();

                if (response.ok) {
                    // 渲染 Markdown 风格的解释
                    explanationOutput.innerHTML = renderMarkdown(data.explanation);
                } else {
                    explanationOutput.innerHTML = `<p class="text-red-600">错误: ${data.error || '未知错误'}</p>`;
                }
            } catch (error) {
                explanationOutput.innerHTML = `<p class="text-red-600">请求失败: ${error.message}</p>`;
            } finally {
                // 恢复按钮状态
                explainBtn.disabled = false;
                explainBtn.textContent = '解释代码';
                loadingIndicator.classList.add('hidden');
            }
        });
    }

    // 简单的 Markdown 渲染
    function renderMarkdown(text) {
        if (!text) return '';

        // 转义 HTML 特殊字符
        let html = text
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;');

        // 代码块
        html = html.replace(/```(\w+)?\n([\s\S]*?)```/g, '<pre><code>$2</code></pre>');

        // 行内代码
        html = html.replace(/`([^`]+)`/g, '<code>$1</code>');

        // 标题
        html = html.replace(/^### (.+)$/gm, '<h3>$1</h3>');
        html = html.replace(/^## (.+)$/gm, '<h2>$1</h2>');
        html = html.replace(/^# (.+)$/gm, '<h1>$1</h1>');

        // 粗体和斜体
        html = html.replace(/\*\*\*(.+?)\*\*\*/g, '<strong><em>$1</em></strong>');
        html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
        html = html.replace(/\*(.+?)\*/g, '<em>$1</em>');

        // 列表
        html = html.replace(/^\s*[-*] (.+)$/gm, '<li>$1</li>');
        html = html.replace(/(<li>.*<\/li>\n?)+/g, '<ul>$&</ul>');

        // 数字列表
        html = html.replace(/^\s*\d+\. (.+)$/gm, '<li>$1</li>');

        // 分隔线
        html = html.replace(/^---$/gm, '<hr>');

        // 换行
        html = html.replace(/\n/g, '<br>');

        return html;
    }

    // 示例代码（可选：提供示例帮助用户开始）
    const examples = {
        python: `def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))`,
        javascript: `function greet(name) {
    const message = \`Hello, \${name}!\`;
    console.log(message);
}

greet('World');`,
        java: `public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}`,
        cpp: `#include <iostream>
using namespace std;

int main() {
    cout << "Hello, World!" << endl;
    return 0;
}`,
        go: `package main

import "fmt"

func main() {
    fmt.Println("Hello, World!")
}`
    };

    // 语言切换时自动填充示例（仅当输入框为空时）
    if (languageSelect && codeInput) {
        languageSelect.addEventListener('change', function() {
            if (!codeInput.value.trim()) {
                codeInput.value = examples[this.value] || '';
            }
        });
    }
});
