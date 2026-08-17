"""Day 2: JSON 信息提取 - 非流式 · 无容错版"""
import json
import os
import re
import sys
import requests
from dotenv import load_dotenv

load_dotenv()
sys.stdout.reconfigure(encoding="utf-8")

api_key = os.getenv("DEEPSEEK_API_KEY")
url = "https://api.deepseek.com/v1/chat/completions"

system_prompt = """你是一个信息提取器。从用户输入中提取姓名和技能列表。
严格遵守以下规则：
1. 只输出一个纯 JSON 对象，不要包含 Markdown 代码块、解释说明或任何其他文字。
2. JSON 格式必须为：{"name": "姓名", "skills": ["技能1", "技能2"]}
3. 如果无法提取某个字段，使用空字符串或空数组。"""

user_input = "我叫李四，擅长Python和绘画"

payload = {
    "model": "deepseek-chat",
    "messages": [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input},
    ],
    "stream": False,
    "temperature": 0.1,
}

response = requests.post(url, headers={
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
}, json=payload)

if response.status_code != 200:
    print(f"请求失败！状态码: {response.status_code}")
    print(response.text)
    exit()

# 解析响应
data = response.json()
content = data["choices"][0]["message"]["content"]

print("模型原始输出：")
print(repr(content))
print()


# === 容错解析函数 ===
def extract_json(text: str) -> dict:
    """从杂音文本中捞出 JSON 对象，失败则抛出异常"""
    # 尝试 1：直接解析（最理想的情况）
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # 尝试 2：正则匹配第一个 {...} 对象
    # 原理：找最外层花括号，用栈来匹配嵌套
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        candidate = match.group(0)
        try:
            return json.loads(candidate)
        except json.JSONDecodeError:
            pass

    raise ValueError(f"无法从文本中提取 JSON：{text[:100]}")


# 用容错函数解析
result = extract_json(content)
print("解析后的 Python 字典：")
print(result)
print(f"类型: {type(result)}")
print(f"姓名: {result['name']}")
print(f"技能: {result['skills']}")

# === 模拟脏数据测试 ===
print("\n" + "=" * 50)
print("容错测试：模拟模型返回脏数据")
print("=" * 50)

dirty_samples = [
    '```json\n{"name": "王五", "skills": ["C++", "设计"]}\n```',
    '好的，提取结果如下：\n{"name": "赵六", "skills": ["写作"]}',
    '   {"name": "钱七", "skills": ["Excel", "PPT"]}   ',
]

for i, dirty in enumerate(dirty_samples, 1):
    print(f"\n测试 {i}: {repr(dirty)}")
    try:
        r = extract_json(dirty)
        print(f"  ✅ 提取成功: {r}")
    except ValueError as e:
        print(f"  ❌ 提取失败: {e}")