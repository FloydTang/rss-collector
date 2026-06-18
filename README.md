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

---

<!-- jiuliang-about-start -->

## 关于半斤九两 / About EVEN BETTER

半斤九两科技（EVEN BETTER）专注“外贸 + AI”的真实落地。我们希望帮助外贸企业把产品、客户、渠道和团队流程，沉淀成客户看得懂、渠道跑得动、团队留得下的系统。

我们主要提供：

- 外贸 AI 落地方法：围绕 Build / Traffic / Team，判断企业该先建资产、放流量，还是建系统。
- 企业表达与内容增长：把产品、案例、FAQ、老板经验和信任证据，整理成海外客户看得懂的内容资产。
- 主动开发流程：从客户画像、线索搜索、客户背调到开发信和跟进复盘，跑出可复用闭环。
- 团队 AI 工作流：把经验写进 AGENTS.md、SOP、模板库、检查清单和可复用 Skill。

更多内容可以查看我们整理的 [《外贸人 Codex 蓝皮书》](https://github.com/FloydTang/waimaoren-codex-bluebook)。

### 找到我们

- 官网：[tang92.com](https://tang92.com)
- 公众号：半斤九两
- GitHub：[@FloydTang](https://github.com/FloydTang)

扫码关注公众号，领取后续模板、案例和更新；也可以通过公众号后台留言联系九两。

<p>
  <img src="https://raw.githubusercontent.com/FloydTang/waimaoren-codex-bluebook/main/assets/wechat-qr.png" alt="半斤九两公众号二维码" width="180">
</p>

<!-- jiuliang-about-end -->
