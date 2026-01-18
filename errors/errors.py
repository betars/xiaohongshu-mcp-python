"""
自定义错误类型
"""


class XiaohongshuError(Exception):
    """小红书基础错误类"""
    pass


class NoFeedsError(XiaohongshuError):
    """没有捕获到 feeds 数据"""
    def __init__(self):
        super().__init__("没有捕获到 feeds 数据")


class NoFeedDetailError(XiaohongshuError):
    """没有捕获到 feed 详情数据"""
    def __init__(self):
        super().__init__("没有捕获到 feed 详情数据")


class LoginRequiredError(XiaohongshuError):
    """需要登录"""
    def __init__(self):
        super().__init__("需要登录才能执行此操作")


class BrowserError(XiaohongshuError):
    """浏览器操作错误"""
    pass


class PublishError(XiaohongshuError):
    """发布内容错误"""
    pass
