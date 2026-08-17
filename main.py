"""FastAPI 封装 DeepSeek Chat — 单文件，零依赖启动"""
import os
import sys
import requests
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel, Field

load_dotenv()
sys.stdout.reconfigure(encoding="utf-8")

# ── 配置 ──────────────────────────────────────────
API_KEY = os.getenv("DEEPSEEK_API_KEY")
API_URL = "https://api.deepseek.com/v1/chat/completions"

# ── FastAPI 实例 ───────────────────────────────────
app = FastAPI(title="DeepSeek Chat API", version="1.0.0")


# ── Pydantic 请求体 ────────────────────────────────
class ChatRequest(BaseModel):
    prompt: str = Field(..., description="用户输入文本")
    temperature: float = Field(0.7, ge=0.0, le=2.0, description="温度参数，0=确定，2=随机")


# ── 路由 ──────────────────────────────────────────
@app.post("/chat")
def chat(req: ChatRequest):
    """调用 DeepSeek 模型，返回对话结果"""
    # 1. 构造请求
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "user", "content": req.prompt},
        ],
        "stream": False,
        "temperature": req.temperature,
    }

    try:
        # 2. 调用模型 API
        resp = requests.post(
            API_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            },
            json=payload,
            timeout=30,
        )
    except requests.exceptions.Timeout:
        return {"code": 500, "msg": "模型 API 请求超时（30s）"}
    except requests.exceptions.ConnectionError:
        return {"code": 500, "msg": "无法连接模型 API，请检查网络"}

    # 3. 检查 HTTP 状态码
    if resp.status_code != 200:
        return {"code": 500, "msg": f"模型 API 返回错误 {resp.status_code}: {resp.text[:200]}"}

    # 4. 解析结果
    try:
        data = resp.json()
        answer = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, ValueError) as e:
        return {"code": 500, "msg": f"解析模型响应失败: {e}"}

    return {"code": 200, "data": {"response": answer}}


# ── 启动入口 ──────────────────────────────────────
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)