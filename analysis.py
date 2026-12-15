
def get_sales_by_category(df):
    return (
        df.groupby("Category", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
    )


def get_sales_by_region(df):
    return (
        df.groupby("Region", as_index=False)[["Sales", "Profit"]]
        .sum()
    )


def get_top_products(df):
    return (
        df.groupby("Product Name", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
        .head(5)
    )


def get_top_customers(df):
    return (
        df.groupby("Customer Name", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
        .head(5)
    )
