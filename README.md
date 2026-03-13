# RSS采集系统 v2.0 📡⚡

> 半斤九两科技 AI 资讯自动化采集系统

## ✨ 特性

- **链接清洗** - 智能过滤非文章页面（分类页、标签页、用户页等）
- **智能去重** - 跨源去重，URL级 + 内容哈希级双重去重
- **语言分类** - 自动识别中文🇨🇳/英文🇺🇸
- **类型标记** - 自动分类 AI营销 / AI科技 / 出海
- **10个精选RSS源** - 覆盖 AI 科技、营销、出海等领域

## 🎯 价值与意义

- 解决什么问题：手动浏览多个 RSS 源效率低下，重复内容多
- 适用场景：AI 从业者、创业者、投资人获取每日行业资讯

## 🚀 快速开始

```bash
# 克隆项目
git clone https://github.com/FloydTang/rss-collector.git
cd rss-collector

# 安装依赖
pip install feedparser

# 运行采集
python rss_collector.py
```

## 📂 项目结构

```
rss-collector/
├── rss_collector.py    # 核心采集脚本
├── requirements.txt     # Python 依赖
└── README.md           # 项目文档
```

## ⚙️ 配置参数

修改 `RSS_SOURCES` 列表即可添加/删除 RSS 源：

```python
RSS_SOURCES = [
    {
        "name": "源名称",
        "url": "RSS链接",
        "category": "分类",
        "lang": "语言"
    },
    # 更多源...
]
```

## 🤝 贡献

欢迎提交 Issue 和 PR！

## 📄 许可证

MIT License

## 📞 联系

- 公众号：半斤九两

---

**Version**: 2.0  
**Last Updated**: 2026-03-13
