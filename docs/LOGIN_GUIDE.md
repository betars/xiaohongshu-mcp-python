# 小红书登录指南

## 当前状态

✅ **登录测试脚本正在运行**
- 浏览器已打开（非无头模式）
- 二维码已显示
- 等待扫码（最多 120 秒）

---

## 登录步骤

### 方式 1：使用测试脚本（推荐）✅

**当前正在使用这种方式**

1. **查看浏览器窗口**
   - 应该已经自动打开了一个 Chrome 浏览器窗口
   - 窗口中显示小红书的登录页面
   - 页面上有一个二维码

2. **使用小红书 App 扫码**
   - 打开小红书 App
   - 点击右下角"我"
   - 点击右上角扫一扫图标
   - 扫描浏览器中的二维码

3. **在 App 中确认登录**
   - 扫码后，App 会提示"确认登录"
   - 点击"确认"按钮

4. **等待登录成功**
   - 脚本会自动检测登录状态
   - 登录成功后会自动保存 cookies
   - 浏览器会在 10 秒后自动关闭

5. **查看结果**
   - 终端会显示"✓ 登录成功！"
   - Cookies 已保存到 `data/cookies.json`

---

### 方式 2：通过 API 登录

如果测试脚本已经完成，你可以通过 API 登录：

```bash
# 1. 获取登录二维码
curl http://localhost:18060/api/v1/login/qrcode

# 2. 使用小红书 App 扫描返回的二维码 URL

# 3. 检查登录状态
curl http://localhost:18060/api/v1/login/status
```

---

### 方式 3：手动运行登录脚本

```bash
# 进入项目目录
cd xiaohongshu-python

# 激活虚拟环境
source venv/bin/activate

# 运行登录测试脚本
python test_login.py
```

---

## 登录后的操作

### 1. 验证登录状态

```bash
curl http://localhost:18060/api/v1/login/status
```

预期输出：
```json
{"logged_in": true}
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

### 4. 获取用户主页

```bash
curl -X POST http://localhost:18060/api/v1/user/profile \
  -H "Content-Type: application/json" \
  -d '{"user_id": "xxx", "xsec_token": "xxx"}'
```

---

## 常见问题

### Q1: 浏览器没有打开？

**检查**：
- 确认脚本正在运行：`ps aux | grep test_login`
- 查看日志：`tail -f logs/xiaohongshu_*.log`

**解决**：
```bash
# 重新运行脚本
python test_login.py
```

### Q2: 二维码显示不出来？

**可能原因**：
- 网络问题
- 小红书网站访问受限
- 页面选择器需要更新

**解决**：
1. 检查网络连接
2. 尝试在浏览器中手动访问 https://www.xiaohongshu.com
3. 查看浏览器中实际显示的内容

### Q3: 扫码后没有反应？

**检查**：
- 确认在 App 中点击了"确认登录"
- 等待时间是否超过 120 秒
- 查看终端输出

**解决**：
```bash
# 重新运行脚本
python test_login.py
```

### Q4: 登录成功但 API 显示未登录？

**原因**：Cookies 可能没有正确保存

**解决**：
```bash
# 检查 cookies 文件
cat data/cookies.json

# 如果文件为空或不存在，重新登录
python test_login.py
```

### Q5: 如何退出登录？

```bash
# 删除 cookies
curl -X DELETE http://localhost:18060/api/v1/login/cookies

# 或手动删除文件
rm data/cookies.json
```

---

## 调试技巧

### 1. 查看浏览器操作

脚本使用非无头模式，你可以看到浏览器的实际操作：
- 页面加载
- 二维码显示
- 登录状态变化

### 2. 查看日志

```bash
# 实时查看应用日志
tail -f logs/xiaohongshu_*.log

# 查看服务日志
tail -f server.log
```

### 3. 检查 Cookies

```bash
# 查看 cookies 内容
cat data/cookies.json | python3 -m json.tool

# 检查 cookies 数量
cat data/cookies.json | python3 -c "import json, sys; print(len(json.load(sys.stdin)))"
```

### 4. 测试登录状态

```bash
# 通过 API 检查
curl http://localhost:18060/api/v1/login/status

# 通过脚本检查
python3 << 'EOF'
import asyncio
from browser.browser import BrowserManager
from xiaohongshu.login import LoginAction

async def check():
    browser = BrowserManager(headless=True)
    await browser.start()
    page = await browser.new_page()
    action = LoginAction(page)
    status = await action.check_login_status()
    print(f"登录状态: {'已登录' if status else '未登录'}")
    await browser.close()

asyncio.run(check())
EOF
```

---

## 登录流程图

```
开始
  ↓
启动浏览器（非无头模式）
  ↓
访问小红书网站
  ↓
检查登录状态
  ↓
未登录？
  ├─ 是 → 显示二维码
  │        ↓
  │      等待扫码
  │        ↓
  │      扫码成功？
  │        ├─ 是 → 保存 Cookies → 登录成功
  │        └─ 否 → 超时失败
  │
  └─ 否 → 已登录
```

---

## 下一步

登录成功后，你可以：

1. **测试 Feed 列表**
   ```bash
   curl http://localhost:18060/api/v1/feeds/list
   ```

2. **测试搜索功能**
   ```bash
   curl -X POST http://localhost:18060/api/v1/feeds/search \
     -H "Content-Type: application/json" \
     -d '{"keyword": "旅游"}'
   ```

3. **查看 API 文档**
   - 访问 http://localhost:18060/docs
   - 尝试各个 API 端点

4. **测试其他功能**
   - 获取 Feed 详情
   - 发表评论
   - 点赞收藏
   - 查看用户主页

---

## 提示

- 🔐 **Cookies 安全**：cookies.json 包含登录凭证，请妥善保管
- ⏰ **登录有效期**：小红书的登录 session 有时效性，过期后需要重新登录
- 🔄 **自动登录**：下次启动服务时，如果 cookies 有效，会自动登录
- 📱 **多设备登录**：在其他设备登录可能会导致当前 session 失效

---

**当前状态**：等待扫码登录（最多 120 秒）

**操作**：请使用小红书 App 扫描浏览器中的二维码
