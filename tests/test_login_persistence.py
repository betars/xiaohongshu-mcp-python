#!/usr/bin/env python3
"""
测试登录状态持久化
"""

import asyncio
from browser.browser import BrowserManager

async def test_login_persistence():
    """测试登录状态是否持久化"""

    print("="*60)
    print("测试登录状态持久化")
    print("="*60)

    browser = BrowserManager(headless=False)
    await browser.start()

    try:
        page = await browser.new_page()

        print("\n1. 导航到小红书首页...")
        await page.goto("https://www.xiaohongshu.com", timeout=60000)
        await page.wait_for_load_state("load", timeout=60000)
        await asyncio.sleep(3)

        print("\n2. 检查登录状态...")
        is_logged_in = await page.evaluate("""
            () => {
                // 检查是否有用户信息
                const userElement = document.querySelector('.main-container .user .link-wrapper .channel');
                return !!userElement;
            }
        """)

        if is_logged_in:
            print("   ✅ 已登录！无需重新登录")

            # 获取用户信息
            user_info = await page.evaluate("""
                () => {
                    const userElement = document.querySelector('.main-container .user .link-wrapper .channel');
                    return userElement ? userElement.textContent : null;
                }
            """)
            print(f"   用户: {user_info}")
        else:
            print("   ❌ 未登录，需要重新登录")

        print("\n按 Enter 关闭...")
        input()

    except Exception as e:
        print(f"\n✗ 错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        await browser.close()

    print("\n" + "="*60)

if __name__ == "__main__":
    asyncio.run(test_login_persistence())
