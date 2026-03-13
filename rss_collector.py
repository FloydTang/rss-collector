#!/usr/bin/env python3
"""
RSS采集系统 v2.0
==============

半斤九两科技 RSS 自动化采集系统

核心功能:
- 链接清洗（过滤非文章页面）
- 智能去重（跨源去重）
- 语言分类（中文🇨🇳/英文🇺🇸）
- 类型标记（AI营销/AI科技/出海）
- 10个精选RSS源

Author: 半斤九两科技
Version: 2.0
Date: 2026-03-13
"""

import feedparser
import hashlib
import re
import json
import os
from datetime import datetime
from urllib.parse import urlparse
from collections import defaultdict

# ==================== 配置 ====================

# 10个精选RSS源
RSS_SOURCES = [
    {
        "name": "36氪",
        "url": "https://36kr.com/feed",
        "category": "AI科技",
        "lang": "zh"
    },
    {
        "name": "TechCrunch AI",
        "url": "https://techcrunch.com/category/ai/feed/",
        "category": "AI科技",
        "lang": "en"
    },
    {
        "name": "Search Engine Journal",
        "url": "https://www.searchenginejournal.com/feed/",
        "category": "AI营销",
        "lang": "en"
    },
    {
        "name": "Lenny's Newsletter",
        "url": "https://www.lennysnewsletter.com/feed",
        "category": "AI科技",
        "lang": "en"
    },
    {
        "name": "AI Business",
        "url": "https://aibusiness.com/rss.xml",
        "category": "AI科技",
        "lang": "en"
    },
    {
        "name": "出海观察",
        "url": "https://36kr.com/information/49/feed",
        "category": "出海",
        "lang": "zh"
    },
    {
        "name": "营销洞察",
        "url": "https://36kr.com/information/50/feed",
        "category": "AI营销",
        "lang": "zh"
    },
    {
        "name": "The Verge",
        "url": "https://www.theverge.com/rss/index.xml",
        "category": "AI科技",
        "lang": "en"
    },
    {
        "name": "Wired",
        "url": "https://www.wired.com/feed/rss",
        "category": "AI科技",
        "lang": "en"
    },
    {
        "name": "彭博",
        "url": "https://feeds.bloomberg.com/markets/news.rss",
        "category": "出海",
        "lang": "en"
    }
]

# 非文章页面URL模式（需要过滤）
NON_ARTICLE_PATTERNS = [
    r'/tag/',
    r'/tags/',
    r'/category/',
    r'/categories/',
    r'/author/',
    r'/page/',
    r'/user/',
    r'/profile/',
    r'/search\?',
    r'/feed$',
    r'/rss$',
    r'/atom$',
    r'/sitemap',
    r'\.xml$',
    r'/archive/',
    r'/date/',
    r'/year/',
    r'/month/',
]

# 文章页面关键词（至少包含一个）
ARTICLE_KEYWORDS = [
    '/p/',
    '/news/',
    '/article/',
    '/post/',
    '/story/',
    '-',
    '.html',
    '.htm',
]

# ==================== 核心功能 ====================

class RSSCollector:
    """RSS采集器"""
    
    def __init__(self):
        self.seen_urls = set()  # 全局去重
        self.seen_hashes = set()  # 内容去重
        self.articles = []
        
    def clean_url(self, url: str) -> str:
        """
        链接清洗：过滤非文章页面
        
        Args:
            url: 原始URL
            
        Returns:
            清洗后的URL，如果是无效页面则返回None
        """
        if not url:
            return None
            
        # 移除URL参数
        parsed = urlparse(url)
        clean_path = parsed.path
        
        # 检查是否匹配非文章模式
        for pattern in NON_ARTICLE_PATTERNS:
            if re.search(pattern, clean_path, re.IGNORECASE):
                return None
                
        # 检查是否包含文章关键词
        has_article_keyword = any(kw in clean_path.lower() for kw in ARTICLE_KEYWORDS)
        
        # 如果没有文章关键词，且不是以/结尾的目录，可能是无效页面
        if not has_article_keyword and not clean_path.endswith('/'):
            # 允许纯数字/字母的文章ID
            if not re.match(r'^/[\w-]+$', clean_path):
                return None
                
        return url
    
    def detect_language(self, text: str) -> str:
        """
        语言分类：检测文本语言
        
        Args:
            text: 文本内容
            
        Returns:
            'zh' 中文 或 'en' 英文
        """
        if not text:
            return 'en'
            
        # 简单统计：中文字符占比
        chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', text))
        total_chars = len(text)
        
        if total_chars > 0 and chinese_chars / total_chars > 0.3:
            return 'zh'
        return 'en'
    
    def categorize_content(self, title: str, summary: str) -> str:
        """
        类型标记：根据内容分类
        
        Args:
            title: 标题
            summary: 摘要
            
        Returns:
            分类：AI营销/AI科技/出海
        """
        content = (title or '') + ' ' + (summary or '')
        content_lower = content.lower()
        
        # 营销关键词
        marketing_keywords = [
            'marketing', 'seo', 'sem', '广告', '投放', '增长', 
            '转化', '品牌', '内容营销', '社交媒体', '广告投放',
            'google ads', 'facebook ads', 'tiktok ads'
        ]
        
        # 出海关键词
        overseas_keywords = [
            '出海', '海外', 'global', 'international', 'overseas',
            'export', 'cross-border', '跨境', 'globalization'
        ]
        
        # 优先匹配
        if any(kw in content_lower for kw in marketing_keywords):
            return 'AI营销'
        if any(kw in content_lower for kw in overseas_keywords):
            return '出海'
            
        return 'AI科技'
    
    def compute_hash(self, title: str, link: str) -> str:
        """
        智能去重：计算内容哈希
        
        Args:
            title: 标题
            link: 链接
            
        Returns:
            内容哈希值
        """
        content = f"{title}|{link}".lower().strip()
        return hashlib.md5(content.encode('utf-8')).hexdigest()
    
    def parse_date(self, entry) -> str:
        """解析发布日期"""
        if hasattr(entry, 'published'):
            try:
                dt = datetime(*entry.published_parsed[:6])
                return dt.strftime('%Y-%m-%d %H:%M:%S')
            except:
                pass
        return datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    def collect_from_source(self, source: dict) -> list:
        """
        从单个RSS源采集
        
        Args:
            source: 源配置
            
        Returns:
            文章列表
        """
        articles = []
        source_name = source['name']
        
        try:
            feed = feedparser.parse(source['url'])
            
            for entry in feed.entries:
                # 链接清洗
                link = self.clean_url(entry.get('link', ''))
                if not link:
                    continue
                
                # 全局URL去重
                if link in self.seen_urls:
                    continue
                self.seen_urls.add(link)
                
                title = entry.get('title', '无标题')
                summary = entry.get('summary', '')[:500]  # 截取摘要
                
                # 内容哈希去重
                content_hash = self.compute_hash(title, link)
                if content_hash in self.seen_hashes:
                    continue
                self.seen_hashes.add(content_hash)
                
                # 自动语言检测
                detected_lang = self.detect_language(title + ' ' + summary)
                lang_label = '🇨🇳中文' if detected_lang == 'zh' else '🇺🇸英文'
                
                # 自动分类
                category = self.categorize_content(title, summary)
                
                article = {
                    'id': content_hash[:12],
                    'title': title.strip(),
                    'link': link,
                    'summary': summary.strip(),
                    'source': source_name,
                    'category': category,
                    'lang': lang_label,
                    'published': self.parse_date(entry),
                    'score': self.calculate_score(title, summary),
                    'score_reason': self.get_score_reason(title, summary)
                }
                articles.append(article)
                
        except Exception as e:
            print(f"[{source_name}] 采集失败: {e}")
            
        return articles
    
    def calculate_score(self, title: str, summary: str) -> float:
        """计算文章评分"""
        score = 5.0
        content = (title + ' ' + summary).lower()
        
        # 加分项
        positive_keywords = ['融资', 'funding', 'series', 'round', 'launch', 
                           '发布', 'announce', '突破', 'breakthrough', '创新']
        for kw in positive_keywords:
            if kw in content:
                score += 0.5
                
        # 减分项
        negative_keywords = ['广告', 'ad/', 'sponsor', 'promoted']
        for kw in negative_keywords:
            if kw in content:
                score -= 0.3
                
        return min(10.0, max(1.0, score))
    
    def get_score_reason(self, title: str, summary: str) -> str:
        """获取评分原因"""
        content = (title + ' ' + summary).lower()
        
        if any(k in content for k in ['融资', 'funding', 'series a', 'series b']):
            return '资本动态值得关注'
        if any(k in content for k in ['发布', 'announce', 'launch', '新功能']):
            return '新产品/功能发布'
        if any(k in content for k in ['行业', '趋势', 'trend', 'future']):
            return '行业趋势分析'
            
        return '一般资讯，可作参考'
    
    def collect_all(self) -> dict:
        """采集所有RSS源"""
        print("🚀 开始RSS采集...")
        
        for source in RSS_SOURCES:
            print(f"📡 采集: {source['name']} ({source['category']})")
            articles = self.collect_from_source(source)
            self.articles.extend(articles)
            print(f"   获取 {len(articles)} 篇文章")
        
        # 按评分排序
        self.articles.sort(key=lambda x: x['score'], reverse=True)
        
        # 统计
        result = {
            'timestamp': datetime.now().isoformat(),
            'total_collected': len(self.articles),
            'unique_articles': len(set(a['id'] for a in self.articles)),
            'grade_distribution': self.get_grade_distribution(),
            'articles': self.articles,
            'recommended': self.articles[:5]  # 推荐前5篇
        }
        
        print(f"\n✅ 采集完成！共 {len(self.articles)} 篇独特文章")
        return result
    
    def get_grade_distribution(self) -> dict:
        """获取评分分布"""
        distribution = {'s_grade': 0, 'a_grade': 0, 'b_grade': 0, 'c_grade': 0}
        
        for article in self.articles:
            score = article['score']
            if score >= 9:
                distribution['s_grade'] += 1
            elif score >= 7:
                distribution['a_grade'] += 1
            elif score >= 5:
                distribution['b_grade'] += 1
            else:
                distribution['c_grade'] += 1
                
        return distribution


# ==================== 主程序 ====================

def main():
    """主入口"""
    collector = RSSCollector()
    result = collector.collect_all()
    
    # 保存结果
    output_file = 'rss_output.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        
    print(f"\n📁 结果已保存到: {output_file}")
    
    # 打印统计
    dist = result['grade_distribution']
    print(f"\n📊 评分分布:")
    print(f"   S级 (≥9分): {dist['s_grade']} 篇")
    print(f"   A级 (7-9分): {dist['a_grade']} 篇")
    print(f"   B级 (5-7分): {dist['b_grade']} 篇")
    print(f"   C级 (<5分): {dist['c_grade']} 篇")


if __name__ == '__main__':
    main()
