#!/usr/bin/env python3
"""
登录测试脚本

在非无头模式下测试登录功能，可以看到浏览器操作
"""

import asyncio
from browser.browser import BrowserManager
from xiaohongshu.login import LoginAction
from loguru import logger

async def test_login():
    """测试登录流程"""

    print("="*60)
    print("小红书登录测试")
    print("="*60)

    # 创建浏览器管理器（非无头模式）
    print("\n1. 启动浏览器（非无头模式）...")
    browser_manager = BrowserManager(headless=False)
    await browser_manager.start()
    print("   ✓ 浏览器已启动")

    try:
        # 创建页面
        print("\n2. 创建页面...")
        page = await browser_manager.new_page()
        print("   ✓ 页面已创建")

        # 创建登录操作
        login_action = LoginAction(page)

        # 检查登录状态
        print("\n3. 检查登录状态...")
        is_logged_in = await login_action.check_login_status()
        print(f"   登录状态: {'已登录' if is_logged_in else '未登录'}")

        if is_logged_in:
            print("\n✓ 已经登录，无需扫码")
            return True

        # 获取二维码
        print("\n4. 获取登录二维码...")
        qr_url, already_logged_in = await login_action.fetch_qrcode_image()

        if already_logged_in:
            print("   ✓ 已经登录")
            return True

        if qr_url:
            print(f"   ✓ 二维码 URL: {qr_url[:80]}...")
            print("\n" + "="*60)
            print("请使用小红书 App 扫描浏览器中的二维码")
            print("="*60)

            # 等待登录
            print("\n5. 等待扫码登录（最多等待 120 秒）...")
            success = await login_action.wait_for_login(timeout=120)

            if success:
                print("\n✓ 登录成功！")

                # 保存 cookies
                print("\n6. 保存 cookies...")
                await browser_manager.save_cookies()
                print("   ✓ Cookies 已保存")

                return True
            else:
                print("\n✗ 登录超时或失败")
                return False
        else:
            print("   ✗ 无法获取二维码")
            print("\n提示：")
            print("  - 检查网络连接")
            print("  - 检查小红书网站是否可访问")
            print("  - 查看浏览器中的实际页面")
            return False

    except Exception as e:
        print(f"\n✗ 登录过程出错: {e}")
        import traceback
        traceback.print_exc()
        return False

    finally:
        # 等待一下，让你看到结果
        print("\n按 Ctrl+C 关闭浏览器...")
        try:
            await asyncio.sleep(10)
        except KeyboardInterrupt:
            pass

        print("\n7. 关闭浏览器...")
        await browser_manager.close()
        print("   ✓ 浏览器已关闭")

if __name__ == "__main__":
    try:
        result = asyncio.run(test_login())

        print("\n" + "="*60)
        if result:
            print("✓ 登录测试成功！")
            print("\n现在你可以使用 API 调用其他功能了")
            print("例如：curl http://localhost:18060/api/v1/feeds/list")
        else:
            print("✗ 登录测试失败")
            print("\n请检查：")
            print("  1. 网络连接是否正常")
            print("  2. 小红书网站是否可访问")
            print("  3. 浏览器中显示的页面是否正确")
        print("="*60)

        exit(0 if result else 1)

    except KeyboardInterrupt:
        print("\n\n测试被用户中断")
        exit(1)
    except Exception as e:
        print(f"\n\n测试失败: {e}")
        import traceback
        traceback.print_exc()
        exit(1)
