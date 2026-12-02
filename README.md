# HW10 Python 函式操作：數位行銷隨堂實作（四題整合版）


# --- 第 1 題：製作自己的廣告成效報表 ---
def build_ad_report(
    campaign_name: str,
    impressions: int,
    clicks: int,
    conversions: int,
    spend: float,
    order_value: float,
) -> dict:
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
    print(f"【Q1 廣告成效報表】{report['campaign_name']}")
    print(
        f"曝光: {report['impressions']:,}, 點擊: {report['clicks']:,}, "
        f"轉換: {report['conversions']:,}, 花費: {report['spend']:,.2f}, 營收: {report['order_value']:,.2f}"
    )
    print(
        f"CTR: {report['ctr']:.2f}% | CPC: {report['cpc']:.2f} | "
        f"CPA: {report['cpa']:.2f} | ROAS: {report['roas']:.2f}"
    )


# --- 第 2 題：整理兩場電子報活動的個人優惠碼 ---
def clean_promo_codes(raw_codes: str) -> list[str]:
    return [code.strip().upper() for code in raw_codes.split(",") if code.strip()]


def compare_promo_campaigns(raw_ep1: str, raw_ep2: str) -> dict:
    set_ep1 = set(clean_promo_codes(raw_ep1))
    set_ep2 = set(clean_promo_codes(raw_ep2))
    return {
        "both": sorted(set_ep1 & set_ep2),
        "union": sorted(set_ep1 | set_ep2),
        "only_ep1": sorted(set_ep1 - set_ep2),
        "only_ep2": sorted(set_ep2 - set_ep1),
    }


# --- 第 3 題：遞迴計算個人活動的累計廣告費 ---
def recursive_daily_spend(daily_spends: list[float], index: int = 0) -> float:
    if index >= len(daily_spends):
        return 0.0
    return daily_spends[index] + recursive_daily_spend(daily_spends, index + 1)


# --- 第 4 題：清理素材點擊資料並產生排名 ---
def rank_creative_clicks(raw_records: list[tuple[str, int | str]]) -> list[dict]:
    aggregated: dict[str, int] = {}
    for creative, clicks in raw_records:
        name = str(creative).strip().title()
        if not name:
            continue
        try:
            cnt = max(0, int(clicks))
        except (ValueError, TypeError):
            cnt = 0
        aggregated[name] = aggregated.get(name, 0) + cnt

    total = sum(aggregated.values())
    sorted_items = sorted(aggregated.items(), key=lambda x: x[1], reverse=True)
    return [
        {
            "rank": idx,
            "creative": name,
            "clicks": cnt,
            "share_pct": (cnt / total * 100) if total > 0 else 0.0,
        }
        for idx, (name, cnt) in enumerate(sorted_items, start=1)
    ]


def main() -> None:
    print("=== Q1 ===")
    q1 = build_ad_report("品牌週年慶廣告", 40000, 1800, 120, 24000.0, 96000.0)
    print_ad_report(q1)

    print("\n=== Q2 ===")
    q2 = compare_promo_campaigns(" new10, vip50 , new10 ", " VIP50, spring30 , ")
    print("兩場皆有：", q2["both"])
    print("全部不重複：", q2["union"])
    print("僅第 1 場：", q2["only_ep1"])
    print("僅第 2 場：", q2["only_ep2"])

    print("\n=== Q3 ===")
    q3_total = recursive_daily_spend([1500.0, 1800.0, 2100.0, 1600.0])
    print(f"遞迴累計廣告費：NT$ {q3_total:,.2f}")

    print("\n=== Q4 ===")
    q4_rank = rank_creative_clicks([
        (" hero_banner ", 950),
        ("story_ad", 1200),
        ("HERO_BANNER", 450),
        ("popup_card", 600),
    ])
    for row in q4_rank:
        print(f"#{row['rank']} {row['creative']} - {row['clicks']} 次 ({row['share_pct']:.2f}%)")


if __name__ == "__
