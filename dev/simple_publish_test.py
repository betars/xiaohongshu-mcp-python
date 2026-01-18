#!/usr/bin/env python3
"""
简化版发布测试 - 打开发布页面，手动完成发布
"""

import asyncio
from browser.browser import BrowserManager

async def simple_publish_test():
    """简化版发布测试"""

    print("="*60)
    print("小红书发布测试 - 宠物内容")
    print("="*60)

    print("\n准备发布的内容：")
    print("-" * 60)
    print("标题: 我家的小猫咪太可爱了！🐱")
    print("\n内容:")
    print("""今天给我家的小橘猫拍了几张照片，真的太萌了！

看它这个小眼神，是不是超级可爱？每天回家看到它就觉得一天的疲惫都消失了。

养猫的快乐，只有养过的人才懂～

#宠物 #猫咪 #萌宠 #橘猫 #日常分享""")
    print("-" * 60)

    print("\n正在打开浏览器...")
    browser = BrowserManager(headless=False)
    await browser.start()

    try:
        page = await browser.new_page()

        print("\n导航到小红书创作中心...")
        await page.goto("https://creator.xiaohongshu.com/publish/publish", timeout=60000)
        await page.wait_for_load_state("load", timeout=60000)
        await asyncio.sleep(3)

        print("\n✓ 页面已打开")
        print("\n请在浏览器中手动完成以下操作：")
        print("1. 如果需要登录，请先登录")
        print("2. 点击上传图片（可以使用任意宠物图片，或者不上传图片）")
        print("3. 复制上面的标题和内容，粘贴到对应位置")
        print("4. 添加话题标签（已包含在内容中）")
        print("5. 点击发布按钮")
        print("\n浏览器将保持打开状态，完成后按 Ctrl+C 退出...")

        # 保持浏览器打开
        while True:
            await asyncio.sleep(1)

    except KeyboardInterrupt:
        print("\n\n操作完成，正在关闭浏览器...")
    except Exception as e:
        print(f"\n✗ 错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        await browser.close()
        print("✓ 浏览器已关闭")

    print("\n" + "="*60)

if __name__ == "__main__":
    try:
        asyncio.run(simple_publish_test())
    except KeyboardInterrupt:
        print("\n程序已退出")
