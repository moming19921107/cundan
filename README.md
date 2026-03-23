# 📦 cd-rate-query Skill

查询系统重要性银行同业存单（CD）价格的 OpenClaw 技能。

## 🎯 功能

- 查询指定月份的系统重要性银行 CD 利率
- 支持 1M/3M/6M/9M/1Y 等期限
- 自动从中国货币网下载数据
- 输出各银行平均利率和整体平均利率

## 🚀 安装

### 方法 1: 使用 ClawHub（推荐）

```bash
clawhub install <your-username>/cd-rate-query
```

### 方法 2: 手动安装

```bash
# 1. 克隆仓库
git clone https://github.com/<your-username>/cd-rate-query.git

# 2. 复制到 OpenClaw 技能目录
cp -r cd-rate-query ~/.openclaw/workspace/skills/

# 3. 安装依赖
pip install openpyxl requests
```

## 💡 使用示例

在 OpenClaw 中直接说：

```
查询 3 月系统重要性银行的同业存单价格
```

或

```
2026 年 1 月银行 CD 利率是多少
```

## 📁 文件结构

```
cd-rate-query/
├── SKILL.md              # 技能配置
├── scripts/
│   ├── download_excel.py # 数据下载
│   └── process_excel.py  # 数据处理
└── references/
    └── bank_list.py      # 银行名单
```

## 📝 注意事项

1. 需要访问中国货币网 (chinamoney.com.cn)
2. 需要 Python 库：`openpyxl`, `requests`
3. 数据 T+1 日发布

## 📊 系统重要性银行名单（21 家）

- 国有大行（6 家）：工商、农业、中国、建设、交通、邮储
- 股份制银行（9 家）：招商、浦发、中信、兴业、光大、华夏、民生、平安、广发
- 城商行（6 家）：宁波、江苏、北京、南京、浙商、上海

## 📄 License

MIT License
