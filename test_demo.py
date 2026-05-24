"""Playwright UI 自动化测试 Demo"""
import pytest
from playwright.sync_api import Page, expect


def test_search_functionality(page: Page):
    """验证百度搜索功能"""
    page.goto("https://www.baidu.com")
    page.fill("#kw", "Playwright 自动化测试")
    page.click("#su")
    page.wait_for_load_state("networkidle")
    expect(page).to_have_title("Playwright 自动化测试_百度搜索")


def test_login_error_message(page: Page):
    """验证 GitHub 登录页错误提示"""
    page.goto("https://github.com/login")
    page.fill("#login_field", "testuser")
    page.fill("#password", "wrongpassword")
    page.click("input[type='submit']")
    error = page.locator(".flash-error")
    expect(error).to_be_visible()


def test_api_response(page: Page):
    """验证 API 接口返回数据结构"""
    response = page.request.get("https://jsonplaceholder.typicode.com/posts/1")
    assert response.status == 200
    data = response.json()
    assert "userId" in data
    assert "title" in data
    assert "body" in data
    assert data["id"] == 1
