# 第 2 題：整理兩場電子報活動的個人優惠碼
def clean_promo_codes(raw_codes: str) -> list[str]:
    """清理逗號分隔的優惠碼字串，轉大寫並過濾空白。"""
    return [code.strip().upper() for code in raw_codes.split(",") if code.strip()]


def compare_promo_campaigns(raw_ep1: str, raw_ep2: str) -> dict:
    """比較兩場電子報的優惠碼集合關係。"""
    list_ep1 = clean_promo_codes(raw_ep1)
    list_ep2 = clean_promo_codes(raw_ep2)

    set_ep1 = set(list_ep1)
    set_ep2 = set(list_ep2)

    return {
        "ep1_cleaned": list_ep1,
        "ep2_cleaned": list_ep2,
        "both": sorted(set_ep1 & set_ep2),
        "union": sorted(set_ep1 | set_ep2),
        "only_ep1": sorted(set_ep1 - set_ep2),
        "only_ep2": sorted(set_ep2 - set_ep1),
    }


# 測試第 2 題
ep1_raw = " vip100, new50 , VIP100, , save20 "
ep2_raw = " SAVE20, flash80 , vip100, FLASH80 "

result_q2 = compare_promo_campaigns(ep1_raw, ep2_raw)
print("第 1 場清理後：", result_q2["ep1_cleaned"])
print("第 2 場清理後：", result_q2["ep2_cleaned"])
print("兩場皆有：", result_q2["both"])
print("全部不重複：", result_q2["union"])
print("僅第 1 場有：", result_q2["only_ep1"])
print("僅第 2 場有：", result_q2["only_ep2"])
