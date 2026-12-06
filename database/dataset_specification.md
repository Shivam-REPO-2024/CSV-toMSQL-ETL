# ShopSphere ETL Pipeline

## Dataset Specification

### 1. Project Overview

This document defines the structure, expected data types, mandatory fields, relationships, and validation rules for the CSV datasets used in the Automated CSV-to-MySQL ETL Pipeline.

The project simulates an e-commerce company named **ShopSphere**.

The pipeline will extract data from CSV files, transform and validate records using Python, and load valid records into MySQL. Invalid records will be stored separately with appropriate rejection reasons.

---

### 2. Dataset: `customers.csv`

Represents customers registered with ShopSphere.

| Column Name | Expected Data Type | Mandatory | Description |
| :--- | :--- | :--- | :--- |
| `customer_id` | `VARCHAR` | Yes | Unique customer identifier |
| `customer_name` | `VARCHAR` | Yes | Customer’s full name |
| `email` | `VARCHAR` | Yes | Customer’s email address |
| `city` | `VARCHAR` | Yes | Customer’s city |
| `registration_date` | `DATE` | Yes | Date the customer registered |

#### Primary Key

* `customer_id`

#### Validation Rules

1. `customer_id` must not be `NULL` or empty.
2. `customer_id` must be unique.
3. `customer_name` must not be `NULL` or empty.
4. `email` must follow a basic valid email format.
5. `city` must not be `NULL` or empty.
6. `registration_date` must be a valid date.
7. `registration_date` must not be in the future.
8. Leading/trailing whitespace and inconsistent text formatting should be standardized during transformation.

---

### 3. Dataset: `products.csv`

Represents products available in the ShopSphere catalogue.

| Column Name | Expected Data Type | Mandatory | Description |
| :--- | :--- | :--- | :--- |
| `product_id` | `VARCHAR` | Yes | Unique product identifier |
| `product_name` | `VARCHAR` | Yes | Name of the product |
| `category` | `VARCHAR` | Yes | Product category |
| `price` | `DECIMAL(10,2)` | Yes | Current product price |
| `stock_quantity` | `INT` | Yes | Available stock quantity |

#### Primary Key

* `product_id`

#### Validation Rules

1. `product_id` must not be `NULL` or empty.
2. `product_id` must be unique.git
3. `product_name` must not be `NULL` or empty.
4. `category` must not be `NULL` or empty.
5. `price` must be a valid numeric value greater than zero.
6. `stock_quantity` must be a valid integer greater than or equal to zero.
7. Text fields should be standardized during transformation.

---

### 4. Dataset: `orders.csv`

Represents customer orders placed on ShopSphere.

| Column Name | Expected Data Type | Mandatory | Description |
| :--- | :--- | :--- | :--- |
| `order_id` | `VARCHAR` | Yes | Unique order identifier |
| `customer_id` | `VARCHAR` | Yes | Customer who placed the order |
| `order_date` | `DATE` | Yes | Date the order was placed |
| `order_status` | `VARCHAR` | Yes | Current order status |

#### Primary Key
* `order_id`

#### Foreign Key
* `customer_id` references `customers.customer_id`

#### Allowed Order Statuses
* `Pending`
* `Shipped`
* `Delivered`
* `Cancelled`

#### Validation Rules
1. `order_id` must not be `NULL` or empty.
2. `order_id` must be unique.
3. `customer_id` must not be `NULL` or empty.
4. `customer_id` must reference an existing valid customer.
5. `order_date` must be a valid date.
6. `order_status` must match one of the four allowed statuses.
7. Text values should be standardized during transformation.

---

### 5. Dataset: `order_items.csv`

Represents individual products included in each customer order.

An order can contain multiple products. Therefore, order information and individual order items are stored separately.

| Column Name | Expected Data Type | Mandatory | Description |
| :--- | :--- | :--- | :--- |
| `order_item_id` | `VARCHAR` | Yes | Unique order-item identifier |
| `order_id` | `VARCHAR` | Yes | Associated order identifier |
| `product_id` | `VARCHAR` | Yes | Associated product identifier |
| `quantity` | `INT` | Yes | Number of units ordered |
| `unit_price` | `DECIMAL(10,2)` | Yes | Price per unit at the time of purchase |

#### Primary Key
* `order_item_id`

#### Foreign Keys
* `order_id` references `orders.order_id`
* `product_id` references `products.product_id`

#### Validation Rules
1. `order_item_id` must not be `NULL`.
2. `order_item_id` must be unique.
3. `order_id` must reference an existing valid order.
4. `product_id` must reference an existing valid product.
5. `quantity` must be a valid integer greater than zero.
6. `unit_price` must be a valid numeric value greater than zero.
7. Monetary values must maintain two decimal places of precision.

> **Important Business Rule**
> 
> `unit_price` represents the product’s price at the time the order was placed.
> 
> It must be stored independently of the current product price because product prices may change over time.

---

### 6. Dataset Relationships

The four datasets follow this relational structure:

1. **Customers → Orders:** One-to-Many
2. **Orders → Order_Items:** One-to-Many
3. **Products → Order_Items:** One-to-Many

#### Processing Order

The pipeline must process datasets in the following order:

1. `customers.csv`
2. `products.csv`
3. `orders.csv`
4. `order_items.csv`

This order is necessary because child records depend on valid parent records.

For example:
* An order cannot be accepted if its customer does not exist in the valid customer dataset.
* An order item cannot be accepted if its associated order or product does not exist in the valid datasets.

---

### 7. General Data Quality Requirements

The pipeline should handle the following data-quality problems:

* Missing or empty mandatory fields.
* Duplicate primary keys.
* Invalid data types.
* Invalid dates.
* Invalid email formats.
* Negative or zero values where prohibited.
* Invalid foreign-key references.
* Unsupported order statuses.
* Unnecessary leading or trailing whitespace.
* Inconsistent text formatting.

#### Rejection Requirements

Invalid records must not be silently discarded.

Each rejected record should be retained with:
* Original record data.
* Dataset or source filename.
* Rejection reason or reasons.

The pipeline should collect multiple validation errors for a record wherever practical, rather than stopping at the first error.

---

### 8. Dataset Generation Status

The CSV files have not yet been generated.

The following details will be finalized before dataset creation:

* Exact number of records per CSV file.
* Number of valid records.
* Number of intentionally invalid records.
* Exact duplicate and data-quality scenarios.
* Expected accepted and rejected record counts.
* Expected rejection reasons.

All intentionally introduced data-quality problems must be documented so that pipeline results can be tested against known expected outcomes.

## 9. Dataset Generation and Expected Results

### 9.1 Dataset Overview

The ShopSphere ETL project uses four CSV datasets representing customers, products, orders, and individual order items.

The datasets contain deliberately introduced data-quality problems to test the ETL pipeline’s extraction, transformation, validation, rejection, and loading capabilities.

All datasets use UTF-8 encoding, comma-separated values, and a mandatory header row.

The fixed reference date for dataset validation is `2026-12-06`.

---

### 9.2 Dataset Record Counts

The following table defines the expected record counts.

| Dataset | Total Records | Expected Valid | Expected Invalid |
| :--- | :---: | :---: | :---: |
| `customers.csv` | 20 | 16 | 4 |
| `products.csv` | 12 | 9 | 3 |
| `orders.csv` | 25 | 20 | 5 |
| `order_items.csv` | 40 | 32 | 8 |
| **Total** | **97** | **77** | **20** |

> *Record counts exclude CSV header rows.*

---

### 9.3 Customers Dataset

* **Filename:** `customers.csv`
* **Total records:** 20
* **Expected accepted records:** 16
* **Expected rejected records:** 4

**Intentionally introduced errors:**

| Record | Error | Expected Rejection Reason |
| :--- | :--- | :--- |
| `C017` | Missing `customer_name` | Mandatory field is missing |
| `C018` | Invalid email format | Invalid email address |
| `C019` | Registration date is `2027-01-15` | Registration date cannot be in the future |
| Second `C001` | Duplicate customer ID | Duplicate primary key |

The first occurrence of `C001` is considered the original record and is eligible for validation.

---

### 9.4 Products Dataset

* **Filename:** `products.csv`
* **Total records:** 12
* **Expected accepted records:** 9
* **Expected rejected records:** 3

**Intentionally introduced errors:**

| Record | Error | Expected Rejection Reason |
| :--- | :--- | :--- |
| `P010` | Price is `0.00` | Product price must be greater than zero |
| `P011` | Stock quantity is `-5` | Stock quantity cannot be negative |
| Second `P001` | Duplicate product ID | Duplicate primary key |

The first occurrence of `P001` is considered the original record.

---

### 9.5 Orders Dataset

* **Filename:** `orders.csv`
* **Total records:** 25
* **Expected accepted records:** 20
* **Expected rejected records:** 5

**Intentionally introduced errors:**

| Record | Error | Expected Rejection Reason |
| :--- | :--- | :--- |
| `O021` | References customer `C999` | Foreign key references a nonexistent customer |
| `O022` | Missing `customer_id` | Mandatory field is missing |
| `O023` | Unsupported status: `Processing` | Invalid order status |
| `O024` | Invalid date: `2026-02-30` | Invalid calendar date |
| Second `O001` | Duplicate order ID | Duplicate primary key |

All valid orders must reference customers accepted during the customer-loading stage.

---

### 9.6 Order Items Dataset

* **Filename:** `order_items.csv`
* **Total records:** 40
* **Expected accepted records:** 32
* **Expected rejected records:** 8

**Intentionally introduced errors:**

| Record | Error | Expected Rejection Reason |
| :--- | :--- | :--- |
| `I033` | References rejected order `O021` | Parent order is not accepted |
| `I034` | References nonexistent product `P999` | Foreign key references a nonexistent product |
| `I035` | Quantity is `0` | Quantity must be greater than zero |
| `I036` | Unit price is `0.00` | Unit price must be greater than zero |
| `I037` | Quantity contains `abc` | Invalid integer value |
| `I038` | Missing `order_id` | Mandatory field is missing |
| Second `I001` | Duplicate order item ID | Duplicate primary key |
| `I040` | Unit price is `99.999` | Monetary value exceeds the permitted decimal precision |

The first occurrence of `I001` is considered the original record.

---

### 9.7 Expected Rejection Summary

| Dataset | Missing Fields | Duplicates | Invalid Data Types / Formats | Business Rule Violations | Foreign Key Violations | Total |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Customers** | 1 | 1 | 1 | 1 | 0 | **4** |
| **Products** | 0 | 1 | 0 | 2 | 0 | **3** |
| **Orders** | 1 | 1 | 1 | 1 | 1 | **5** |
| **Order Items** | 1 | 1 | 2 | 3 | 1 | **8** |
| **Total** | **3** | **4** | **4** | **7** | **2** | **20** |

---

### 9.8 Referential Integrity Expectations

Datasets must be processed in the following order:

1. **Customers**
2. **Products**
3. **Orders**
4. **Order Items**

**Expected behaviour:**

* Orders referencing rejected or nonexistent customers must be rejected.
* Order items referencing rejected or nonexistent orders must be rejected.
* Order items referencing nonexistent or rejected products must be rejected.
* Valid child records must not be loaded when their required parent records are unavailable.

The order item `I033` is intentionally designed to test dependency validation because it references `O021`, which is rejected in the orders dataset.

---

### 9.9 Expected Pipeline Results

The expected final results are:

| Metric | Expected Count |
| :--- | :---: |
| Total source records | 97 |
| Valid records | 77 |
| Rejected records | 20 |
| Successfully loaded records | 77 |
| Failed valid-record loads | 0 |

These are baseline expectations for the initial dataset and a clean database.

If a valid record fails during database loading, the pipeline must report that failure rather than silently counting it as successfully loaded.

---

### 9.10 Reproducibility

The following rules apply:

* The source CSV files must remain unchanged during ETL execution.
* The original records must be preserved for rejection reporting.
* The fixed validation reference date is `2026-12-06`.
* All intentionally introduced errors must remain documented.
* Dataset record counts must remain consistent with this specification.
* The generated datasets must be included in the project repository.

These expectations will be used as the baseline for testing the ETL pipeline.
