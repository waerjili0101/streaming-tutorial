"""Day 1: DeepSeek Streaming API - 骨架版"""
import json
import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

# 修复 Windows 终端中文乱码
sys.stdout.reconfigure(encoding="utf-8")

api_key = os.getenv("DEEPSEEK_API_KEY")
url = "https://api.deepseek.com/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
}

payload = {
    "model": "deepseek-chat",
    "messages": [
        {"role": "user", "content": "用一句话介绍什么是大语言模型"}
    ],
    "stream": True,
}

response = requests.post(url, headers=headers, json=payload, stream=True)

if response.status_code != 200:
    print(f"请求失败！状态码: {response.status_code}")
    print(response.text)
    exit()

# 逐行解析流式响应
for line in response.iter_lines(decode_unicode=True):
    if not line:
        continue                          # 跳过空行
    if line.startswith("data: "):
        data_str = line[6:]               # 去掉 "data: " 前缀
        if data_str == "[DONE]":
            break                          # 流结束
        try:
            chunk = json.loads(data_str)  # 解析 JSON
            content = chunk["choices"][0]["delta"].get("content", "")
            if content:
                print(content, end="", flush=True)  # 一个个字打印，不换行
        except json.JSONDecodeError:
            pass                           # 解析失败就跳过

print()  # 最后换个行