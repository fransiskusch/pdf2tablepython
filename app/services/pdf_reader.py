import pdfplumber
import pandas as pd

def read_pdf(file_path: str) -> pd.DataFrame:
    all_data = []

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            table = page.extract_table()
            if table:
                df = pd.DataFrame(table[2:], columns=table[1])
                if 'Code STNK' in df.columns:
                    df = df.drop(columns=['Code STNK'])
                all_data.append(df)

    final_df = pd.concat(all_data, ignore_index=True)
    return final_df