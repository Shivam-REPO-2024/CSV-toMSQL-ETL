import logging
from pathlib import Path 
import csv 

def extract_csv(fileName : str)-> list[dict[str:str]] :
    data_dir = Path("data/raw")
    file_path = data_dir / fileName
    data_list =[]
    try:
        with open( file_path,'r',newline="",encoding="utf-8") as f:
            data = csv.DictReader(f)
            
            for row in data:
                data_list.append(row)
    except FileNotFoundError:
        raise FileNotFoundError(f"{fileName} file not found")


    return data_list

customer_record_list = extract_csv(
    "b.csv"
)

print(f"number. of records extracted : {len(customer_record_list)}")