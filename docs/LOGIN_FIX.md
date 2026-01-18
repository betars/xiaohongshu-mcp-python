# 解决重复登录问题

## 问题原因

小红书使用了多种机制来保存登录态：
1. **Cookies** - 基本的会话信息
2. **localStorage** - 本地存储的登录令牌
3. **sessionStorage** - 会话存储
4. **IndexedDB** - 浏览器数据库

之前只保存了 cookies，导致每次新建浏览器实例时，localStorage 等数据丢失，需要重新登录。

## 解决方案

现在已经修改代码，保存**完整的浏览器状态**（`storage_state.json`），包括：
- ✅ Cookies
- ✅ localStorage
- ✅ sessionStorage
- ✅ 其他浏览器存储

## 使用步骤

### 步骤 1：一次性登录

运行这个脚本，完成一次性登录：

```bash
python one_time_login.py
```

**操作流程：**
1. 浏览器会自动打开
2. 先访问主站（www.xiaohongshu.com），如需登录请完成登录
3. 再访问创作中心（creator.xiaohongshu.com），如需登录请完成登录
4. 验证发布页面可以访问
5. 按 Ctrl+C 关闭浏览器
6. 浏览器状态会自动保存到 `storage_state.json`

### 步骤 2：测试发布

登录完成后，运行发布测试：

```bash
python simple_publish_test.py
```

现在应该**不需要重复登录**了！

## 文件说明

- `storage_state.json` - 完整的浏览器状态（新增）
  - 包含 cookies、localStorage 等所有数据
  - 优先加载此文件

- `cookies.json` - 仅 cookies（向后兼容）
  - 如果没有 storage_state.json，会降级使用此文件

## 验证

运行登录后，检查文件：

```bash
# 检查 storage_state.json 是否存在
ls -lh storage_state.json

# 查看内容（包含 cookies 和 origins）
cat storage_state.json | python -m json.tool | head -50
```

## 服务重启

服务重启后也会自动加载 `storage_state.json`：

```bash
# 重启服务
lsof -ti:18060 | xargs kill -9
python main.py
```

## 故障排查

### 问题 1：仍然需要登录

可能原因：
- storage_state.json 未生成或损坏
- 登录态已过期

解决方法：
```bash
# 删除旧文件，重新登录
rm storage_state.json cookies.json
python one_time_login.py
```

### 问题 2：storage_state.json 不存在

确保：
1. 运行了 `one_time_login.py`
2. 完成了登录
3. 按 Ctrl+C 正常退出（不要强制关闭）

### 问题 3：登录态过期

小红书的登录态有有效期，过期后需要重新登录：
```bash
python one_time_login.py
```

## 技术细节

### 修改的文件

1. **browser/browser.py**
   - `start()` 方法：优先加载 storage_state.json
   - `close()` 方法：保存完整的 storage_state

### Playwright storage_state 格式

```json
{
  "cookies": [...],
  "origins": [
    {
      "origin": "https://www.xiaohongshu.com",
      "localStorage": [
        {"name": "key", "value": "value"}
      ]
    }
  ]
}
```

这样可以保存所有域名的 localStorage 数据。

## 总结

✅ **现在的流程：**
1. 运行 `python one_time_login.py` 登录一次
2. 浏览器状态保存到 `storage_state.json`
3. 以后运行 `simple_publish_test.py` 不需要重复登录
4. 服务重启后也会自动加载登录态

✅ **不再需要：**
- ❌ 每次都重新登录
- ❌ 手动复制 cookies
- ❌ 担心登录态丢失
