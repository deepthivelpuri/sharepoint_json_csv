from src.extract import extract
from src.transform import transform
from src.load import load_csv


if __name__=='__main__':
    df=extract()
    final_df=transform(df)
    load_csv(final_df)
