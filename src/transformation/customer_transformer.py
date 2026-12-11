from datetime import datetime




def transform_customer(
        customer_records: list[dict[str,str]],

) -> list[dict]:

    transformed_list =[]

    for row in customer_records:
        temp_dict={}
        for key,value in row.items():
            if key == 'customer_id':
                new_val = value.strip()
                temp_dict[key] = new_val
            elif key == 'customer_name':
                new_val = value.strip()
                temp_dict[key] = new_val
            elif key == 'email':
                new_val = value.strip().lower()
                temp_dict[key] = new_val
            elif key == 'city':
                new_val = value.strip()
                temp_dict[key] = new_val
            elif key == 'registration_date':
                new_val = datetime.strptime(
                    value,
                    "%Y-%m-%d"
                ).date()
                temp_dict[key] = new_val

        transformed_list.append(temp_dict)
    # print(transformed_list)
    return transformed_list