"""
页面导航工具
"""

from playwright.async_api import Page
from loguru import logger


class NavigateAction:
    """页面导航操作"""

    def __init__(self, page: Page):
        self.page = page

    async def to_explore_page(self) -> None:
        """导航到探索页面"""
        logger.info("Navigating to explore page...")
        await self.page.goto("https://www.xiaohongshu.com/explore")
        await self.page.wait_for_selector("div#app")
        logger.info("Arrived at explore page")

    async def to_profile_page(self) -> None:
        """导航到个人主页"""
        logger.info("Navigating to profile page...")

        # 先导航到探索页面
        await self.to_explore_page()

        # 等待页面稳定
        await self.page.wait_for_load_state("networkidle")

        # 点击侧边栏的"我"链接
        profile_link = await self.page.wait_for_selector(
            "div.main-container li.user.side-bar-component a.link-wrapper span.channel"
        )
        await profile_link.click()

        # 等待导航完成
        await self.page.wait_for_load_state("load")
        logger.info("Arrived at profile page")


def make_feed_detail_url(feed_id: str, xsec_token: str) -> str:
    """构造 Feed 详情页 URL"""
    return f"https://www.xiaohongshu.com/explore/{feed_id}?xsec_token={xsec_token}"
