import logging
from pathlib import Path 
import csv 

from src.transformation.customer_transformer import transform_customer


logger = logging.getLogger(__name__)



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




expected_customer_headers = [
    'customer_id',
    'customer_name',
    'email',
    'city',
    'registration_date'
]




customer_record_list = extract_csv(
    "customers.csv",
    expected_headers=expected_customer_headers
)
print(customer_record_list)
print(f"number. of records extracted : {len(customer_record_list)}")

transformed_list = transform_customer(customer_records=customer_record_list)
print(transformed_list)
print(type(transformed_list[0]["registration_date"]))
