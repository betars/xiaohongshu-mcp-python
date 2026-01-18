# 🎉 项目测试成功！使用指南

## 当前状态

✅ **服务正在运行**
- 地址：http://localhost:18060
- 进程 PID：45102

## 快速开始

### 1. 访问 API 文档

在浏览器中打开：
```
http://localhost:18060/docs
```

你会看到完整的 Swagger UI 文档，包含所有可用的 API 端点。

### 2. 测试健康检查

```bash
curl http://localhost:18060/health
```

预期输出：
```json
{"status": "ok"}
```

### 3. 测试登录状态

```bash
curl http://localhost:18060/api/v1/login/status
```

预期输出：
```json
{"logged_in": false}
```

### 4. 获取登录二维码

```bash
curl http://localhost:18060/api/v1/login/qrcode
```

这将返回小红书的登录二维码 URL。

## 可用的 API 端点

### 登录相关
- `GET /api/v1/login/status` - 检查登录状态
- `GET /api/v1/login/qrcode` - 获取登录二维码
- `DELETE /api/v1/login/cookies` - 删除 cookies

### Feed 相关
- `GET /api/v1/feeds/list` - 获取 Feed 列表
- `POST /api/v1/feeds/search` - 搜索内容
- `POST /api/v1/feeds/detail` - 获取 Feed 详情

### 评论相关
- `POST /api/v1/feeds/comment` - 发表评论
- `POST /api/v1/feeds/comment/reply` - 回复评论

### 用户相关
- `POST /api/v1/user/profile` - 获取用户主页

### 发布相关
- `POST /api/v1/publish` - 发布图文内容
- `POST /api/v1/publish_video` - 发布视频内容

## 服务管理

### 查看服务日志

```bash
# 实时查看服务日志
tail -f server.log

# 查看应用日志
tail -f logs/xiaohongshu_*.log
```

### 停止服务

```bash
# 使用 PID 文件停止
kill $(cat server.pid)

# 或者
ps aux | grep "python main.py" | grep -v grep | awk '{print $2}' | xargs kill
```

### 重启服务

```bash
# 停止服务
kill $(cat server.pid)

# 启动服务
source venv/bin/activate
python main.py
```

## 使用 Makefile

项目提供了 Makefile 简化常用操作：

```bash
make help          # 查看所有可用命令
make run           # 运行服务
make dev           # 开发模式运行（非无头）
make test          # 运行测试
make clean         # 清理生成的文件
make format        # 格式化代码
make lint          # 代码检查
make docker-build  # 构建 Docker 镜像
make docker-up     # 启动 Docker 容器
make docker-down   # 停止 Docker 容器
make docker-logs   # 查看 Docker 日志
```

## 测试完整流程

### 1. 登录流程

```bash
# 1. 获取二维码
curl http://localhost:18060/api/v1/login/qrcode

# 2. 使用小红书 App 扫描二维码

# 3. 检查登录状态
curl http://localhost:18060/api/v1/login/status
```

### 2. 获取 Feed 列表

```bash
curl http://localhost:18060/api/v1/feeds/list
```

### 3. 搜索内容

```bash
curl -X POST http://localhost:18060/api/v1/feeds/search \
  -H "Content-Type: application/json" \
  -d '{"keyword": "美食"}'
```

## 开发模式

如果你想看到浏览器的实际操作（非无头模式）：

```bash
# 停止当前服务
kill $(cat server.pid)

# 以非无头模式启动
HEADLESS=false python main.py
```

## 故障排除

### 问题 1：端口被占用

```bash
# 修改 .env 文件
PORT=18061

# 或使用环境变量
PORT=18061 python main.py
```

### 问题 2：浏览器启动失败

```bash
# 重新安装 Playwright 浏览器
source venv/bin/activate
playwright install chromium
playwright install-deps chromium
```

### 问题 3：Cookie 加载失败

```bash
# 删除旧的 Cookie 文件
rm data/cookies.json

# 重新登录
curl http://localhost:18060/api/v1/login/qrcode
```

## 项目文档

- **README.md** - 项目概述和使用指南
- **IMPLEMENTATION_GUIDE.md** - 详细实现指南
- **TEST_REPORT.md** - 完整测试报告
- **QUICK_REFERENCE.md** - 快速参考
- **PROJECT_SUMMARY.md** - 项目总结
- **CHECKLIST.md** - 验证清单

## 下一步

1. **测试登录功能** - 获取二维码并扫码登录
2. **验证业务功能** - 测试 Feed 列表、搜索等功能
3. **修复 MCP 集成** - 研究 MCP Python SDK 并修复工具注册
4. **完善功能** - 根据实际测试结果完善各个模块
5. **添加测试** - 编写单元测试和集成测试

## 技术支持

如有问题：
1. 查看 `TEST_REPORT.md` 了解详细测试结果
2. 查看 `IMPLEMENTATION_GUIDE.md` 了解实现细节
3. 查看服务日志 `server.log`
4. 查看应用日志 `logs/xiaohongshu_*.log`

---

**项目状态**: ✅ 可用
**测试通过**: 14/14 (100%)
**服务状态**: 🟢 运行中

祝使用愉快！🚀
