# InvenTree Parts — API Manual Test Cases

*Generated from InvenTree API schema: https://docs.inventree.org/en/stable/api/schema/part/*

## Summary Table

| TC ID       | Method   | Endpoint                    | Scenario                              | Expected Status |
|-------------|----------|-----------------------------|---------------------------------------|-----------------|
| TC-API-001  | POST     | /api/part/                  | Create with minimum payload           | 201             |
| TC-API-002  | POST     | /api/part/                  | Create with full payload              | 201             |
| TC-API-003  | GET      | /api/part/{pk}/             | Read existing part                    | 200             |
| TC-API-004  | PATCH    | /api/part/{pk}/             | Update description                    | 200             |
| TC-API-005  | DELETE   | /api/part/{pk}/             | Delete part                           | 204             |
| TC-API-006  | GET      | /api/part/?limit=5          | Paginated list                        | 200             |
| TC-API-007  | GET      | /api/part/?search=name      | Search by name                        | 200             |
| TC-API-008  | GET      | /api/part/?active=true      | Filter by active status               | 200             |
| TC-API-009  | POST     | /api/part/                  | Missing required name field           | 400             |
| TC-API-010  | POST     | /api/part/                  | Duplicate IPN                         | 400             |
| TC-API-011  | GET      | /api/part/                  | Unauthenticated request               | 401/403         |
| TC-API-012  | GET      | /api/part/999999999/        | Non-existent part                     | 404             |
| TC-API-013  | GET      | /api/part/{pk}/             | Response schema validation            | 200             |
| TC-API-014  | POST     | /api/part/                  | virtual=True persists                 | 201             |
| TC-API-015  | PATCH    | /api/part/{pk}/             | Deactivate part (active=False)        | 200             |
| TC-CAT-001  | POST     | /api/part/category/         | Create root category                  | 201             |
| TC-CAT-002  | POST     | /api/part/category/         | Create child with parent              | 201             |
| TC-CAT-003  | GET      | /api/part/category/         | List all categories                   | 200             |
| TC-CAT-004  | GET      | /api/part/category/?parent= | Filter by parent                      | 200             |
| TC-CAT-005  | POST     | /api/part/                  | Assign part to category               | 201             |
| TC-CAT-006  | DELETE   | /api/part/category/{pk}/    | Delete category                       | 204             |
| TC-CAT-007  | POST     | /api/part/category/         | Missing name field                    | 400             |

---

## Detailed Test Cases

### TC-API-001: Create Part — Minimum Payload
**Method:** POST  
**Endpoint:** `/api/part/`  
**Headers:** `Authorization: Token <token>`, `Content-Type: application/json`  
**Body:**
```json
{ "name": "Test Part Minimum" }
```
**Expected Status:** 201  
**Assertions:**
- `response.pk` is an integer
- `response.name == "Test Part Minimum"`
- `response.active == true` (default)
- `response.purchaseable == true` (default)

---

### TC-API-006: Pagination
**Method:** GET  
**Endpoint:** `/api/part/?limit=5&offset=0`  
**Expected Status:** 200  
**Assertions:**
- `response.count` is an integer >= 0
- `response.results` is an array with max 5 items
- `response.next` field exists (null if last page)
- `response.previous` field exists

---

### TC-API-009: Missing Required Field
**Method:** POST  
**Endpoint:** `/api/part/`  
**Body:**
```json
{ "description": "No name provided" }
```
**Expected Status:** 400  
**Assertions:**
- `response.name` array contains error message
- Error message mentions "required" or "blank"

---

### TC-API-010: Duplicate IPN
**Preconditions:** Part with IPN `IPN-TEST-001` exists  
**Method:** POST  
**Endpoint:** `/api/part/`  
**Body:**
```json
{ "name": "New Part", "IPN": "IPN-TEST-001" }
```
**Expected Status:** 400  
**Assertions:**
- Response body contains IPN-related error
- Existing part is unaffected

---

### TC-API-013: Response Schema
**Method:** GET  
**Endpoint:** `/api/part/{pk}/`  
**Expected Status:** 200  
**Required Fields in Response:**
- `pk` (integer)
- `name` (string, non-empty)
- `description` (string or null)
- `IPN` (string or null)
- `active` (boolean)
- `assembly` (boolean)
- `component` (boolean)
- `trackable` (boolean)
- `purchaseable` (boolean)
- `salable` (boolean)
- `virtual` (boolean)
- `is_template` (boolean)
- `category` (integer or null)
- `thumbnail` (string or null)
- `tags` (array)
