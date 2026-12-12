def summarize_sales(daily_sales):
    totalRevenue = sum(daily_sales)
    day_count = len(daily_sales)
    averageRevenue = totalRevenue / day_count if day_count else 0
    highest_sale = max(daily_sales, default=0)
    return {
        "total": totalRevenue,
        "average": averageRevenue,
        "highest": highest_sale,
    }


def build_heading(store_name, reportDate):
    reportTitle = f"Sales report for {store_name}"
    return f"{reportTitle}\n{reportDate}"
