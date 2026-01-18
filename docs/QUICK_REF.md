# 🚀 快速参考

## 启动服务

```bash
# 启动 HTTP 服务器 (包含 MCP SSE)
python main.py

# 启动 MCP Stdio (用于 Claude Desktop)
python mcp_stdio.py
```

## 测试

```bash
# 测试所有功能
python test_mcp.py

# 测试浏览器配置
python test_browser_config.py

# 测试 HTTP API
curl http://localhost:18060/health
curl http://localhost:18060/api/v1/login/status
```

## 服务管理

```bash
# 查看服务状态
cat server.pid
ps aux | grep "python main.py"

# 停止服务
kill $(cat server.pid)

# 查看日志
tail -f server.log
tail -f logs/mcp_stdio_$(date +%Y-%m-%d).log
```

## API 端点

| 端点 | 方法 | 说明 |
|------|------|------|
| `/health` | GET | 健康检查 |
| `/docs` | GET | API 文档 |
| `/sse` | GET | MCP SSE 端点 |
| `/api/v1/login/status` | GET | 登录状态 |
| `/api/v1/publish` | POST | 发布内容 |

## MCP 工具

13 个工具已注册:
- `check_login_status`
- `get_login_qrcode`
- `delete_cookies`
- `list_feeds`
- `search_feeds`
- `get_feed_detail`
- `post_comment_to_feed`
- `reply_comment_in_feed`
- `like_feed`
- `favorite_feed`
- `user_profile`
- `publish_content` ⭐
- `publish_with_video`

## 配置文件

| 文件 | 说明 |
|------|------|
| `.env` | 环境变量配置 |
| `mcp_config.json` | MCP 客户端配置 |
| `cookies.json` | Cookie 存储 |
| `storage_state.json` | 浏览器状态 |

## 文档

| 文档 | 说明 |
|------|------|
| `MCP_GUIDE.md` | MCP 使用指南 |
| `ANTI_DETECTION.md` | 反检测文档 |
| `MCP_COMPLETION_SUMMARY.md` | 完成总结 |
| `README.md` | 项目文档 |

## 常用命令

```bash
# 安装依赖
pip install -r requirements.txt

# 安装 Playwright
playwright install chromium
playwright install-deps chromium

# 激活虚拟环境
source venv/bin/activate

# 运行测试
python test_mcp.py
```

## 故障排除

```bash
# 端口被占用
lsof -ti:18060 | xargs kill -9

# 查看 MCP 工具注册
grep "MCP tools" server.log

# 测试浏览器
python test_browser_config.py

# 查看反检测日志
tail -f server.log | grep "anti-detection"
```

## 反检测配置

```bash
# .env 文件
ENABLE_STEALTH=true
MIN_ACTION_DELAY=2000
MAX_ACTION_DELAY=5000
DAILY_PUBLISH_LIMIT=10
HEADLESS=false
BROWSER_BIN_PATH=/Applications/Google Chrome.app/Contents/MacOS/Google Chrome
```

## Claude Desktop 配置

```json
{
  "mcpServers": {
    "xiaohongshu": {
      "command": "python",
      "args": ["/path/to/mcp_stdio.py"],
      "env": {
        "PYTHONPATH": "/path/to/project",
        "HEADLESS": "true"
      }
    }
  }
}
```

配置文件位置:
- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`

---

**快速链接**:
- API 文档: http://localhost:18060/docs
- 健康检查: http://localhost:18060/health
- MCP SSE: http://localhost:18060/sse
