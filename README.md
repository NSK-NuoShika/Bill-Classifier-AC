# Bill-Classifier

## 概述

Bill-Classifier，即账单分类系统。支持交互式启动和命令行调用。导入 Excel 格式的账单文件，通过 API 调用大模型对账单个性化分类，输出分类后的 Excel 文件，程序支持用户自定义分类种类、分类要求等个性化分类需求，可持久化用户配置，支持微信、支付宝格式的账单文件，为 AI 与账单分类的结合提供了新的解决方案。

## 启动方式

1. 克隆本仓库到本地。

2. 使用 `cd` 命令进入仓库根目录。

3. 创建虚拟环境。

   ```bash
   python -m venv .venv
   .venv\Scripts\activate.bat
   ```

4. 按照依赖。

   ```bash
   pip install -r requirements.txt
   ```

5. 启动程序。

   ```bash
   python src/interactive.py
   ```

## 注意

1. 支付宝或微信账单原样导出，切勿增删数据。
2. 支付宝导出为 csv 格式，使用 Excel 打开后另存为 xlsx 格式后再传入本程序。
3. 输出目录默认为桌面。



## 许可证

本项目使用 MIT 开源协议，详见 [LICENSE](LICENSE)。



