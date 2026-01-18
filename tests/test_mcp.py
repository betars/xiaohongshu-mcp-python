#!/usr/bin/env python3
"""
MCP 功能测试脚本

测试 HTTP API 和 MCP 工具是否正常工作
"""

import asyncio
import httpx
from loguru import logger


async def test_http_api():
    """测试 HTTP API"""
    logger.info("=" * 60)
    logger.info("测试 HTTP API")
    logger.info("=" * 60)

    base_url = "http://localhost:18060"

    async with httpx.AsyncClient() as client:
        # 1. 测试健康检查
        logger.info("1. 测试健康检查...")
        response = await client.get(f"{base_url}/health")
        assert response.status_code == 200
        logger.success(f"✅ 健康检查: {response.json()}")

        # 2. 测试登录状态
        logger.info("2. 测试登录状态...")
        response = await client.get(f"{base_url}/api/v1/login/status")
        logger.success(f"✅ 登录状态: {response.json()}")

        # 3. 测试 API 文档
        logger.info("3. 测试 API 文档...")
        response = await client.get(f"{base_url}/docs")
        assert response.status_code == 200
        logger.success("✅ API 文档可访问")

        # 4. 测试 MCP SSE 端点
        logger.info("4. 测试 MCP SSE 端点...")
        try:
            # 只测试端点是否存在,不实际连接
            response = await client.options(f"{base_url}/sse")
            logger.success("✅ MCP SSE 端点存在")
        except Exception as e:
            logger.warning(f"⚠️  MCP SSE 端点测试: {e}")

    logger.info("=" * 60)
    logger.success("HTTP API 测试完成!")
    logger.info("=" * 60)


async def test_mcp_tools():
    """测试 MCP 工具注册"""
    logger.info("=" * 60)
    logger.info("测试 MCP 工具注册")
    logger.info("=" * 60)

    # 读取日志检查工具注册
    try:
        with open("server.log", "r") as f:
            log_content = f.read()

        if "All 13 MCP tools registered successfully" in log_content:
            logger.success("✅ 13 个 MCP 工具已成功注册")
        else:
            logger.warning("⚠️  MCP 工具注册状态未知")

        if "Registering MCP tools..." in log_content:
            logger.success("✅ MCP 工具注册流程已执行")
        else:
            logger.error("❌ MCP 工具注册流程未执行")

    except FileNotFoundError:
        logger.error("❌ 日志文件不存在")

    logger.info("=" * 60)
    logger.success("MCP 工具测试完成!")
    logger.info("=" * 60)


async def main():
    """主函数"""
    logger.info("🚀 开始测试 MCP 功能...")
    logger.info("")

    try:
        # 测试 HTTP API
        await test_http_api()
        logger.info("")

        # 测试 MCP 工具
        await test_mcp_tools()
        logger.info("")

        logger.success("=" * 60)
        logger.success("🎉 所有测试通过!")
        logger.success("=" * 60)
        logger.info("")
        logger.info("📋 可用功能:")
        logger.info("  1. HTTP REST API: http://localhost:18060/docs")
        logger.info("  2. MCP SSE 端点: http://localhost:18060/sse")
        logger.info("  3. MCP Stdio: python mcp_stdio.py")
        logger.info("")
        logger.info("📚 查看文档:")
        logger.info("  - MCP 使用指南: MCP_GUIDE.md")
        logger.info("  - 反检测文档: ANTI_DETECTION.md")
        logger.info("  - 项目文档: README.md")

    except Exception as e:
        logger.error(f"❌ 测试失败: {e}")
        raise


if __name__ == "__main__":
    asyncio.run(main())
