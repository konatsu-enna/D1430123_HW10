# 第 1 題：製作自己的廣告成效報表
def build_ad_report(
    campaign_name: str,
    impressions: int,
    clicks: int,
    conversions: int,
    spend: float,
    order_value: float,
) -> dict:
    """計算廣告成效指標並回傳摘要字典。"""
    ctr = (clicks / impressions * 100) if impressions > 0 else 0.0
    cpc = (spend / clicks) if clicks > 0 else 0.0
    cpa = (spend / conversions) if conversions > 0 else 0.0
    roas = (order_value / spend) if spend > 0 else 0.0

    return {
        "campaign_name": campaign_name,
        "impressions": impressions,
        "clicks": clicks,
        "conversions": conversions,
        "spend": spend,
        "order_value": order_value,
        "ctr": ctr,
        "cpc": cpc,
        "cpa": cpa,
        "roas": roas,
    }


def print_ad_report(report: dict) -> None:
    """格式化輸出廣告成效報表。"""
    print("=" * 42)
    print(f"廣告活動名稱：{report['campaign_name']}")
    print(f"曝光數：{report['impressions']:,} ｜ 點擊數：{report['clicks']:,} ｜ 轉換數：{report['conversions']:,}")
    print(f"廣告花費：NT$ {report['spend']:,.2f} ｜ 轉換營收：NT$ {report['order_value']:,.2f}")
    print("-" * 42)
    print(f"CTR（點擊率）：{report['ctr']:.2f}%")
    print(f"CPC（每次點擊成本）：NT$ {report['cpc']:.2f}")
    print(f"CPA（每次轉換成本）：NT$ {report['cpa']:.2f}")
    print(f"ROAS（廣告投資報酬率）：{report['roas']:.2f} 倍")
    print("=" * 42)


# 測試第 1 題
report_q1 = build_ad_report(
    campaign_name="冬季新品搜尋廣告",
    impressions=25000,
    clicks=1250,
    conversions=85,
    spend=15000.0,
    order_value=63750.0,
)
print_ad_report(report_q1)
