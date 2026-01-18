#!/usr/bin/env python3
"""
直接测试修复后的 Feed 列表功能
"""

import asyncio
from browser.browser import BrowserManager
from xiaohongshu.feeds import FeedsListAction

async def test_fixed_feeds():
    """测试修复后的 Feed 列表"""

    print("="*60)
    print("测试修复后的 Feed 列表功能")
    print("="*60)

    browser = BrowserManager(headless=True)
    await browser.start()

    try:
        page = await browser.new_page()

        print("\n创建 FeedsListAction...")
        action = FeedsListAction(page)

        print("调用 get_feeds_list()...")
        feeds = await action.get_feeds_list()

        print(f"\n✓ 成功获取 {len(feeds)} 条 Feed")

        if feeds:
            print("\n前 5 条 Feed:")
            for i, feed in enumerate(feeds[:5], 1):
                title = feed.note_card.display_title
                feed_id = feed.id
                print(f"{i}. [{feed_id}] {title[:60]}")

            print(f"\n第一条 Feed 的详细信息:")
            first = feeds[0]
            print(f"  ID: {first.id}")
            print(f"  xsecToken: {first.xsec_token[:20]}...")
            print(f"  标题: {first.note_card.display_title}")
            print(f"  类型: {first.note_card.type}")
            print(f"  用户: {first.note_card.user.display_name}")
            print(f"  点赞数: {first.note_card.interact_info.liked_count}")

        await page.close()

    except Exception as e:
        print(f"\n✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()

    finally:
        await browser.close()

    print("\n" + "="*60)

if __name__ == "__main__":
    asyncio.run(test_fixed_feeds())
