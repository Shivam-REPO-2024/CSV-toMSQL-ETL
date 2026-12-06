# ETL Pipeline Architecture

## 1. Overall ETL Flow

The project implements an automated CSV-to-MySQL ETL pipeline for the **ShopSphere** e-commerce dataset.

The pipeline follows this sequence:

```text
                    CSV Files
                        |
                        v
                 EXTRACTION
                        |
                        v
                TRANSFORMATION
                        |
                        v
                  VALIDATION
                        |
               +--------+--------+
               |                 |
               v                 v
         VALID RECORDS     REJECTED RECORDS
               |                 |
               v                 v
            LOADING          REPORTING
               |                 |
               v                 v
          MySQL Database    Rejection Reports
                                 |
                                 v
                           Error Details

        LOGGING monitors all pipeline stages.
```

### Pipeline Stages

1. **Extraction:** Reads records from the source CSV files.
2. **Transformation:** Cleans and standardizes the extracted data.
3. **Validation:** Checks records against the dataset specification and business rules.
4. **Loading:** Inserts accepted records into the MySQL database.
5. **Reporting:** Generates rejection reports and execution summaries.
6. **Logging:** Records pipeline activities, warnings, errors, and execution details.

---

## 2. Responsibility of Each Module

The project separates responsibilities into independent Python modules.

| Module | Responsibility |
| :--- | :--- |
| `extraction/` | Reads CSV files and extracts records. |
| `transformation/` | Cleans and standardizes extracted values. |
| `validation/` | Checks required fields, data types, formats, constraints, duplicate IDs, business rules, and foreign-key references. |
| `loading/` | Inserts valid records into the MySQL database. |
| `reporting/` | Generates rejected-record reports and pipeline execution summaries. |

### Detailed Responsibilities

#### Extraction Module
- Locate source CSV files.
- Open CSV files using UTF-8 encoding.
- Read records using the CSV header.
- Convert each CSV row into a Python dictionary.
- Preserve the original values for later error reporting.
- Handle missing files and unreadable CSV files.

#### Transformation Module
- Remove unnecessary leading and trailing whitespace.
- Normalize email addresses to lowercase.
- Standardize category and order-status capitalization.
- Convert values into appropriate Python data types where required.
- Preserve the original record so rejected records can be traced back to their source.

#### Validation Module
- Check mandatory fields.
- Identify duplicate primary keys.
- Validate email structure and date formats.
- Validate numeric values and decimal precision.
- Apply business rules.
- Verify foreign-key references against previously accepted parent records.
- Collect validation errors for rejected records.

#### Loading Module
- Establish a connection to MySQL.
- Insert accepted records into the appropriate tables.
- Load parent records before dependent records.
- Handle database insertion errors.
- Use transactions to maintain database consistency.

#### Reporting Module
- Generate reports containing rejected records and their rejection reasons.
- Record total, accepted, and rejected record counts.
- Generate a pipeline execution summary.
- Store reports in the `reports/` directory.

#### Logging
Logging will monitor the complete pipeline. It will record:
- Pipeline start and completion.
- Files successfully extracted.
- Number of records processed.
- Accepted and rejected record counts.
- Validation failures.
- Database insertion errors.
- Unexpected exceptions.

---

## 3. Dataset Processing Order

The four datasets must be processed in the following order:

| Order | Dataset | MySQL Table | Reason |
| :---: | :--- | :--- | :--- |
| 1 | `customers.csv` | `customers` | Parent table; no foreign-key dependency. |
| 2 | `products.csv` | `products` | Parent table; no foreign-key dependency. |
| 3 | `orders.csv` | `orders` | Depends on accepted customer records. |
| 4 | `order_items.csv` | `order_items` | Depends on accepted order and product records. |

### Foreign-Key Dependencies

```text
CUSTOMERS
    |
    v
  ORDERS
    |
    v
ORDER_ITEMS
    ^
    |
 PRODUCTS
```

The processing order is necessary because child records must reference valid parent records. For example:
- An order cannot be accepted if its customer does not exist in the accepted `customers` dataset.
- An order item cannot be accepted if its order or product does not exist in the accepted parent records.

---

## 4. Separation of Valid and Rejected Records

After extraction and transformation, every record must pass through the validation module. The validation module separates records into two categories.

### Valid Records
- A record is considered valid when it satisfies all applicable validation rules.
- Valid records are passed to the loading module and inserted into MySQL.

### Rejected Records
A record is rejected when it violates one or more validation rules. Examples include:
- Missing mandatory values.
- Duplicate primary keys.
- Invalid email formats.
- Invalid dates.
- Negative stock quantities.
- Zero or negative product prices.
- Invalid foreign-key references.

> **Note:** Rejected records must not be inserted into MySQL.

### Rejection Handling
Each rejected record should retain:
- Dataset name.
- Original record values.
- Record identifier, when available.
- One or more rejection reasons.

Rejected records will be stored in reports under `reports/`. The original source CSV files must remain unchanged.

---

## 5. Expected Output of Each Stage

The pipeline will process four CSV files containing a total of **97 records**.

### Expected Dataset Counts

| Dataset | Total Records | Expected Valid | Expected Rejected |
| :--- | :---: | :---: | :---: |
| Customers | 20 | 16 | 4 |
| Products | 12 | 9 | 3 |
| Orders | 25 | 20 | 5 |
| Order Items | 40 | 32 | 8 |
| **Total** | **97** | **77** | **20** |

### Stage 1: Extraction
Expected output:
- Four CSV files successfully read.
- 97 raw records extracted.
- Each record represented as a Python dictionary.
- Original field values preserved.

### Stage 2: Transformation
Expected output:
- Extracted records cleaned and standardized.
- Unnecessary whitespace removed.
- Email addresses converted to lowercase.
- Category and status values standardized.
- Original records retained for rejection reporting.
- The number of records should remain **97**.

### Stage 3: Validation
Expected output:
- 77 accepted records.
- 20 rejected records.
- Rejection reasons recorded.
- Foreign-key references checked against accepted parent records.

### Stage 4: Loading
Expected output:
- 16 customer records inserted.
- 9 product records inserted.
- 20 order records inserted.
- 32 order-item records inserted.
- Expected total database records: **77**.

### Stage 5: Reporting
Expected output:
- Rejected-record reports.
- Dataset-wise record counts.
- Total accepted and rejected counts.
- Pipeline execution summary.

### Stage 6: Logging
Expected output:
- Pipeline execution logs.
- Extraction details.
- Transformation and validation details.
- Database loading results.
- Errors and warnings.

### Final Expected Pipeline Result

| Metric | Expected Result |
| :--- | :---: |
| Total source records | 97 |
| Successfully accepted records | 77 |
| Rejected records | 20 |
| Records expected in MySQL | 77 |
| Source CSV files | 4 |

*These counts represent the expected results for the current test dataset. They will be used to verify the pipeline during testing.*