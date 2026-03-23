# 📦 cd-rate-query Skill

查询系统重要性银行同业存单（CD）价格。

## 🎯 触发关键词

同业存单、CD 价格、CD 利率、存单利率、银行存单、系统重要性银行、中国货币网、chinamoney、银行利率查询

## 📊 功能

- 查询指定月份的系统重要性银行 CD 利率
- 支持 1M/3M/6M/9M/1Y 等期限
- 自动下载并处理 Excel 数据
- 输出各银行平均利率和整体平均利率

## 📁 文件结构

```
cd-rate-query/
├── SKILL.md
├── scripts/
│   ├── download_excel.py
│   └── process_excel.py
└── references/
    └── bank_list.py
```

## 🚀 安装

### 方法 1: ClawHub（推荐）
```bash
clawhub install <your-github-username>/cd-rate-query
```

### 方法 2: 手动安装
```bash
git clone https://github.com/<your-github-username>/cd-rate-query.git
cp -r cd-rate-query ~/.openclaw/workspace/skills/
```

## 💡 使用示例

```
查询 3 月系统重要性银行的同业存单价格
```

## 📝 注意事项

- 需要访问中国货币网 (chinamoney.com.cn)
- 需要安装 openpyxl 库：`pip install openpyxl`
