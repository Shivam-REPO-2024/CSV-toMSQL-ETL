import logging
from pathlib import Path 
import csv 

logger = logging.getLogger(__name__)

# expected_customer_headers = [
#     'customer_id',
#     'customer_name',
#     'email',
#     'city',
#     'registration_date'
# ]

def extract_csv(
        file_name : str,
        expected_headers : list[str] )-> list[dict[str,str]] :
    
    data_dir = Path("data/raw")
    file_path = data_dir / file_name
    data_list =[]
    try:
        with open( file_path,'r',newline="",encoding="utf-8") as f:
            data = csv.DictReader(f)
            actual_headers = data.fieldnames

            if len(actual_headers) is None:
                raise ValueError("CSV file is empty or missing headers ")
            
            if len(expected_headers) == len(actual_headers):
                if actual_headers != expected_headers:
                        raise ValueError("Invalid CSV headers")
                logger.info("All columns are accordin gto schema.")
            else:
                logger.error("Invalid column count.")
                raise ValueError("Invalid column count.")

            for row in data:
                data_list.append(row)

            logger.info(
                "Successfully extracted %d records from %s",
                len(data_list),
                file_name
            )
    except FileNotFoundError:
        logger.error(
            f"{file_name} is missging !! "
        )
        raise FileNotFoundError(f"{file_name} file not found")


    return data_list

# customer_record_list = extract_csv(
#     "customers.csv"
# )
# print(customer_record_list)
# print(f"number. of records extracted : {len(customer_record_list)}")