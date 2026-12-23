# My OJ Platforms（C-OJ + CPP-OJ）

个人 C / C++ 本地与 GitHub Codespaces 刷题判题平台合集：

- **C-OJ**（[`c-oj-platform/`](c-oj-platform/)）：C 语言知识点题库（67 题），端口 **`8081`**
- **CPP-OJ**（[`cpp-oj-platform/`](cpp-oj-platform/)）：C → C++ 过渡题库（43 题 + 7 章知识点总结），端口 **`8082`**

## 在 GitHub Codespaces 中使用（推荐，免手动启动）

1. 在 GitHub 仓库主页点击 **`<> Code`** → **`Codespaces`** → **`Create codespace on main`**；
2. 首次启动会自动安装 `gcc` / `g++`，并在后台拉起两个 OJ 服务；
3. 在底部的 **`PORTS（端口）`** 面板中点击 `8081`（C-OJ）或 `8082`（CPP-OJ）右侧的浏览器图标即可直接刷题。

> 如需手动重启服务，可在 Codespaces 终端运行 `bash .devcontainer/start-oj.sh`。

## 在本地 Windows 使用

```powershell
# 启动 C-OJ (http://127.0.0.1:8081/)
python c-oj-platform/oj.py

# 启动 CPP-OJ (http://127.0.0.1:8082/)
python cpp-oj-platform/oj.py
```
