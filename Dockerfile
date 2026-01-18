# 多阶段构建 Dockerfile

# 构建阶段
FROM python:3.11-slim as builder

WORKDIR /app

# 安装构建依赖
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装 Python 依赖
RUN pip install --no-cache-dir --user -r requirements.txt

# 运行阶段
FROM python:3.11-slim

WORKDIR /app

# 安装 Chromium 和必要的依赖
RUN apt-get update && apt-get install -y \
    chromium \
    chromium-driver \
    fonts-noto-cjk \
    fonts-noto-cjk-extra \
    && rm -rf /var/lib/apt/lists/*

# 从构建阶段复制 Python 包
COPY --from=builder /root/.local /root/.local

# 确保 Python 包在 PATH 中
ENV PATH=/root/.local/bin:$PATH

# 复制应用代码
COPY . .

# 安装 Playwright 浏览器
RUN python -m playwright install chromium
RUN python -m playwright install-deps chromium

# 创建必要的目录
RUN mkdir -p /app/data /app/images /app/logs

# 设置环境变量
ENV PYTHONUNBUFFERED=1
ENV PLAYWRIGHT_BROWSERS_PATH=/root/.cache/ms-playwright
ENV BROWSER_BIN_PATH=/usr/bin/chromium
ENV COOKIES_PATH=/app/data/cookies.json
ENV HEADLESS=true

# 暴露端口
EXPOSE 18060

# 启动命令
CMD ["python", "main.py"]
