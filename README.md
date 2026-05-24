# Playwright UI 自动化测试 Demo

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Playwright](https://img.shields.io/badge/Playwright-latest-green)
![CI](https://img.shields.io/badge/CI-GitHub_Actions-blue)

用 Playwright + Pytest 编写的 Web UI 自动化测试项目，包含页面交互、表单验证和 API 接口测试。配置了 GitHub Actions 持续集成。

## 为什么做

之前做 UI 回归测试基本靠手工执行，每次版本更新都要把关键页面手动点一遍。这个项目是我系统学习前端自动化测试的练习——把常见的 UI 验证场景写成可复用的脚本，并通过 GitHub Actions 实现每次 push 自动执行。

## 测试场景

| 用例 | 说明 |
|------|------|
| 搜索功能验证 | 打开百度首页 → 输入关键词 → 验证搜索结果 |
| 表单错误提示 | 打开 GitHub 登录页 → 输入错误密码 → 验证错误提示显示 |
| API 接口验证 | 调用 JSONPlaceholder → 验证返回数据结构 |

## 快速开始

```bash
pip install -r requirements.txt
playwright install chromium
pytest test_demo.py -v
```

## CI/CD

每次 push 到 master/main 分支，GitHub Actions 自动运行所有测试。

## 技术栈

Python, Playwright, Pytest, GitHub Actions

## 正在学习

- Page Object 设计模式（封装页面元素和操作，提高代码复用性）
- 数据驱动测试（参数化测试数据，覆盖更多场景）
- 可视化测试报告（Allure Report 集成）
