# InventTress — Comprehensive UI / Manual Test Cases

> **Application:** InventTress (https://demo.inventree.org)
> **Requirement Source:** QAHub AI Hackathon 2026 — Problem Statement
> **Test Areas:** Core Functional Flows · UI Validation · Error Handling
> **Generated:** 2026-04-14

---

## Summary Table

| TC ID | Area | Summary | Priority |
|-------|------|---------|----------|
| TC-001 | Authentication | Successful login with valid credentials | High |
| TC-002 | Authentication | Login page UI elements and layout | Medium |
| TC-003 | Authentication | Login with invalid password | High |
| TC-004 | Authentication | Login with empty credentials | High |
| TC-005 | Authentication | Logout functionality | High |
| TC-006 | Authentication | Session timeout / unauthenticated redirect | High |
| TC-007 | Authentication | Password field masking | Medium |
| TC-008 | Authentication | Remember me / persistent session | Low |
| TC-009 | Part Creation | Create part with required fields only | High |
| TC-010 | Part Creation | Create part with all optional fields | High |
| TC-011 | Part Creation | Create part with Virtual attribute enabled | Medium |
| TC-012 | Part Creation | Create part with Template attribute enabled | Medium |
| TC-013 | Part Creation | Create part with Assembly attribute enabled | Medium |
| TC-014 | Part Creation | Create part with Component attribute enabled | Medium |
| TC-015 | Part Creation | Create part with Trackable attribute enabled | Medium |
| TC-016 | Part Creation | Create part with Purchaseable attribute enabled | Medium |
| TC-017 | Part Creation | Create part with Salable attribute enabled | Medium |
| TC-018 | Part Creation | Create part assigned to a category | High |
| TC-019 | Part Creation | Create part with Units of Measure (UoM) configured | Medium |
| TC-020 | Part Creation | Create part using CSV import flow | Medium |
| TC-021 | Part Creation | Duplicate IPN rejection | High |
| TC-022 | Part Creation | Name field max-length boundary | Medium |
| TC-023 | Part Creation | Create part with Active = false (Inactive) | Medium |
| TC-024 | Part Detail | Stock tab displays correct stock levels | High |
| TC-025 | Part Detail | BOM tab displays sub-component list | High |
| TC-026 | Part Detail | Allocated tab shows allocated stock | Medium |
| TC-027 | Part Detail | Build Orders tab lists associated builds | Medium |
| TC-028 | Part Detail | Parameters tab — add/edit/delete parameter | High |
| TC-029 | Part Detail | Variants tab — list of part variants | Medium |
| TC-030 | Part Detail | Revisions tab — list of part revisions | Medium |
| TC-031 | Part Detail | Attachments tab — upload and remove attachment | Medium |
| TC-032 | Part Detail | Related Parts tab — link and unlink related part | Low |
| TC-033 | Part Detail | Test Templates tab — create test template | Medium |
| TC-034 | Part Detail | Tab navigation is accessible and functional | Medium |
| TC-035 | Part Categories | Create root-level category | High |
| TC-036 | Part Categories | Create child category under existing category | High |
| TC-037 | Part Categories | Create grandchild (3-level) category hierarchy | Medium |
| TC-038 | Part Categories | Filter parts by category | High |
| TC-039 | Part Categories | View parametric table for category | Medium |
| TC-040 | Part Categories | Edit category name and description | Medium |
| TC-041 | Part Categories | Delete empty category | Medium |
| TC-042 | Part Categories | Delete category with assigned parts (blocked) | High |
| TC-043 | Part Revisions | Create a revision for an existing part | High |
| TC-044 | Part Revisions | Revision code must be unique per part | High |
| TC-045 | Part Revisions | Prevent circular revision references | High |
| TC-046 | Part Revisions | Prevent revision-of-revision creation | High |
| TC-047 | Part Revisions | Only Template parts can have Variants | High |
| TC-048 | Stock Management | Add stock to a part location | High |
| TC-049 | Stock Management | Remove/reduce stock from a location | High |
| TC-050 | Stock Management | Transfer stock between locations | High |
| TC-051 | Stock Management | Perform a stock count / stocktake | Medium |
| TC-052 | Stock Management | Stock location hierarchy creation | Medium |
| TC-053 | Stock Management | View stock history / audit trail | Medium |
| TC-054 | Purchase Orders | Create a new Purchase Order | High |
| TC-055 | Purchase Orders | Add line items to Purchase Order | High |
| TC-056 | Purchase Orders | Issue/Submit Purchase Order | High |
| TC-057 | Purchase Orders | Receive stock against Purchase Order | High |
| TC-058 | Purchase Orders | Cancel a Purchase Order | Medium |
| TC-059 | Purchase Orders | View Purchase Order detail page | Medium |
| TC-060 | BOM Management | Add component to BOM | High |
| TC-061 | BOM Management | Edit BOM line item quantity | High |
| TC-062 | BOM Management | Remove component from BOM | High |
| TC-063 | BOM Management | Validate BOM — check for missing stock | Medium |
| TC-064 | BOM Management | Export BOM to CSV | Low |
| TC-065 | UI Validation | Part Name field — required field validation | High |
| TC-066 | UI Validation | IPN field — format validation | Medium |
| TC-067 | UI Validation | Numeric fields accept only valid numbers | Medium |
| TC-068 | UI Validation | Dropdown/select fields show correct options | Medium |
| TC-069 | UI Validation | Date picker fields accept valid dates only | Low |
| TC-070 | UI Validation | Boolean toggle fields reflect correct state | Medium |
| TC-071 | UI Validation | Search bar — real-time part search | High |
| TC-072 | UI Validation | Pagination controls on parts list | Medium |
| TC-073 | UI Validation | Column sorting on parts list table | Medium |
| TC-074 | UI Validation | Breadcrumb navigation reflects current location | Medium |
| TC-075 | UI Validation | Sidebar/navigation menu items render correctly | Medium |
| TC-076 | UI Validation | Responsive layout on tablet viewport | Low |
| TC-077 | UI Validation | Confirm dialog appears before destructive actions | High |
| TC-078 | UI Validation | Success toast/notification after create action | Medium |
| TC-079 | UI Validation | Success toast/notification after edit action | Medium |
| TC-080 | UI Validation | Success toast/notification after delete action | Medium |
| TC-081 | Error Handling | Required field left empty on part creation | High |
| TC-082 | Error Handling | Duplicate IPN shows inline error message | High |
| TC-083 | Error Handling | Invalid category reference rejected | High |
| TC-084 | Error Handling | Part name exceeds maximum character limit | Medium |
| TC-085 | Error Handling | Unauthenticated access redirects to login | High |
| TC-086 | Error Handling | Invalid URL / 404 page displayed | Medium |
| TC-087 | Error Handling | Network error — graceful degradation message | Medium |
| TC-088 | Error Handling | Delete part with active stock (blocked with error) | High |
| TC-089 | Error Handling | Inactive part cannot be added to Purchase Order | High |
| TC-090 | Error Handling | BOM circular reference detection | High |

---

## Detailed Test Cases

---

### TC-001: Successful Login with Valid Credentials

| Field | Details |
|-------|---------|
| **TC ID** | TC-001 |
| **Area** | Authentication |
| **Summary** | Verify that a registered user can log in with valid username and password |
| **Priority** | High |

**Preconditions:**
- The InventTress application is accessible at `https://demo.inventree.org/web/login`
- A valid user account exists (e.g., username: `admin`, password: `inventree`)

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Open a browser and navigate to `https://demo.inventree.org/web/login` | — |
| 2 | Observe the login page loads without errors | — |
| 3 | Enter a valid username in the Username field | `admin` |
| 4 | Enter the corresponding valid password in the Password field | `inventree` |
| 5 | Click the **Login** / **Submit** button | — |
| 6 | Observe the page that loads after login | — |

**Expected Result:**
- User is successfully authenticated and redirected to the application dashboard/home page
- The URL changes from `/login` to the post-login URL (e.g., `/web/` or `/`)
- User's name or avatar appears in the top navigation bar
- No error message is displayed

---

### TC-002: Login Page UI Elements and Layout

| Field | Details |
|-------|---------|
| **TC ID** | TC-002 |
| **Area** | Authentication |
| **Summary** | Verify all expected UI elements are present and properly rendered on the login page |
| **Priority** | Medium |

**Preconditions:**
- Browser is open and user is NOT logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to `https://demo.inventree.org/web/login` | — |
| 2 | Verify the InventTress/InvenTree logo or application name is visible | — |
| 3 | Verify a **Username** input field is present | — |
| 4 | Verify a **Password** input field is present | — |
| 5 | Verify a **Login** button is present and enabled | — |
| 6 | Verify the page title in the browser tab is correct | — |
| 7 | Verify no console errors appear in browser developer tools | — |

**Expected Result:**
- All listed UI elements render correctly
- The layout is clean with no broken styles or overlapping elements
- Input fields are focusable and accept keyboard input
- The Login button is clickable

---

### TC-003: Login with Invalid Password

| Field | Details |
|-------|---------|
| **TC ID** | TC-003 |
| **Area** | Authentication |
| **Summary** | Verify that login fails and an error message is shown when an incorrect password is provided |
| **Priority** | High |

**Preconditions:**
- User account `admin` exists in the system

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to `https://demo.inventree.org/web/login` | — |
| 2 | Enter a valid username | `admin` |
| 3 | Enter an incorrect password | `wrongpassword123` |
| 4 | Click the **Login** button | — |
| 5 | Observe the response | — |

**Expected Result:**
- User remains on the login page (not redirected)
- An error message is displayed (e.g., "Invalid credentials", "Incorrect username or password")
- The password field is cleared or retains the erroneous input
- No sensitive information (e.g., actual password) is revealed in the error message

---

### TC-004: Login with Empty Credentials

| Field | Details |
|-------|---------|
| **TC ID** | TC-004 |
| **Area** | Authentication |
| **Summary** | Verify that form validation prevents submission when both fields are empty |
| **Priority** | High |

**Preconditions:**
- User is on the login page

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to `https://demo.inventree.org/web/login` | — |
| 2 | Leave the Username field blank | — |
| 3 | Leave the Password field blank | — |
| 4 | Click the **Login** button | — |
| 5 | Observe validation behavior | — |

**Expected Result:**
- Form submission is prevented
- Validation error messages appear on required fields (e.g., "This field is required")
- User remains on the login page

---

### TC-005: Logout Functionality

| Field | Details |
|-------|---------|
| **TC ID** | TC-005 |
| **Area** | Authentication |
| **Summary** | Verify a logged-in user can successfully log out |
| **Priority** | High |

**Preconditions:**
- User is logged in as `admin`

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Log into the application | — |
| 2 | Locate the user profile menu or avatar in the top navigation | — |
| 3 | Click the user menu to expand it | — |
| 4 | Click the **Logout** option | — |
| 5 | Observe the resulting page | — |

**Expected Result:**
- User session is terminated
- User is redirected to the login page
- Pressing the browser Back button does NOT return to an authenticated page (session is truly ended)

---

### TC-006: Session Timeout / Unauthenticated Redirect

| Field | Details |
|-------|---------|
| **TC ID** | TC-006 |
| **Area** | Authentication |
| **Summary** | Verify that accessing a protected URL without a valid session redirects to login |
| **Priority** | High |

**Preconditions:**
- User is NOT logged in (or session has expired)

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Open a new incognito/private browser window | — |
| 2 | Navigate directly to a protected URL, e.g., `https://demo.inventree.org/web/` | — |
| 3 | Observe the behavior | — |

**Expected Result:**
- User is redirected to the login page
- The originally requested URL may be preserved as a `next` parameter (for post-login redirect)
- No protected content is visible before authentication

---

### TC-007: Password Field Masking

| Field | Details |
|-------|---------|
| **TC ID** | TC-007 |
| **Area** | Authentication |
| **Summary** | Verify that the password field masks characters as the user types |
| **Priority** | Medium |

**Preconditions:**
- User is on the login page

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to `https://demo.inventree.org/web/login` | — |
| 2 | Click on the Password input field | — |
| 3 | Type a sample password | `testpassword` |
| 4 | Observe the characters displayed in the field | — |
| 5 | (If applicable) Click the show/hide password toggle icon | — |

**Expected Result:**
- Characters appear as dots (•) or asterisks (*) by default
- If a show/hide toggle exists, clicking it reveals/hides the plain text

---

### TC-008: Persistent Session (Remember Me)

| Field | Details |
|-------|---------|
| **TC ID** | TC-008 |
| **Area** | Authentication |
| **Summary** | Verify that the "Remember Me" checkbox (if present) maintains the session across browser restarts |
| **Priority** | Low |

**Preconditions:**
- "Remember Me" checkbox is visible on the login page

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the login page | — |
| 2 | Enter valid credentials | `admin` / `inventree` |
| 3 | Check the **Remember Me** checkbox | — |
| 4 | Click **Login** | — |
| 5 | Close the browser completely | — |
| 6 | Reopen the browser and navigate to the app URL | — |

**Expected Result:**
- If "Remember Me" was checked, the user should still be logged in
- If the feature is not present, this test case is marked N/A

---

### TC-009: Create Part with Required Fields Only

| Field | Details |
|-------|---------|
| **TC ID** | TC-009 |
| **Area** | Part Creation |
| **Summary** | Verify that a new part can be created by providing only the mandatory fields |
| **Priority** | High |

**Preconditions:**
- User is logged in with sufficient permissions
- At least one category exists in the system

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the Parts section from the main navigation | — |
| 2 | Click the **New Part** or **Create Part** button | — |
| 3 | Verify the Part creation form/modal appears | — |
| 4 | Enter a unique part name in the **Name** field | `Test Part 001` |
| 5 | Leave all optional fields blank | — |
| 6 | Click **Save** or **Create** | — |
| 7 | Observe the result | — |

**Expected Result:**
- Part is created successfully
- Success notification/toast is displayed
- User is redirected to the new part's detail page OR part appears in the parts list
- The part name `Test Part 001` is visible

---

### TC-010: Create Part with All Optional Fields

| Field | Details |
|-------|---------|
| **TC ID** | TC-010 |
| **Area** | Part Creation |
| **Summary** | Verify that all optional fields are accepted and persisted correctly |
| **Priority** | High |

**Preconditions:**
- User is logged in with sufficient permissions
- At least one category exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter a unique part name | `Full Field Part 001` |
| 3 | Enter an Internal Part Number (IPN) | `IPN-001` |
| 4 | Enter a Description | `Full description for testing` |
| 5 | Select a Category | `Electronics` (or any existing category) |
| 6 | Enter a Revision code | `A` |
| 7 | Enter Keywords | `test, sample` |
| 8 | Enter Units of Measure | `pcs` |
| 9 | Enter a Link (URL) | `https://example.com` |
| 10 | Set Minimum Stock level | `10` |
| 11 | Click **Save** | — |
| 12 | Open the created part's detail page | — |
| 13 | Verify each field shows the entered value | — |

**Expected Result:**
- Part is created with all fields saved correctly
- Part detail page reflects all the entered data accurately

---

### TC-011: Create Part with Virtual Attribute Enabled

| Field | Details |
|-------|---------|
| **TC ID** | TC-011 |
| **Area** | Part Creation |
| **Summary** | Verify that a part can be created with the Virtual attribute enabled, and that virtual parts behave accordingly (no stock tracking) |
| **Priority** | Medium |

**Preconditions:**
- User is logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter a part name | `Virtual Part 001` |
| 3 | Toggle the **Virtual** attribute to enabled | — |
| 4 | Click **Save** | — |
| 5 | Open the new part's detail page | — |
| 6 | Navigate to the **Stock** tab | — |

**Expected Result:**
- Part is created with Virtual = true
- Stock tab indicates that this is a virtual part (no physical stock tracked)
- The Virtual badge/indicator is visible on the part detail page

---

### TC-012: Create Part with Template Attribute Enabled

| Field | Details |
|-------|---------|
| **TC ID** | TC-012 |
| **Area** | Part Creation |
| **Summary** | Verify that a part with the Template attribute enabled can be created and later used as a parent for variants |
| **Priority** | Medium |

**Preconditions:**
- User is logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter part name | `Template Part 001` |
| 3 | Enable the **Is Template** toggle | — |
| 4 | Click **Save** | — |
| 5 | Open the created part's detail page | — |
| 6 | Verify the **Variants** tab is present and accessible | — |

**Expected Result:**
- Part is created with Template = true
- Variants tab is visible and active
- Part is marked as a Template in the UI

---

### TC-013: Create Part with Assembly Attribute Enabled

| Field | Details |
|-------|---------|
| **TC ID** | TC-013 |
| **Area** | Part Creation |
| **Summary** | Verify that a part with Assembly=true shows the BOM tab and can have components added |
| **Priority** | Medium |

**Preconditions:**
- User is logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter part name | `Assembly Part 001` |
| 3 | Enable the **Assembly** toggle | — |
| 4 | Click **Save** | — |
| 5 | Open the part detail page | — |
| 6 | Navigate to the **BOM** tab | — |

**Expected Result:**
- Part is created with Assembly = true
- BOM tab is present and accessible
- The BOM tab allows adding sub-components

---

### TC-014: Create Part with Component Attribute Enabled

| Field | Details |
|-------|---------|
| **TC ID** | TC-014 |
| **Area** | Part Creation |
| **Summary** | Verify a part with Component=true can be added to another part's BOM |
| **Priority** | Medium |

**Preconditions:**
- User is logged in; an Assembly part exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter part name | `Component Part 001` |
| 3 | Enable the **Component** toggle | — |
| 4 | Click **Save** | — |
| 5 | Navigate to an existing Assembly part | — |
| 6 | Go to **BOM** tab → Add component | — |
| 7 | Search for and select `Component Part 001` | — |

**Expected Result:**
- Component part is created successfully
- The component part can be found and added to an Assembly BOM
- BOM entry is saved and listed

---

### TC-015: Create Part with Trackable Attribute Enabled

| Field | Details |
|-------|---------|
| **TC ID** | TC-015 |
| **Area** | Part Creation |
| **Summary** | Verify that Trackable parts support serial number tracking |
| **Priority** | Medium |

**Preconditions:**
- User is logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter part name | `Trackable Part 001` |
| 3 | Enable the **Trackable** toggle | — |
| 4 | Click **Save** | — |
| 5 | Open the part detail page → **Stock** tab | — |
| 6 | Attempt to add a stock item | — |
| 7 | Observe whether serial number field is present | — |

**Expected Result:**
- Part is created with Trackable = true
- When adding stock, the serial number field is required or displayed
- Stock entries are tracked individually by serial number

---

### TC-016: Create Part with Purchaseable Attribute Enabled

| Field | Details |
|-------|---------|
| **TC ID** | TC-016 |
| **Area** | Part Creation |
| **Summary** | Verify Purchaseable parts can be added to Purchase Orders |
| **Priority** | Medium |

**Preconditions:**
- User is logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter part name | `Purchaseable Part 001` |
| 3 | Enable the **Purchaseable** toggle | — |
| 4 | Click **Save** | — |
| 5 | Navigate to Purchase Orders → New PO | — |
| 6 | Attempt to add `Purchaseable Part 001` as a line item | — |

**Expected Result:**
- Part is created with Purchaseable = true
- Part appears in search results when adding line items to a Purchase Order

---

### TC-017: Create Part with Salable Attribute Enabled

| Field | Details |
|-------|---------|
| **TC ID** | TC-017 |
| **Area** | Part Creation |
| **Summary** | Verify Salable parts can be added to Sales Orders |
| **Priority** | Medium |

**Preconditions:**
- User is logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter part name | `Salable Part 001` |
| 3 | Enable the **Salable** toggle | — |
| 4 | Click **Save** | — |
| 5 | Navigate to Sales Orders → New SO | — |
| 6 | Attempt to add `Salable Part 001` as a line item | — |

**Expected Result:**
- Part is created with Salable = true
- Part appears as an option in Sales Order line item search

---

### TC-018: Create Part Assigned to a Category

| Field | Details |
|-------|---------|
| **TC ID** | TC-018 |
| **Area** | Part Creation |
| **Summary** | Verify that a part can be assigned to an existing category during creation |
| **Priority** | High |

**Preconditions:**
- At least one category (e.g., `Electronics`) exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter part name | `Categorized Part 001` |
| 3 | Click the **Category** dropdown or search field | — |
| 4 | Select an existing category | `Electronics` |
| 5 | Click **Save** | — |
| 6 | Open the created part's detail page | — |
| 7 | Verify the Category field shows the selected category | — |

**Expected Result:**
- Part is created and associated with the selected category
- Part appears when filtering the parts list by that category

---

### TC-019: Create Part with Units of Measure (UoM)

| Field | Details |
|-------|---------|
| **TC ID** | TC-019 |
| **Area** | Part Creation |
| **Summary** | Verify that the Units of Measure field accepts valid unit strings and is persisted |
| **Priority** | Medium |

**Preconditions:**
- User is logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter part name | `UoM Part 001` |
| 3 | Enter a value in the **Units** field | `kg` |
| 4 | Click **Save** | — |
| 5 | Open the part detail page | — |
| 6 | Verify the Units field shows `kg` | — |

**Expected Result:**
- Part is created with the specified units
- Units value is visible on the detail page

---

### TC-020: Create Part via CSV Import

| Field | Details |
|-------|---------|
| **TC ID** | TC-020 |
| **Area** | Part Creation |
| **Summary** | Verify that multiple parts can be imported from a CSV file |
| **Priority** | Medium |

**Preconditions:**
- User is logged in with import permissions
- A valid CSV file with part data is prepared

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts list page | — |
| 2 | Locate and click the **Import** button | — |
| 3 | Select/upload the prepared CSV file | `parts_import.csv` (columns: name, description, IPN) |
| 4 | Map CSV columns to system fields if prompted | — |
| 5 | Click **Import** / **Confirm** | — |
| 6 | Observe the import results | — |
| 7 | Verify imported parts appear in the parts list | — |

**Expected Result:**
- CSV is accepted and parsed without errors
- Parts are created as per the CSV data
- A success summary shows the number of records imported
- Imported parts appear in the parts list

---

### TC-021: Duplicate IPN Rejected on Part Creation

| Field | Details |
|-------|---------|
| **TC ID** | TC-021 |
| **Area** | Part Creation |
| **Summary** | Verify that the system rejects a new part creation when an IPN already in use is entered |
| **Priority** | High |

**Preconditions:**
- A part with IPN `IPN-DUPE-001` already exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter a unique part name | `Duplicate IPN Test` |
| 3 | Enter an already-used IPN | `IPN-DUPE-001` |
| 4 | Click **Save** | — |
| 5 | Observe the validation response | — |

**Expected Result:**
- Part creation is blocked
- An error message is displayed indicating that the IPN is already in use
- No duplicate part is created

---

### TC-022: Part Name Max-Length Boundary

| Field | Details |
|-------|---------|
| **TC ID** | TC-022 |
| **Area** | Part Creation |
| **Summary** | Verify that the Part Name field enforces the maximum character length |
| **Priority** | Medium |

**Preconditions:**
- User is logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter a part name exceeding the max limit (e.g., 300 characters) | `AAAA...` (300 chars) |
| 3 | Click **Save** | — |
| 4 | Observe the result | — |
| 5 | Repeat with exactly the maximum allowed characters (e.g., 100 or 255) | String of exactly max length |
| 6 | Click **Save** | — |

**Expected Result:**
- Exceeding max length: error message displayed or field truncates input
- At max length: part is created successfully
- One character over max length: clear error message shown

---

### TC-023: Create Part as Inactive

| Field | Details |
|-------|---------|
| **TC ID** | TC-023 |
| **Area** | Part Creation |
| **Summary** | Verify that a part can be created with Active = false and that inactive parts have restricted operations |
| **Priority** | Medium |

**Preconditions:**
- User is logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → **New Part** | — |
| 2 | Enter part name | `Inactive Part 001` |
| 3 | Toggle the **Active** switch to Off/Inactive | — |
| 4 | Click **Save** | — |
| 5 | Navigate to the part detail page | — |
| 6 | Observe any visual indicators of the inactive status | — |

**Expected Result:**
- Part is created with Active = false
- Inactive indicator (badge, label, greyed-out style) is visible
- Inactive part is excluded from normal parts search by default (unless "Show Inactive" filter is applied)

---

### TC-024: Stock Tab Displays Correct Stock Levels

| Field | Details |
|-------|---------|
| **TC ID** | TC-024 |
| **Area** | Part Detail |
| **Summary** | Verify the Stock tab on a part detail page shows accurate stock quantities and location information |
| **Priority** | High |

**Preconditions:**
- A part with known stock exists (e.g., 50 units in `Warehouse A`)

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to a part that has stock in a known location | — |
| 2 | Click on the **Stock** tab on the part detail page | — |
| 3 | Verify the total stock quantity displayed | — |
| 4 | Verify the stock location(s) listed | `Warehouse A` |
| 5 | Verify quantities match what was previously set | `50` |

**Expected Result:**
- Stock tab loads without errors
- Total quantity matches the known stock value
- Stock items listed by location with correct quantities

---

### TC-025: BOM Tab Displays Sub-Component List

| Field | Details |
|-------|---------|
| **TC ID** | TC-025 |
| **Area** | Part Detail |
| **Summary** | Verify the BOM tab correctly lists all sub-components for an Assembly part |
| **Priority** | High |

**Preconditions:**
- An Assembly part with at least 2 BOM items exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to an Assembly part's detail page | — |
| 2 | Click on the **BOM** tab | — |
| 3 | Verify all BOM line items are listed | — |
| 4 | Verify each line item shows: component name, quantity, reference, and sub-assembly flag | — |
| 5 | Verify the total BOM cost (if applicable) is shown | — |

**Expected Result:**
- BOM tab loads and displays all components
- Each row shows correct part name, quantity, and any references
- BOM is complete with no missing entries

---

### TC-026: Allocated Tab Shows Allocated Stock

| Field | Details |
|-------|---------|
| **TC ID** | TC-026 |
| **Area** | Part Detail |
| **Summary** | Verify the Allocated tab shows stock currently allocated to build or sales orders |
| **Priority** | Medium |

**Preconditions:**
- A part with stock allocated to a build or sales order exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the part detail page | — |
| 2 | Click the **Allocated** tab | — |
| 3 | Verify any allocations are listed with order reference and quantity | — |

**Expected Result:**
- Allocated tab shows all active allocations
- Allocation details (order number, allocated qty) are accurate

---

### TC-027: Build Orders Tab Lists Associated Builds

| Field | Details |
|-------|---------|
| **TC ID** | TC-027 |
| **Area** | Part Detail |
| **Summary** | Verify the Build Orders tab lists all build orders associated with the part |
| **Priority** | Medium |

**Preconditions:**
- An Assembly part with at least one Build Order exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the Assembly part's detail page | — |
| 2 | Click the **Build Orders** tab | — |
| 3 | Verify build orders are listed with reference, status, and quantity | — |

**Expected Result:**
- Build Orders tab lists all associated build orders
- Build order status and quantities are correct

---

### TC-028: Parameters Tab — Add, Edit, and Delete Parameter

| Field | Details |
|-------|---------|
| **TC ID** | TC-028 |
| **Area** | Part Detail |
| **Summary** | Verify that part parameters can be added, edited, and deleted from the Parameters tab |
| **Priority** | High |

**Preconditions:**
- User is logged in; a part detail page is open; parameter templates exist

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to a part's detail page | — |
| 2 | Click the **Parameters** tab | — |
| 3 | Click **Add Parameter** | — |
| 4 | Select a parameter template | `Resistance` |
| 5 | Enter a value | `100 Ohm` |
| 6 | Click **Save** | — |
| 7 | Verify the parameter appears in the list | — |
| 8 | Click **Edit** on the parameter | — |
| 9 | Change the value | `200 Ohm` |
| 10 | Click **Save** | — |
| 11 | Verify the updated value | — |
| 12 | Click **Delete** on the parameter | — |
| 13 | Confirm the deletion | — |
| 14 | Verify the parameter is removed | — |

**Expected Result:**
- Parameter is successfully added, edited, and deleted
- Each action produces appropriate success feedback
- Table reflects the current state after each operation

---

### TC-029: Variants Tab — List of Part Variants

| Field | Details |
|-------|---------|
| **TC ID** | TC-029 |
| **Area** | Part Detail |
| **Summary** | Verify the Variants tab lists all variants for a Template part |
| **Priority** | Medium |

**Preconditions:**
- A Template part with at least one variant exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the Template part's detail page | — |
| 2 | Click the **Variants** tab | — |
| 3 | Verify variants are listed | — |
| 4 | Verify each variant shows: name, IPN, active status | — |

**Expected Result:**
- Variants tab is available (only for Template parts)
- All variants are listed with correct details

---

### TC-030: Revisions Tab — List of Part Revisions

| Field | Details |
|-------|---------|
| **TC ID** | TC-030 |
| **Area** | Part Detail |
| **Summary** | Verify the Revisions tab lists revision history for a part |
| **Priority** | Medium |

**Preconditions:**
- A part with at least one revision exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the part's detail page | — |
| 2 | Click the **Revisions** tab | — |
| 3 | Verify revisions are listed with revision code and creation date | — |

**Expected Result:**
- Revisions tab is accessible
- All revisions are listed chronologically with codes and dates

---

### TC-031: Attachments Tab — Upload and Remove Attachment

| Field | Details |
|-------|---------|
| **TC ID** | TC-031 |
| **Area** | Part Detail |
| **Summary** | Verify that files can be uploaded and removed in the Attachments tab |
| **Priority** | Medium |

**Preconditions:**
- User is logged in; a test PDF file is available for upload

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to a part's detail page | — |
| 2 | Click the **Attachments** tab | — |
| 3 | Click **Upload Attachment** or the upload icon | — |
| 4 | Select a file to upload | `test-doc.pdf` |
| 5 | Add a comment (optional) | `Test attachment` |
| 6 | Click **Upload** | — |
| 7 | Verify the file appears in the attachments list | — |
| 8 | Click **Delete** on the attachment | — |
| 9 | Confirm deletion | — |
| 10 | Verify the file is removed from the list | — |

**Expected Result:**
- File is uploaded and appears in the list with filename and upload date
- File can be deleted; list is updated accordingly

---

### TC-032: Related Parts Tab — Link and Unlink Related Part

| Field | Details |
|-------|---------|
| **TC ID** | TC-032 |
| **Area** | Part Detail |
| **Summary** | Verify that parts can be linked as related parts and the relationship can be removed |
| **Priority** | Low |

**Preconditions:**
- At least two parts exist in the system

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Part A's detail page | — |
| 2 | Click the **Related Parts** tab | — |
| 3 | Click **Add Related Part** | — |
| 4 | Search for and select Part B | `Part B name` |
| 5 | Click **Save** | — |
| 6 | Verify Part B appears in the related parts list | — |
| 7 | Click **Remove** on the relationship | — |
| 8 | Confirm removal | — |
| 9 | Verify the list is empty or Part B is gone | — |

**Expected Result:**
- Related part relationship is created and visible
- Relationship can be removed cleanly

---

### TC-033: Test Templates Tab — Create a Test Template

| Field | Details |
|-------|---------|
| **TC ID** | TC-033 |
| **Area** | Part Detail |
| **Summary** | Verify that test templates can be created for a Trackable part |
| **Priority** | Medium |

**Preconditions:**
- A Trackable part exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to a Trackable part's detail page | — |
| 2 | Click the **Test Templates** tab | — |
| 3 | Click **Add Test Template** | — |
| 4 | Enter test name | `Resistance Check` |
| 5 | Select test type (Pass/Fail or Measurement) | `Pass/Fail` |
| 6 | Toggle **Required** if applicable | — |
| 7 | Click **Save** | — |
| 8 | Verify template appears in the list | — |

**Expected Result:**
- Test template is created and listed in the Test Templates tab
- Template details (name, type, required flag) are correct

---

### TC-034: Tab Navigation is Accessible and Functional

| Field | Details |
|-------|---------|
| **TC ID** | TC-034 |
| **Area** | Part Detail |
| **Summary** | Verify that all tabs on the part detail page are clickable, accessible, and load their content without errors |
| **Priority** | Medium |

**Preconditions:**
- A fully configured part (Assembly + Trackable + Template) exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the part detail page | — |
| 2 | Click **Stock** tab — verify content loads | — |
| 3 | Click **BOM** tab — verify content loads | — |
| 4 | Click **Build Orders** tab — verify content loads | — |
| 5 | Click **Parameters** tab — verify content loads | — |
| 6 | Click **Variants** tab — verify content loads | — |
| 7 | Click **Revisions** tab — verify content loads | — |
| 8 | Click **Attachments** tab — verify content loads | — |
| 9 | Click **Related Parts** tab — verify content loads | — |
| 10 | Click **Test Templates** tab — verify content loads | — |
| 11 | Check for any JavaScript console errors after each tab click | — |

**Expected Result:**
- All tabs are clickable and load their respective content
- No console errors occur during tab navigation
- Active tab is visually highlighted/underlined

---

### TC-035: Create Root-Level Category

| Field | Details |
|-------|---------|
| **TC ID** | TC-035 |
| **Area** | Part Categories |
| **Summary** | Verify that a root-level part category can be created |
| **Priority** | High |

**Preconditions:**
- User is logged in with category management permissions

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the Part Categories section | — |
| 2 | Click **New Category** or **Add Category** | — |
| 3 | Enter a category name | `Root Category 001` |
| 4 | Leave the Parent field empty (root level) | — |
| 5 | Enter an optional description | `Top-level test category` |
| 6 | Click **Save** | — |
| 7 | Verify the category appears in the categories list at the root level | — |

**Expected Result:**
- Root category is created successfully
- Category appears at the top level of the category hierarchy without a parent
- Success notification is shown

---

### TC-036: Create Child Category Under Existing Category

| Field | Details |
|-------|---------|
| **TC ID** | TC-036 |
| **Area** | Part Categories |
| **Summary** | Verify that a child category can be created under an existing parent category |
| **Priority** | High |

**Preconditions:**
- A root-level category `Root Category 001` exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Part Categories | — |
| 2 | Click **New Category** | — |
| 3 | Enter category name | `Child Category 001` |
| 4 | Select parent category | `Root Category 001` |
| 5 | Click **Save** | — |
| 6 | Verify the child appears under the parent in the hierarchy | — |

**Expected Result:**
- Child category is created under `Root Category 001`
- Hierarchy tree displays the parent-child relationship correctly

---

### TC-037: Create Grandchild (3-Level) Category Hierarchy

| Field | Details |
|-------|---------|
| **TC ID** | TC-037 |
| **Area** | Part Categories |
| **Summary** | Verify that a 3-level category hierarchy (root → child → grandchild) can be created and navigated |
| **Priority** | Medium |

**Preconditions:**
- Root and Child categories exist from TC-035 and TC-036

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Part Categories | — |
| 2 | Click **New Category** | — |
| 3 | Enter name | `Grandchild Category 001` |
| 4 | Select parent | `Child Category 001` |
| 5 | Click **Save** | — |
| 6 | Verify the full hierarchy is displayed correctly | — |
| 7 | Navigate into the grandchild category and verify breadcrumb | `Root Category 001 > Child Category 001 > Grandchild Category 001` |

**Expected Result:**
- Grandchild category created under child category
- Full 3-level hierarchy is visible in the category tree
- Breadcrumb navigation reflects the correct path

---

### TC-038: Filter Parts by Category

| Field | Details |
|-------|---------|
| **TC ID** | TC-038 |
| **Area** | Part Categories |
| **Summary** | Verify that clicking a category filters the parts list to show only parts in that category |
| **Priority** | High |

**Preconditions:**
- Category `Electronics` exists with 3 parts assigned; other parts belong to other categories

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts list | — |
| 2 | In the category tree, click on `Electronics` | — |
| 3 | Observe the parts list | — |
| 4 | Verify only parts belonging to `Electronics` are shown | — |
| 5 | Verify the count matches the known number of parts in that category | `3 parts` |

**Expected Result:**
- Parts list is filtered to show only parts in the selected category
- Parts from other categories are hidden
- Category count indicator (if present) shows the correct number

---

### TC-039: View Parametric Table for Category

| Field | Details |
|-------|---------|
| **TC ID** | TC-039 |
| **Area** | Part Categories |
| **Summary** | Verify that a parametric table view is available for a category with parameter templates |
| **Priority** | Medium |

**Preconditions:**
- A category `Resistors` exists with parameter templates (e.g., Resistance, Power Rating)
- Parts in this category have parameter values set

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Part Categories | — |
| 2 | Select the `Resistors` category | — |
| 3 | Switch to **Parametric Table** or **Table** view | — |
| 4 | Verify parameters appear as columns | `Resistance`, `Power Rating` |
| 5 | Verify parts appear as rows with parameter values filled | — |

**Expected Result:**
- Parametric table renders with parameters as columns and parts as rows
- Parameter values are correctly displayed
- Empty parameter values show a dash or blank

---

### TC-040: Edit Category Name and Description

| Field | Details |
|-------|---------|
| **TC ID** | TC-040 |
| **Area** | Part Categories |
| **Summary** | Verify that a category's name and description can be edited |
| **Priority** | Medium |

**Preconditions:**
- An existing category `Root Category 001` exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Part Categories | — |
| 2 | Select `Root Category 001` | — |
| 3 | Click the **Edit** button/icon | — |
| 4 | Change the name | `Root Category Edited` |
| 5 | Change the description | `Updated description` |
| 6 | Click **Save** | — |
| 7 | Verify the updated name appears in the list | — |

**Expected Result:**
- Category name and description are updated
- Updated values are immediately reflected in the UI
- Success notification is shown

---

### TC-041: Delete an Empty Category

| Field | Details |
|-------|---------|
| **TC ID** | TC-041 |
| **Area** | Part Categories |
| **Summary** | Verify that an empty category (no parts assigned) can be deleted |
| **Priority** | Medium |

**Preconditions:**
- An empty category `Empty Category 001` exists (no parts assigned, no sub-categories)

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Part Categories | — |
| 2 | Select `Empty Category 001` | — |
| 3 | Click the **Delete** button | — |
| 4 | Confirm the deletion dialog | — |
| 5 | Verify the category is removed from the list | — |

**Expected Result:**
- Category is deleted successfully
- It no longer appears in the category tree or list
- Success notification is displayed

---

### TC-042: Delete Category with Assigned Parts (Blocked)

| Field | Details |
|-------|---------|
| **TC ID** | TC-042 |
| **Area** | Part Categories |
| **Summary** | Verify that deleting a category with parts assigned is blocked or requires reassignment |
| **Priority** | High |

**Preconditions:**
- Category `In-Use Category` has at least one part assigned

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Part Categories | — |
| 2 | Select `In-Use Category` | — |
| 3 | Click the **Delete** button | — |
| 4 | Observe the response | — |

**Expected Result:**
- Deletion is blocked OR a warning is shown that parts are still assigned
- If blocked: error message explains parts must be reassigned first
- Category is NOT deleted

---

### TC-043: Create a Revision for an Existing Part

| Field | Details |
|-------|---------|
| **TC ID** | TC-043 |
| **Area** | Part Revisions |
| **Summary** | Verify that a revision can be created for an existing part |
| **Priority** | High |

**Preconditions:**
- A part `Revisable Part 001` exists without any revisions

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the part's detail page | — |
| 2 | Navigate to the **Revisions** tab | — |
| 3 | Click **New Revision** or **Create Revision** | — |
| 4 | Enter a revision code | `B` |
| 5 | Add a revision note (optional) | `Initial revision B` |
| 6 | Click **Save** | — |
| 7 | Verify revision `B` appears in the Revisions tab | — |

**Expected Result:**
- Revision is created and listed in the Revisions tab
- Revision code `B` is unique and correctly displayed

---

### TC-044: Revision Code Must Be Unique Per Part

| Field | Details |
|-------|---------|
| **TC ID** | TC-044 |
| **Area** | Part Revisions |
| **Summary** | Verify that duplicate revision codes for the same part are rejected |
| **Priority** | High |

**Preconditions:**
- Part `Revisable Part 001` already has revision `B`

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to `Revisable Part 001` detail page → Revisions tab | — |
| 2 | Click **New Revision** | — |
| 3 | Enter the same revision code as an existing one | `B` |
| 4 | Click **Save** | — |
| 5 | Observe the validation response | — |

**Expected Result:**
- Revision creation is rejected
- Error message shown: "Revision code must be unique" or similar
- No duplicate revision is created

---

### TC-045: Prevent Circular Revision References

| Field | Details |
|-------|---------|
| **TC ID** | TC-045 |
| **Area** | Part Revisions |
| **Summary** | Verify the system prevents circular revision references (Part A is revision of Part B, and Part B is revision of Part A) |
| **Priority** | High |

**Preconditions:**
- Part A and Part B exist
- Part B is set as a revision of Part A

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Part A's detail page | — |
| 2 | Attempt to set Part A as a revision of Part B | — |
| 3 | Observe the validation response | — |

**Expected Result:**
- Circular reference is detected and rejected
- Error message explains that a circular revision reference is not allowed
- Part A is NOT set as a revision of Part B

---

### TC-046: Prevent Revision-of-Revision Creation

| Field | Details |
|-------|---------|
| **TC ID** | TC-046 |
| **Area** | Part Revisions |
| **Summary** | Verify that creating a revision of a part that is itself a revision (chaining) is prevented |
| **Priority** | High |

**Preconditions:**
- Part A is the original; Part B is revision of Part A

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Part B (which is already a revision of Part A) | — |
| 2 | Attempt to create a revision of Part B | — |
| 3 | Observe the response | — |

**Expected Result:**
- System blocks creation of a revision of a revision
- Error message: "Cannot create a revision of a part that is already a revision"

---

### TC-047: Only Template Parts Can Have Variants

| Field | Details |
|-------|---------|
| **TC ID** | TC-047 |
| **Area** | Part Revisions |
| **Summary** | Verify that only parts with the Template attribute enabled can have variants, and non-template parts do not show the Variants tab |
| **Priority** | High |

**Preconditions:**
- A standard (non-template) part and a Template part both exist

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the standard (non-template) part's detail page | — |
| 2 | Verify no **Variants** tab is present | — |
| 3 | Attempt to set a part as a variant of this non-template part | — |
| 4 | Observe the validation response | — |

**Expected Result:**
- Variants tab is absent on non-template parts
- Assigning a variant to a non-template part is blocked with a descriptive error

---

### TC-048: Add Stock to a Part Location

| Field | Details |
|-------|---------|
| **TC ID** | TC-048 |
| **Area** | Stock Management |
| **Summary** | Verify that stock can be added to a part at a specific location |
| **Priority** | High |

**Preconditions:**
- A part exists; a stock location `Warehouse A` exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the part's detail page → **Stock** tab | — |
| 2 | Click **Add Stock** | — |
| 3 | Enter quantity | `100` |
| 4 | Select location | `Warehouse A` |
| 5 | Click **Confirm** | — |
| 6 | Verify new stock item appears in the list | — |

**Expected Result:**
- Stock item of 100 units is added at `Warehouse A`
- Part total stock updates to reflect the addition
- Stock history log records the addition

---

### TC-049: Remove/Reduce Stock from a Location

| Field | Details |
|-------|---------|
| **TC ID** | TC-049 |
| **Area** | Stock Management |
| **Summary** | Verify that stock quantity can be reduced at a specific location |
| **Priority** | High |

**Preconditions:**
- A stock item of 100 units exists at `Warehouse A`

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the stock item in the part's Stock tab | — |
| 2 | Click **Remove Stock** or the adjustment action | — |
| 3 | Enter the quantity to remove | `30` |
| 4 | Optionally add a note | `Used in assembly` |
| 5 | Click **Confirm** | — |
| 6 | Verify remaining stock is 70 units | — |

**Expected Result:**
- Stock is reduced to 70 units
- Total part stock count updates accordingly
- Stock history shows removal event

---

### TC-050: Transfer Stock Between Locations

| Field | Details |
|-------|---------|
| **TC ID** | TC-050 |
| **Area** | Stock Management |
| **Summary** | Verify that stock can be transferred from one location to another |
| **Priority** | High |

**Preconditions:**
- Stock at `Warehouse A` (50 units); `Warehouse B` exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the stock item | — |
| 2 | Click **Transfer Stock** | — |
| 3 | Enter quantity to transfer | `20` |
| 4 | Select destination location | `Warehouse B` |
| 5 | Click **Confirm** | — |
| 6 | Verify `Warehouse A` now shows 30 units | — |
| 7 | Verify `Warehouse B` now shows 20 units | — |

**Expected Result:**
- Stock is transferred; source location decreases, destination increases
- Transfer is recorded in stock history

---

### TC-051: Perform a Stock Count / Stocktake

| Field | Details |
|-------|---------|
| **TC ID** | TC-051 |
| **Area** | Stock Management |
| **Summary** | Verify that stock count (stocktake) can be performed and corrects the recorded quantity |
| **Priority** | Medium |

**Preconditions:**
- A stock item exists at a location

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the stock item | — |
| 2 | Click **Count Stock** | — |
| 3 | Enter the actual physical count | `45` (different from current recorded qty) |
| 4 | Add a note | `Stocktake April 2026` |
| 5 | Click **Confirm** | — |
| 6 | Verify the quantity is updated to the new count | — |

**Expected Result:**
- Stock quantity is updated to the counted value
- Discrepancy is recorded in stock history/audit trail
- Stocktake event is timestamped

---

### TC-052: Stock Location Hierarchy Creation

| Field | Details |
|-------|---------|
| **TC ID** | TC-052 |
| **Area** | Stock Management |
| **Summary** | Verify that stock locations can be organized in a hierarchical structure |
| **Priority** | Medium |

**Preconditions:**
- User has permissions to manage stock locations

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Stock Locations | — |
| 2 | Create a top-level location | `Warehouse A` |
| 3 | Create a sub-location under it | `Shelf 1` (parent: Warehouse A) |
| 4 | Create a further sub-location | `Bin 1A` (parent: Shelf 1) |
| 5 | Verify the hierarchy is displayed | — |

**Expected Result:**
- Location hierarchy `Warehouse A > Shelf 1 > Bin 1A` is created and visible
- Locations are selectable when adding/transferring stock

---

### TC-053: View Stock History / Audit Trail

| Field | Details |
|-------|---------|
| **TC ID** | TC-053 |
| **Area** | Stock Management |
| **Summary** | Verify that all stock operations are recorded in a viewable history/audit trail |
| **Priority** | Medium |

**Preconditions:**
- Stock operations (add, remove, transfer) have been performed on a stock item

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the stock item | — |
| 2 | Click on **History** or **Tracking** | — |
| 3 | Verify each operation is listed with timestamp, type, quantity, and user | — |

**Expected Result:**
- All stock events are visible in chronological order
- Each record shows: date/time, operation type, quantity changed, and user who performed it

---

### TC-054: Create a New Purchase Order

| Field | Details |
|-------|---------|
| **TC ID** | TC-054 |
| **Area** | Purchase Orders |
| **Summary** | Verify that a new Purchase Order can be created and assigned to a supplier |
| **Priority** | High |

**Preconditions:**
- At least one supplier exists in the system

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Purchase Orders | — |
| 2 | Click **New Purchase Order** | — |
| 3 | Select a supplier | `Acme Supplies` |
| 4 | Enter a reference | `PO-TEST-001` |
| 5 | Set a target date | `2026-05-01` |
| 6 | Click **Save** | — |
| 7 | Verify PO appears in the list with status `Pending` | — |

**Expected Result:**
- Purchase Order is created with status `Pending`
- PO reference and supplier are correctly shown
- Success notification is displayed

---

### TC-055: Add Line Items to Purchase Order

| Field | Details |
|-------|---------|
| **TC ID** | TC-055 |
| **Area** | Purchase Orders |
| **Summary** | Verify that parts can be added as line items to an existing Purchase Order |
| **Priority** | High |

**Preconditions:**
- A Purchase Order `PO-TEST-001` exists in Pending status
- A Purchaseable part exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Open PO `PO-TEST-001` | — |
| 2 | Click **Add Line Item** | — |
| 3 | Search for and select the part | `Purchaseable Part 001` |
| 4 | Enter quantity | `50` |
| 5 | Enter unit price | `2.50` |
| 6 | Click **Save** | — |
| 7 | Verify line item appears in the PO | — |

**Expected Result:**
- Line item is added with correct part, quantity, and price
- PO total cost updates accordingly

---

### TC-056: Issue / Submit a Purchase Order

| Field | Details |
|-------|---------|
| **TC ID** | TC-056 |
| **Area** | Purchase Orders |
| **Summary** | Verify that a Purchase Order can be submitted/issued to transition from Pending to Placed status |
| **Priority** | High |

**Preconditions:**
- PO `PO-TEST-001` has at least one line item

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Open PO `PO-TEST-001` | — |
| 2 | Click **Issue Order** or **Place Order** | — |
| 3 | Confirm the action | — |
| 4 | Verify the PO status changes to `Placed` or `Ordered` | — |

**Expected Result:**
- PO status transitions from `Pending` to `Placed`
- Issue date is recorded
- The PO can no longer be easily edited (read-only in some fields)

---

### TC-057: Receive Stock Against a Purchase Order

| Field | Details |
|-------|---------|
| **TC ID** | TC-057 |
| **Area** | Purchase Orders |
| **Summary** | Verify that stock can be received against PO line items, which adds stock to a location |
| **Priority** | High |

**Preconditions:**
- A Placed PO `PO-TEST-001` with line items exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Open PO `PO-TEST-001` | — |
| 2 | Click **Receive Items** | — |
| 3 | Enter quantity received | `50` |
| 4 | Select a destination stock location | `Warehouse A` |
| 5 | Click **Confirm** | — |
| 6 | Navigate to the part's Stock tab | — |
| 7 | Verify 50 units have been added at `Warehouse A` | — |

**Expected Result:**
- Stock is received and added to the selected location
- PO line item shows received quantity updated
- If all items received, PO status transitions to `Complete`

---

### TC-058: Cancel a Purchase Order

| Field | Details |
|-------|---------|
| **TC ID** | TC-058 |
| **Area** | Purchase Orders |
| **Summary** | Verify that a Purchase Order can be cancelled |
| **Priority** | Medium |

**Preconditions:**
- A Pending PO exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Open the Pending PO | — |
| 2 | Click **Cancel Order** | — |
| 3 | Confirm the cancellation | — |
| 4 | Verify PO status changes to `Cancelled` | — |

**Expected Result:**
- PO status is set to `Cancelled`
- Cancelled PO appears in the list with `Cancelled` status label
- No stock is added or removed as a result

---

### TC-059: View Purchase Order Detail Page

| Field | Details |
|-------|---------|
| **TC ID** | TC-059 |
| **Area** | Purchase Orders |
| **Summary** | Verify that the PO detail page shows all relevant information accurately |
| **Priority** | Medium |

**Preconditions:**
- A PO with line items, a supplier, and status exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Purchase Orders list | — |
| 2 | Click on a PO to open the detail page | — |
| 3 | Verify supplier name is shown | — |
| 4 | Verify PO reference is shown | — |
| 5 | Verify status, dates, and total cost are shown | — |
| 6 | Verify line items table with correct columns | Part, Quantity, Price |

**Expected Result:**
- All PO details are accurately displayed
- Line items table shows correct data
- Page loads without errors

---

### TC-060: Add Component to BOM

| Field | Details |
|-------|---------|
| **TC ID** | TC-060 |
| **Area** | BOM Management |
| **Summary** | Verify that a component can be added to a part's Bill of Materials |
| **Priority** | High |

**Preconditions:**
- An Assembly part and a Component part both exist

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the Assembly part's detail page → **BOM** tab | — |
| 2 | Click **Add BOM Item** | — |
| 3 | Search for and select the component | `Component Part 001` |
| 4 | Enter the required quantity | `5` |
| 5 | Click **Save** | — |
| 6 | Verify the BOM entry appears | — |

**Expected Result:**
- BOM line item with `Component Part 001` at quantity 5 is created
- BOM table is updated

---

### TC-061: Edit BOM Line Item Quantity

| Field | Details |
|-------|---------|
| **TC ID** | TC-061 |
| **Area** | BOM Management |
| **Summary** | Verify that the quantity of a BOM line item can be edited |
| **Priority** | High |

**Preconditions:**
- A BOM entry for `Component Part 001` at quantity 5 exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the Assembly part → BOM tab | — |
| 2 | Click **Edit** on the BOM entry | — |
| 3 | Change the quantity | `10` |
| 4 | Click **Save** | — |
| 5 | Verify the quantity now shows `10` | — |

**Expected Result:**
- BOM line item quantity is updated to 10
- No other BOM entries are affected

---

### TC-062: Remove Component from BOM

| Field | Details |
|-------|---------|
| **TC ID** | TC-062 |
| **Area** | BOM Management |
| **Summary** | Verify that a BOM entry can be deleted |
| **Priority** | High |

**Preconditions:**
- A BOM entry exists for `Component Part 001`

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the Assembly part → BOM tab | — |
| 2 | Click **Delete** on the BOM entry for `Component Part 001` | — |
| 3 | Confirm deletion | — |
| 4 | Verify the entry is removed from the BOM | — |

**Expected Result:**
- BOM entry is deleted
- BOM table no longer shows `Component Part 001`

---

### TC-063: Validate BOM — Check for Missing Stock

| Field | Details |
|-------|---------|
| **TC ID** | TC-063 |
| **Area** | BOM Management |
| **Summary** | Verify that BOM validation identifies components with insufficient stock |
| **Priority** | Medium |

**Preconditions:**
- An Assembly part has BOM items; at least one component has 0 stock

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the Assembly part → BOM tab | — |
| 2 | Click **Validate BOM** or **Check Availability** | — |
| 3 | Observe the validation results | — |

**Expected Result:**
- Validation results show which components have insufficient stock
- Components with adequate stock are shown as "OK"
- Shortfall quantities are displayed

---

### TC-064: Export BOM to CSV

| Field | Details |
|-------|---------|
| **TC ID** | TC-064 |
| **Area** | BOM Management |
| **Summary** | Verify that the BOM can be exported to a CSV file |
| **Priority** | Low |

**Preconditions:**
- An Assembly part with BOM entries exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the Assembly part → BOM tab | — |
| 2 | Click **Export** | — |
| 3 | Select CSV format | — |
| 4 | Confirm download | — |
| 5 | Open the downloaded file | — |
| 6 | Verify columns: Part Name, IPN, Quantity, Description | — |

**Expected Result:**
- CSV file downloads successfully
- File contains all BOM entries with correct column data

---

### TC-065: Part Name Required Field Validation

| Field | Details |
|-------|---------|
| **TC ID** | TC-065 |
| **Area** | UI Validation |
| **Summary** | Verify that the Part Name field shows a validation error when left empty on form submission |
| **Priority** | High |

**Preconditions:**
- User is on the New Part form

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → New Part | — |
| 2 | Leave the **Name** field blank | — |
| 3 | Fill in all other optional fields | — |
| 4 | Click **Save** | — |
| 5 | Observe the Name field | — |

**Expected Result:**
- Form submission is blocked
- The Name field shows an inline error (e.g., "This field is required" or highlighted in red)
- No part is created

---

### TC-066: IPN Field Format Validation

| Field | Details |
|-------|---------|
| **TC ID** | TC-066 |
| **Area** | UI Validation |
| **Summary** | Verify that the IPN field enforces any format restrictions (if configured) |
| **Priority** | Medium |

**Preconditions:**
- IPN format validation is enabled in system settings

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → New Part | — |
| 2 | Enter a part name | `IPN Format Test` |
| 3 | Enter an IPN that does not match the required format | `!!!INVALID###` |
| 4 | Click **Save** | — |
| 5 | Observe the IPN field response | — |

**Expected Result:**
- If format validation is configured: error message shown indicating invalid IPN format
- If no format configured: IPN is accepted

---

### TC-067: Numeric Fields Accept Only Valid Numbers

| Field | Details |
|-------|---------|
| **TC ID** | TC-067 |
| **Area** | UI Validation |
| **Summary** | Verify that quantity and numeric fields reject non-numeric input |
| **Priority** | Medium |

**Preconditions:**
- User is on a form with a numeric quantity field (e.g., Add Stock form)

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Open Add Stock form | — |
| 2 | Enter non-numeric text in the Quantity field | `abc` |
| 3 | Click **Confirm** | — |
| 4 | Observe validation | — |
| 5 | Enter a negative number | `-10` |
| 6 | Click **Confirm** | — |

**Expected Result:**
- Non-numeric input: blocked by field input restriction or validation error shown
- Negative quantity: blocked with error (stock quantities cannot be negative)

---

### TC-068: Dropdown/Select Fields Show Correct Options

| Field | Details |
|-------|---------|
| **TC ID** | TC-068 |
| **Area** | UI Validation |
| **Summary** | Verify that select/dropdown fields (e.g., Category, Supplier) populate with the correct, current options |
| **Priority** | Medium |

**Preconditions:**
- Known categories and suppliers exist in the system

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → New Part | — |
| 2 | Click the **Category** dropdown | — |
| 3 | Verify all expected categories appear in the list | — |
| 4 | Navigate to New Purchase Order | — |
| 5 | Click the **Supplier** dropdown | — |
| 6 | Verify all expected suppliers appear | — |

**Expected Result:**
- Dropdowns load with all relevant options
- Options are sorted or grouped logically
- No duplicate or stale options appear

---

### TC-069: Date Picker Fields Accept Valid Dates Only

| Field | Details |
|-------|---------|
| **TC ID** | TC-069 |
| **Area** | UI Validation |
| **Summary** | Verify that date fields only accept valid date formats |
| **Priority** | Low |

**Preconditions:**
- User is on a form with a date field (e.g., PO Target Date)

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Open the New Purchase Order form | — |
| 2 | Enter an invalid date in the Target Date field | `99/99/9999` |
| 3 | Click **Save** | — |
| 4 | Observe validation | — |
| 5 | Enter a valid date | `2026-05-01` |
| 6 | Click **Save** | — |

**Expected Result:**
- Invalid date: blocked with error message or field is reset
- Valid date: accepted and saved correctly

---

### TC-070: Boolean Toggle Fields Reflect Correct State

| Field | Details |
|-------|---------|
| **TC ID** | TC-070 |
| **Area** | UI Validation |
| **Summary** | Verify that boolean toggle fields (Assembly, Trackable, Virtual, etc.) visually reflect and persist their On/Off states |
| **Priority** | Medium |

**Preconditions:**
- User is on the New Part form or Edit Part form

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Open the Part creation form | — |
| 2 | Toggle the **Assembly** switch to ON | — |
| 3 | Verify the toggle appears in ON state (checked/highlighted) | — |
| 4 | Toggle it back to OFF | — |
| 5 | Verify it returns to the OFF state | — |
| 6 | Set **Trackable** to ON and save the part | — |
| 7 | Reopen the part's edit form | — |
| 8 | Verify **Trackable** is still ON | — |

**Expected Result:**
- Toggle states are visually distinct (ON vs OFF)
- Selected state is persisted after save

---

### TC-071: Search Bar — Real-Time Part Search

| Field | Details |
|-------|---------|
| **TC ID** | TC-071 |
| **Area** | UI Validation |
| **Summary** | Verify that the search bar filters the parts list in real-time as the user types |
| **Priority** | High |

**Preconditions:**
- Multiple parts exist with different names

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the Parts list | — |
| 2 | Click on the search bar | — |
| 3 | Type a partial name of a known part | `Test Part` |
| 4 | Observe the parts list update | — |
| 5 | Clear the search bar | — |
| 6 | Verify all parts are shown again | — |

**Expected Result:**
- Parts list filters in real-time as text is typed
- Only parts matching the search term are shown
- Clearing the search restores the full list

---

### TC-072: Pagination Controls on Parts List

| Field | Details |
|-------|---------|
| **TC ID** | TC-072 |
| **Area** | UI Validation |
| **Summary** | Verify that pagination controls work correctly when the parts list has more items than the page limit |
| **Priority** | Medium |

**Preconditions:**
- More than 25 (or the per-page default) parts exist in the system

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the Parts list | — |
| 2 | Verify pagination controls are visible (Next, Previous, page numbers) | — |
| 3 | Click **Next** page | — |
| 4 | Verify the next set of parts is displayed | — |
| 5 | Click **Previous** | — |
| 6 | Verify the first page is restored | — |
| 7 | Click a specific page number | `2` |
| 8 | Verify correct page is shown | — |

**Expected Result:**
- Pagination controls are functional
- Each page shows the correct subset of parts
- Page indicator reflects the current page

---

### TC-073: Column Sorting on Parts List Table

| Field | Details |
|-------|---------|
| **TC ID** | TC-073 |
| **Area** | UI Validation |
| **Summary** | Verify that clicking column headers sorts the parts list in ascending/descending order |
| **Priority** | Medium |

**Preconditions:**
- Multiple parts exist

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts list | — |
| 2 | Click the **Name** column header | — |
| 3 | Verify parts are sorted A→Z | — |
| 4 | Click the **Name** column header again | — |
| 5 | Verify parts are sorted Z→A | — |
| 6 | Click the **IPN** column header | — |
| 7 | Verify sorting applies to IPN | — |

**Expected Result:**
- First click: ascending sort
- Second click: descending sort
- Sorting icon/arrow is visible next to the active sort column

---

### TC-074: Breadcrumb Navigation Reflects Current Location

| Field | Details |
|-------|---------|
| **TC ID** | TC-074 |
| **Area** | UI Validation |
| **Summary** | Verify that breadcrumb trail accurately reflects the user's navigation path and each crumb is clickable |
| **Priority** | Medium |

**Preconditions:**
- User navigates into a nested area (e.g., Category → Part → BOM tab)

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Part Categories → `Electronics` | — |
| 2 | Verify breadcrumb shows: `Home > Categories > Electronics` | — |
| 3 | Click on a part within the category | — |
| 4 | Verify breadcrumb updates to include the part name | — |
| 5 | Click a breadcrumb link (e.g., `Electronics`) | — |
| 6 | Verify navigation back to the category | — |

**Expected Result:**
- Breadcrumb is always accurate and up-to-date
- Each breadcrumb segment is a functional link
- Clicking a crumb navigates to the correct location

---

### TC-075: Sidebar/Navigation Menu Items Render Correctly

| Field | Details |
|-------|---------|
| **TC ID** | TC-075 |
| **Area** | UI Validation |
| **Summary** | Verify that the main navigation sidebar shows all expected modules and links are functional |
| **Priority** | Medium |

**Preconditions:**
- User is logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Log in and observe the main navigation | — |
| 2 | Verify the following links/modules are present: Parts, Stock, Build, Purchase Orders, Sales Orders | — |
| 3 | Click each navigation item | — |
| 4 | Verify the correct page loads for each | — |

**Expected Result:**
- All main navigation items are visible and labelled correctly
- Each link navigates to the correct module page
- Active page is visually highlighted in the nav

---

### TC-076: Responsive Layout on Tablet Viewport

| Field | Details |
|-------|---------|
| **TC ID** | TC-076 |
| **Area** | UI Validation |
| **Summary** | Verify the application layout adapts correctly on a tablet-sized viewport (768x1024) |
| **Priority** | Low |

**Preconditions:**
- Browser DevTools available; user is logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Open browser DevTools and set viewport to 768x1024 | — |
| 2 | Navigate through the main pages (Parts list, Part detail, Categories) | — |
| 3 | Verify no horizontal scrollbar appears (unless expected) | — |
| 4 | Verify navigation menu is accessible (hamburger or collapsed) | — |
| 5 | Verify tables and forms are readable | — |

**Expected Result:**
- Layout is responsive and functional at tablet viewport
- No content is clipped or unreadable
- Navigation is accessible

---

### TC-077: Confirm Dialog Before Destructive Actions

| Field | Details |
|-------|---------|
| **TC ID** | TC-077 |
| **Area** | UI Validation |
| **Summary** | Verify that a confirmation dialog appears before deleting a part, category, or stock item |
| **Priority** | High |

**Preconditions:**
- A part, category, and stock item exist that can be deleted

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to a deletable part | — |
| 2 | Click the **Delete** button | — |
| 3 | Observe whether a confirmation dialog appears | — |
| 4 | Click **Cancel** on the dialog | — |
| 5 | Verify the part is NOT deleted | — |
| 6 | Click **Delete** again, then confirm | — |
| 7 | Verify the part is deleted | — |

**Expected Result:**
- Confirmation dialog appears for all destructive actions
- Cancelling the dialog preserves the record
- Confirming deletes the record

---

### TC-078: Success Toast After Create Action

| Field | Details |
|-------|---------|
| **TC ID** | TC-078 |
| **Area** | UI Validation |
| **Summary** | Verify a success notification/toast is shown after successfully creating a record |
| **Priority** | Medium |

**Preconditions:**
- User is on the New Part form

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Create a new part with valid data | `Toast Test Part` |
| 2 | Click **Save** | — |
| 3 | Observe the UI for a success notification | — |

**Expected Result:**
- A success toast/notification appears (e.g., "Part created successfully")
- Toast disappears after a few seconds or can be dismissed
- UI does not show any error

---

### TC-079: Success Toast After Edit Action

| Field | Details |
|-------|---------|
| **TC ID** | TC-079 |
| **Area** | UI Validation |
| **Summary** | Verify a success notification is shown after editing a record |
| **Priority** | Medium |

**Preconditions:**
- An existing part is open in edit mode

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to a part's detail page | — |
| 2 | Click **Edit** | — |
| 3 | Change the description | `Updated description for toast test` |
| 4 | Click **Save** | — |
| 5 | Observe for a success notification | — |

**Expected Result:**
- Success toast is displayed after saving edits
- Updated value is immediately visible on the detail page

---

### TC-080: Success Toast After Delete Action

| Field | Details |
|-------|---------|
| **TC ID** | TC-080 |
| **Area** | UI Validation |
| **Summary** | Verify a success notification is shown after deleting a record |
| **Priority** | Medium |

**Preconditions:**
- A deletable record exists (e.g., an empty category)

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the record to delete | — |
| 2 | Click **Delete** and confirm | — |
| 3 | Observe for a success notification | — |

**Expected Result:**
- Success toast appears confirming deletion
- The record is no longer visible in the list

---

### TC-081: Required Field Validation on Part Creation

| Field | Details |
|-------|---------|
| **TC ID** | TC-081 |
| **Area** | Error Handling |
| **Summary** | Verify all required fields display appropriate error messages when left empty on form submission |
| **Priority** | High |

**Preconditions:**
- User is on the New Part creation form

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → New Part | — |
| 2 | Do not fill in any fields | — |
| 3 | Click **Save** | — |
| 4 | Observe each required field | — |

**Expected Result:**
- Form submission is blocked
- Each required field (at minimum: Name) displays an inline error message
- Error messages are clear and user-friendly
- No part is created in the database

---

### TC-082: Duplicate IPN Inline Error Message

| Field | Details |
|-------|---------|
| **TC ID** | TC-082 |
| **Area** | Error Handling |
| **Summary** | Verify that submitting a part with a duplicate IPN shows a clear, actionable inline error |
| **Priority** | High |

**Preconditions:**
- Part with IPN `IPN-EXISTING-001` already exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → New Part | — |
| 2 | Enter a valid part name | `New Part Duplicate IPN` |
| 3 | Enter the duplicate IPN | `IPN-EXISTING-001` |
| 4 | Click **Save** | — |
| 5 | Observe the IPN field | — |

**Expected Result:**
- Inline error appears on the IPN field: "Part with this IPN already exists" or similar
- Form is not submitted
- No duplicate part is created

---

### TC-083: Invalid Category Reference Rejected

| Field | Details |
|-------|---------|
| **TC ID** | TC-083 |
| **Area** | Error Handling |
| **Summary** | Verify that specifying a non-existent or deleted category for a part results in a validation error |
| **Priority** | High |

**Preconditions:**
- User has access to the API or can attempt to submit a category ID that was recently deleted

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Create a part and assign it to `Category X` | — |
| 2 | Delete `Category X` (without reassigning parts) | — |
| 3 | Attempt to edit the orphaned part and save | — |
| 4 | Observe behavior | — |

**Expected Result:**
- System either auto-clears the invalid category reference or displays an error
- Part is not saved with an invalid category reference
- User is guided to select a valid category

---

### TC-084: Part Name Exceeds Maximum Character Limit

| Field | Details |
|-------|---------|
| **TC ID** | TC-084 |
| **Area** | Error Handling |
| **Summary** | Verify a descriptive error is shown when the Part Name field exceeds the maximum allowed characters |
| **Priority** | Medium |

**Preconditions:**
- User is on the New Part form; maximum name length is known (e.g., 100 or 255 chars)

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Parts → New Part | — |
| 2 | Enter a name with 301 characters | `AAAA...` (301 chars) |
| 3 | Click **Save** | — |
| 4 | Observe the Name field and any error messages | — |

**Expected Result:**
- Field either truncates input to max length, OR
- A clear error message appears: "Ensure this value has at most X characters (it has Y)"
- No part is created with a name exceeding the limit

---

### TC-085: Unauthenticated Access Redirects to Login

| Field | Details |
|-------|---------|
| **TC ID** | TC-085 |
| **Area** | Error Handling |
| **Summary** | Verify that all protected pages redirect unauthenticated users to the login page |
| **Priority** | High |

**Preconditions:**
- User is NOT logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Open an incognito/private browser window | — |
| 2 | Attempt to access each of the following URLs directly: | |
| | `https://demo.inventree.org/web/` | |
| | `https://demo.inventree.org/part/` | |
| | `https://demo.inventree.org/stock/` | |
| 3 | Observe the response for each URL | — |

**Expected Result:**
- All protected URLs redirect to the login page
- No protected content is exposed without authentication
- After login, the user may be redirected back to the originally requested URL

---

### TC-086: Invalid URL / 404 Page Displayed

| Field | Details |
|-------|---------|
| **TC ID** | TC-086 |
| **Area** | Error Handling |
| **Summary** | Verify that navigating to a non-existent URL shows a user-friendly 404 error page |
| **Priority** | Medium |

**Preconditions:**
- User is logged in

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to a clearly invalid URL | `https://demo.inventree.org/web/nonexistent-page-12345` |
| 2 | Observe the page that appears | — |

**Expected Result:**
- A 404 / "Page Not Found" error page is displayed
- The error page is styled consistently with the application
- Navigation links (e.g., "Go to Home") are available
- No stack trace or technical error details are exposed

---

### TC-087: Network Error — Graceful Degradation

| Field | Details |
|-------|---------|
| **TC ID** | TC-087 |
| **Area** | Error Handling |
| **Summary** | Verify that the application displays a graceful error message when the network is disconnected or the server is unreachable |
| **Priority** | Medium |

**Preconditions:**
- User is logged in and on the parts list page

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | In browser DevTools, simulate offline mode | DevTools → Network tab → Offline |
| 2 | Attempt to navigate to another page or perform an action | — |
| 3 | Observe the error handling behavior | — |
| 4 | Re-enable the network | — |
| 5 | Verify the application recovers | — |

**Expected Result:**
- A user-friendly message is shown (e.g., "Unable to connect to the server", "Network error")
- The application does NOT crash or show a blank white page
- Upon network restoration, functionality resumes without requiring a forced reload

---

### TC-088: Delete Part with Active Stock (Blocked with Error)

| Field | Details |
|-------|---------|
| **TC ID** | TC-088 |
| **Area** | Error Handling |
| **Summary** | Verify that deleting a part with active stock items is blocked and an error message is shown |
| **Priority** | High |

**Preconditions:**
- A part with stock exists (e.g., 50 units in `Warehouse A`)

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to the part with active stock | — |
| 2 | Click the **Delete** button | — |
| 3 | Confirm the deletion | — |
| 4 | Observe the response | — |

**Expected Result:**
- Deletion is blocked
- Error message shown: "Cannot delete part with existing stock" or similar
- The part and its stock remain intact
- User is informed they must remove/transfer all stock before deletion

---

### TC-089: Inactive Part Cannot Be Added to Purchase Order

| Field | Details |
|-------|---------|
| **TC ID** | TC-089 |
| **Area** | Error Handling |
| **Summary** | Verify that inactive parts are excluded from selection when adding PO line items |
| **Priority** | High |

**Preconditions:**
- An inactive part `Inactive Part 001` exists
- A Pending Purchase Order exists

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Open the Pending Purchase Order | — |
| 2 | Click **Add Line Item** | — |
| 3 | Search for `Inactive Part 001` in the part search | — |
| 4 | Observe whether the inactive part appears | — |
| 5 | If it appears, attempt to select and add it | — |

**Expected Result:**
- Inactive part does NOT appear in the search results for PO line items, OR
- If it appears, selecting it shows an error: "Cannot add inactive part to Purchase Order"
- The PO line item is NOT created with the inactive part

---

### TC-090: BOM Circular Reference Detection

| Field | Details |
|-------|---------|
| **TC ID** | TC-090 |
| **Area** | Error Handling |
| **Summary** | Verify that the system detects and prevents circular references in the BOM (Part A uses Part B, and Part B uses Part A) |
| **Priority** | High |

**Preconditions:**
- Assembly Part A exists with Part B in its BOM
- Part B is also an Assembly part

**Steps:**

| # | Action | Test Data |
|---|--------|-----------|
| 1 | Navigate to Part B's BOM tab | — |
| 2 | Attempt to add Part A as a component in Part B's BOM | — |
| 3 | Observe the validation response | — |

**Expected Result:**
- System detects the circular reference (A → B → A)
- Error message is shown: "Circular BOM reference detected" or similar
- The BOM entry is NOT created
- Both parts remain with their original BOMs intact

---

## Test Execution Checklist

| Phase | Status |
|-------|--------|
| Authentication (TC-001 to TC-008) | ☐ Not Started |
| Part Creation (TC-009 to TC-023) | ☐ Not Started |
| Part Detail — Tabs (TC-024 to TC-034) | ☐ Not Started |
| Part Categories (TC-035 to TC-042) | ☐ Not Started |
| Part Revisions (TC-043 to TC-047) | ☐ Not Started |
| Stock Management (TC-048 to TC-053) | ☐ Not Started |
| Purchase Orders (TC-054 to TC-059) | ☐ Not Started |
| BOM Management (TC-060 to TC-064) | ☐ Not Started |
| UI Validation (TC-065 to TC-080) | ☐ Not Started |
| Error Handling (TC-081 to TC-090) | ☐ Not Started |

---

## Coverage Matrix

| Requirement Area | TC IDs | Count |
|-----------------|--------|-------|
| Authentication & Session | TC-001–TC-008 | 8 |
| Part Creation (all attributes) | TC-009–TC-023 | 15 |
| Part Detail / All Tabs | TC-024–TC-034 | 11 |
| Part Categories & Hierarchy | TC-035–TC-042 | 8 |
| Part Revisions | TC-043–TC-047 | 5 |
| Stock Management | TC-048–TC-053 | 6 |
| Purchase Orders | TC-054–TC-059 | 6 |
| BOM Management | TC-060–TC-064 | 5 |
| UI Field Validation | TC-065–TC-080 | 16 |
| Error Handling | TC-081–TC-090 | 10 |
| **TOTAL** | | **90** |

---

*Generated by QA Agent — InventTress QAHub AI Hackathon 2026*
