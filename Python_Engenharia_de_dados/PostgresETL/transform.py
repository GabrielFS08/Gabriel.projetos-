import pandas as pd


def transform_product(product_df: pd.DataFrame) -> pd.DataFrame:
    df = product_df.copy()
    df = df.rename(columns = {
        "id" : "product_id",
        "title": "product_name",
        "price": "product_price",
        "category" : "product_category",
        "description" : "description"
    })

    df = df[[
        "product_id",
        "product_name",
        "product_price",
        "product_category",
        "description"
    ]]

    df["product_price"] = df["product_price"].astype(float)
    return df


def transform_user(user_df: pd.DataFrame) -> pd.DataFrame:
    df = user_df.copy()
    df["firstname"] = df["name"].apply(lambda x: x["firstname"])
    df["lastname"] = df["name"].apply(lambda x: x["lastname"])

    df["street"] = df["address"].apply(lambda x: x["street"])
    df["city"] = df["address"].apply(lambda x: x["city"])
    df["zipcode"] = df["address"].apply(lambda x: x["zipcode"])

    df = df.rename(columns= {
        "id": "user_id",
        "email": "user_email",
        "username": "username",
    })

    df = df[[
        "user_id",
        "user_email",
        "username",
        "firstname",
        "lastname",
        "street",
        "city",
        "zipcode"
    ]]

    return df