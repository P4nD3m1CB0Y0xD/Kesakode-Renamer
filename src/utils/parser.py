import re
import pandas as pd

def treat_kesakode_data(addr, ident, lev):
    return {
        "address_va": addr.apply(hex).tolist(),
        "identification": ident.tolist(),
        "level": lev.tolist()
    }


def read_kesakode_csv(filename: str) -> pd.DataFrame:
    return pd.read_csv(filename, sep=",").dropna()


def kesakode_parser(filename: str, _level: str):
    formated_list = []
    
    kesakode_df = read_kesakode_csv(filename)
    
    address_va = kesakode_df["Address (VA)"]
    identification = kesakode_df["Identification"]
    level = kesakode_df["Level"]
    
    kesakode_data = treat_kesakode_data(
        addr=address_va,
        ident=identification,
        lev=level
    )
    
    user_level = _level.lower() if _level else "all"
    
    for addr, name, lev in zip(kesakode_data["address_va"], kesakode_data["identification"], kesakode_data["level"]):
        row_level = str(lev).lower()

        if user_level == "all" or user_level in row_level:
            cleaned_name = name.replace(" + ", "_").replace(" ", "").lower()
            cleaned_name = re.sub(r"\(\d+%\)", "", cleaned_name)
            
            parsed_name = f"{addr.replace('0x', 'kesakode_')}_{cleaned_name}"
            
            formated_list.append(
                {
                    "addr": addr,
                    "func": parsed_name
                }
            )

    return formated_list
