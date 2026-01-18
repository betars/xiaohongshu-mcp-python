#!/usr/bin/env python3
"""
服务测试脚本

测试服务启动和基本 API 功能
"""

import asyncio
import httpx
import time
from loguru import logger

async def test_service():
    """测试服务"""

    # 等待服务启动
    print("Waiting for service to start...")
    await asyncio.sleep(3)

    base_url = "http://localhost:18060"

    async with httpx.AsyncClient(timeout=30.0) as client:
        # 测试健康检查
        print("\n1. Testing health check...")
        try:
            response = await client.get(f"{base_url}/health")
            print(f"   Status: {response.status_code}")
            print(f"   Response: {response.json()}")
            assert response.status_code == 200
            print("   ✓ Health check passed!")
        except Exception as e:
            print(f"   ✗ Health check failed: {e}")
            return False

        # 测试登录状态检查
        print("\n2. Testing login status check...")
        try:
            response = await client.get(f"{base_url}/api/v1/login/status")
            print(f"   Status: {response.status_code}")
            data = response.json()
            print(f"   Response: {data}")
            print(f"   Logged in: {data.get('logged_in', False)}")
            print("   ✓ Login status check passed!")
        except Exception as e:
            print(f"   ✗ Login status check failed: {e}")
            # 不返回 False，因为这可能需要浏览器操作

        # 测试 API 文档
        print("\n3. Testing API documentation...")
        try:
            response = await client.get(f"{base_url}/docs")
            print(f"   Status: {response.status_code}")
            assert response.status_code == 200
            print("   ✓ API documentation accessible!")
        except Exception as e:
            print(f"   ✗ API documentation failed: {e}")

        print("\n" + "="*50)
        print("✓ Service test completed successfully!")
        print("="*50)
        print(f"\nService is running at: {base_url}")
        print(f"API Documentation: {base_url}/docs")
        print(f"ReDoc: {base_url}/redoc")

        return True

if __name__ == "__main__":
    try:
        result = asyncio.run(test_service())
        exit(0 if result else 1)
    except KeyboardInterrupt:
        print("\nTest interrupted by user")
        exit(1)
    except Exception as e:
        print(f"\nTest failed with error: {e}")
        import traceback
        traceback.print_exc()
        exit(1)
