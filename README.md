# Git 代码版本管理实践

## 项目简介

本项目是 2026 春读书实践周的 Git 实践作业，以"学生成绩管理系统"为例，完成 Git 版本管理的基础操作实践。

> 远程仓库地址：https://github.com/xinlaigaoyao/git-practice

## 学习资料来源

| 资源 | 链接 |
|------|------|
| Git 官方文档 | https://git-scm.com/doc |
| 廖雪峰 Git 教程 | https://www.liaoxuefeng.com/wiki/896043488029600 |
| Git Cheat Sheet | https://education.github.com/git-cheat-sheet-education.pdf |
| Pro Git（中文版） | https://git-scm.com/book/zh/v2 |
| GitHub Docs | https://docs.github.com/zh |

## 实践流程

### 1. 环境配置

```bash
# 检查 Git 版本
git --version

# 配置用户名和邮箱
git config user.name "xinlaigaoyao"
git config user.email "2099667378@qq.com"
```

### 2. 本地仓库创建

```bash
# 创建项目目录
mkdir git-practice && cd git-practice

# 初始化 Git 仓库
git init
```

### 3. 代码开发与提交

```bash
# 查看仓库状态
git status

# 将文件添加到暂存区
git add <文件名>

# 提交到本地仓库
git commit -m "提交信息"

# 查看提交历史
git log --oneline
```

## 提交记录说明

| 次序 | 提交信息 | 主要内容 |
|------|---------|---------|
| 第1次 | feat: 初始化学生成绩管理系统 | 创建 `main.py`（主程序入口，菜单交互）和 `score_manager.py`（增删改查、统计、导出） |
| 第2次 | feat: 添加数据生成工具和演示数据功能 | 新增 `data_generator.py`（随机数据生成），`main.py` 增加"加载演示数据"选项 |
| 第3次 | feat: 添加测试脚本和gitignore配置 | 新增 `test_score_manager.py`（单元测试），配置 `.gitignore` 排除缓存和IDE文件 |

## 遇到的问题及解决方法

### 问题1：Git 警告 "LF will be replaced by CRLF"

**现象：** Windows 下执行 `git add` 时出现换行符警告。

**原因：** Windows 使用 CRLF 换行，Git 仓库默认使用 LF。跨平台协作时可能存在换行符不一致的问题。

**解决方法：**
```bash
# 让 Git 在提交时自动转换换行符
git config core.autocrlf true
```
如果项目只在 Windows 上使用，该警告不影响正常使用，可忽略。

### 问题2：commit message 中文字符显示异常

**现象：** 提交信息中的中文在某些终端下显示为乱码。

**原因：** Windows 终端编码与 Git 使用的 UTF-8 编码不匹配。

**解决方法：**
```bash
# 设置 Git 输出为 UTF-8 编码
git config --global i18n.commitencoding utf-8
git config --global i18n.logoutputencoding utf-8
```
使用 `git log --oneline` 可简化查看格式，减少乱码影响。

## Git 学习心得

通过本次实践，我对 Git 有了以下认识：

1. **版本管理的重要性：** Git 让每次代码修改都有据可查，`git log` 可以清晰看到开发过程的每一步，解决了"改崩了不知道原来是啥"的痛点。

2. **暂存区的设计：** `git add` + `git commit` 两步提交机制很巧妙，可以精细化控制哪些改动进入一次提交，而不是一股脑全提交。

3. **好的 commit message 很重要：** 清晰的提交信息（如 `feat:` `fix:` 前缀）能让提交历史一目了然，方便日后回溯。

4. **工程化思维：** `.gitignore`、README 文档、测试脚本这些看似简单的文件，是工程化开发不可缺少的部分。

下一步计划学习分支管理（branch）、合并（merge）和协作开发（pull request），进一步提升对 Git 的掌握程度。
