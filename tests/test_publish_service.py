#!/usr/bin/env python3
"""
通过服务 API 测试发布（使用服务的浏览器实例，避免重复登录）
"""

import requests
import time

def test_publish_via_service():
    """通过服务 API 测试发布"""

    print("="*60)
    print("通过服务 API 测试发布宠物内容")
    print("="*60)

    base_url = "http://localhost:18060"

    # 1. 检查服务状态
    print("\n1. 检查服务状态...")
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            print("   ✓ 服务正常运行")
        else:
            print(f"   ✗ 服务异常: {response.status_code}")
            return
    except Exception as e:
        print(f"   ✗ 无法连接到服务: {e}")
        print("   请确保服务已启动: python main.py")
        return

    # 2. 检查登录状态
    print("\n2. 检查登录状态...")
    try:
        response = requests.get(f"{base_url}/api/v1/login/status", timeout=10)
        if response.status_code == 200:
            result = response.json()
            is_logged_in = result.get('logged_in', False)
            print(f"   登录状态: {'已登录 ✓' if is_logged_in else '未登录 ✗'}")

            if not is_logged_in:
                print("\n   ⚠ 主站未登录")
                print("   请先运行: python test_login.py")
                print("   或者运行: python login_creator.py 直接登录创作中心")
                return
        else:
            print(f"   ✗ 检查失败: {response.status_code}")
            return
    except Exception as e:
        print(f"   ✗ 错误: {e}")
        return

    # 3. 说明
    print("\n3. 关于图片...")
    print("   ⚠ 小红书发布图文内容需要至少 1 张图片")
    print("   ⚠ 当前测试没有提供图片路径")
    print("\n   有两种方式测试：")
    print("\n   方式 1（推荐）：手动测试")
    print("     运行: python simple_publish_test.py")
    print("     浏览器会打开发布页面，你可以手动上传图片并完成发布")
    print("\n   方式 2：提供图片路径")
    print("     修改本脚本，添加实际的图片路径")
    print("     例如: images = [\"/Users/xxx/Pictures/cat.jpg\"]")

    print("\n" + "="*60)
    print("建议使用方式 1 进行测试")
    print("="*60)

if __name__ == "__main__":
    test_publish_via_service()
