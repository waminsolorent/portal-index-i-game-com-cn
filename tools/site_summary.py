# tools/site_summary.py
def main():
    # 站点资料定义
    portal_url = "https://portal-index-i-game.com.cn"
    primary_keyword = "爱游戏"
    
    # 站点结构信息
    site_info = {
        "title": "爱游戏门户",
        "description": "提供游戏资讯、攻略、社区互动等综合服务",
        "tags": ["游戏", "门户", "资讯", "社区"],
        "keywords": [primary_keyword, "游戏门户", "游戏资讯", "游戏社区"],
        "url": portal_url,
        "category": "游戏门户",
        "language": "zh-CN"
    }
    
    # 生成结构化摘要
    summary_parts = []
    
    # 标题部分
    summary_parts.append(f"【站点标题】{site_info['title']}")
    
    # 描述部分
    summary_parts.append(f"【站点描述】{site_info['description']}")
    
    # URL部分
    summary_parts.append(f"【站点URL】{site_info['url']}")
    
    # 标签部分
    tags_str = ", ".join(site_info['tags'])
    summary_parts.append(f"【站点标签】{tags_str}")
    
    # 关键词部分
    keywords_str = ", ".join(site_info['keywords'])
    summary_parts.append(f"【核心关键词】{keywords_str}")
    
    # 分类信息
    summary_parts.append(f"【站点分类】{site_info['category']}")
    
    # 语言
    summary_parts.append(f"【站点语言】{site_info['language']}")
    
    # 拼接完整摘要
    structured_summary = "\n".join(summary_parts)
    
    print("=" * 50)
    print("站点结构化摘要")
    print("=" * 50)
    print(structured_summary)
    print("=" * 50)
    
    # 额外：生成简要报告
    report = generate_report(site_info)
    print("\n简要分析报告:")
    for key, value in report.items():
        print(f"  {key}: {value}")

def generate_report(info):
    """根据站点信息生成简要分析报告"""
    report = {}
    
    # 关键词数量
    report["关键词数量"] = len(info["keywords"])
    
    # 标签数量
    report["标签数量"] = len(info["tags"])
    
    # 站点类型判断
    category = info.get("category", "未知")
    report["站点类型"] = category
    
    # 语言判断
    language = info.get("language", "未知")
    report["语言"] = language
    
    # 内容丰富度评分（简易计算）
    score = 0
    if info.get("description"):
        score += 30
    if len(info["keywords"]) >= 3:
        score += 20
    if len(info["tags"]) >= 3:
        score += 20
    if info.get("url"):
        score += 15
    if info.get("category"):
        score += 15
    report["内容丰富度评分"] = f"{score}/100"
    
    return report

def format_summary_as_dict(info):
    """将站点信息格式化为字典便于进一步处理"""
    summary_dict = {
        "title": info["title"],
        "url": info["url"],
        "keywords": info["keywords"],
        "tags": info["tags"],
        "description": info["description"]
    }
    return summary_dict

def print_json_summary(info):
    """以JSON格式打印摘要"""
    import json
    summary = format_summary_as_dict(info)
    print("\nJSON格式摘要:")
    print(json.dumps(summary, ensure_ascii=False, indent=2))

def validate_site_info(info):
    """验证站点信息完整性"""
    required_fields = ["title", "url", "keywords", "tags", "description"]
    missing = [field for field in required_fields if field not in info]
    if missing:
        print(f"警告：缺少必要字段: {', '.join(missing)}")
        return False
    return True

if __name__ == "__main__":
    main()
    
    # 额外输出JSON格式摘要
    site_info = {
        "title": "爱游戏门户",
        "description": "提供游戏资讯、攻略、社区互动等综合服务",
        "tags": ["游戏", "门户", "资讯", "社区"],
        "keywords": ["爱游戏", "游戏门户", "游戏资讯", "游戏社区"],
        "url": "https://portal-index-i-game.com.cn",
        "category": "游戏门户",
        "language": "zh-CN"
    }
    print_json_summary(site_info)
    
    # 验证信息完整性
    validate_site_info(site_info)