# LLM Streaming API 入门教程

从零开始学习大模型 API 调用，三天课程覆盖流式对话、JSON 提取、FastAPI 封装。

## 项目结构

```
streaming-tutorial/
├── day1_stream.py        # Day 1: 流式（Streaming）对话
├── day2_json_extract.py  # Day 2: JSON 结构化提取 + 容错
├── main.py               # Day 3: FastAPI 接口封装
├── .env.example          # 环境变量模板
└── requirements.txt      # 依赖清单
```

## 快速开始

```bash
# 1. 创建虚拟环境
python -m venv venv
source venv/Scripts/activate  # Windows
# source venv/bin/activate    # macOS/Linux

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置 API Key
cp .env.example .env
# 编辑 .env，填入你的 DeepSeek API Key

# 4. 运行
python day1_stream.py        # 流式对话
python day2_json_extract.py  # JSON 提取
python main.py               # 启动 FastAPI 服务 → http://127.0.0.1:8000/docs
```

## 课程大纲

| 天数 | 主题 | 核心知识点 |
|------|------|-----------|
| Day 1 | 流式对话 | `stream=True`、`iter_lines()`、SSE 协议解析 |
| Day 2 | JSON 提取 | System Prompt 设计、`temperature=0.1`、正则容错 |
| Day 3 | FastAPI 接口 | Pydantic 校验、异常处理、Swagger 文档 |

## 技术栈

- Python 3.14
- DeepSeek API (deepseek-chat / deepseek-v4-flash)
- FastAPI + Uvicorn
- requests + python-dotenv