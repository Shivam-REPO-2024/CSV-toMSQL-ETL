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