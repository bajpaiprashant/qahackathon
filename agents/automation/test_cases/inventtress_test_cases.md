# InventTress — UI / Manual Test Cases

**Application:** InventTress (InvenTree · https://demo.inventree.org)
**Generated:** 2026-04-14
**Source:** QAHub AI Hackathon 2026 — Problem Statement + InvenTree Documentation
**Total test cases:** 135
**Areas covered:** Authentication · Navigation · Part Creation · Part Detail (all tabs) · Part Categories · Part Revisions · Stock Management · Build Orders · Purchase Orders · Sales Orders · Parameter Templates · Core E2E Flows · Error Handling · UI Validation

---

## Legend

| Priority | Meaning |
|----------|---------|
| **High** | Blocking — failure prevents core business function |
| **Medium** | Significant — feature impaired but workaround exists |
| **Low** | Minor — cosmetic or edge-case impact |

---

## Test Case Table

> **Steps** column uses numbered items. **Expected Result** is the observable outcome after the final step.

| TC ID | Area | Summary | Priority | Steps | Expected Result |
|-------|------|---------|----------|-------|-----------------|
| TC-001 | Authentication | Successful login with valid credentials | High | 1. Navigate to `https://demo.inventree.org/web/login`.<br>2. Enter a valid **Username**.<br>3. Enter the correct **Password**.<br>4. Click **Login**. | User is redirected to the application dashboard. Username or avatar is visible in the top navigation bar. No error messages appear. |
| TC-002 | Authentication | Login rejected with incorrect password | High | 1. Navigate to the login page.<br>2. Enter a valid username.<br>3. Enter an **incorrect** password.<br>4. Click **Login**. | Login is blocked. An inline error message (e.g., *"Please enter a correct username and password"*) appears. User remains on the login page. No session is created. |
| TC-003 | Authentication | Login rejected with empty Username field | High | 1. Navigate to the login page.<br>2. Leave **Username** blank.<br>3. Enter any value in **Password**.<br>4. Click **Login**. | Browser or server validation prevents submission. An error message stating the username is required is displayed. |
| TC-004 | Authentication | Login rejected with empty Password field | High | 1. Navigate to the login page.<br>2. Enter a valid username.<br>3. Leave **Password** blank.<br>4. Click **Login**. | Validation error is displayed for the password field. User stays on the login page. |
| TC-005 | Authentication | Login rejected when both fields are empty | High | 1. Navigate to the login page.<br>2. Leave both **Username** and **Password** blank.<br>3. Click **Login**. | Validation errors appear for both fields. Form submission is blocked. |
| TC-006 | Authentication | Successful logout redirects to login page | High | 1. Log in with valid credentials.<br>2. Click the user avatar or profile menu in the top navigation.<br>3. Select **Logout**. | Session is terminated. User is redirected to the login page. Navigating to a protected URL (e.g., `/web/part/`) redirects back to login. |
| TC-007 | Authentication | Session persists after page refresh | Medium | 1. Log in with valid credentials.<br>2. Navigate to the Parts list.<br>3. Press **F5** to reload the page. | Page reloads and the user remains authenticated. The navigation bar still shows the logged-in user. No redirect to the login page. |
| TC-008 | Authentication | Unauthenticated access to protected URL redirects to login | High | 1. Open a fresh browser (no session).<br>2. Enter a protected URL directly (e.g., `https://demo.inventree.org/web/part/`).<br>3. Press **Enter**. | Application redirects to the login page. The original URL may be preserved as a `?next=` parameter. |
| TC-009 | Authentication | Password field masks characters | Medium | 1. Open the login page.<br>2. Click the **Password** field.<br>3. Type any characters and observe the display. | Characters appear as dots/asterisks. If a show/hide toggle exists, clicking it reveals the password temporarily, and clicking again re-masks it. |
| TC-010 | Authentication | Post-login redirect honours original requested URL | Medium | 1. While logged out, navigate directly to `https://demo.inventree.org/web/part/5/`.<br>2. Observe the login page URL (`?next=` param).<br>3. Log in with valid credentials. | After login, user is redirected to `/web/part/5/` (the originally requested URL), not the generic dashboard. |
| TC-011 | Navigation | Top navigation renders all primary modules | Medium | 1. Log in.<br>2. Observe the top/side navigation menu items. | Navigation includes links to: **Parts**, **Stock**, **Build Orders**, **Purchase Orders**, **Sales Orders**, and **Settings**. All links are clickable and navigate to the correct module. |
| TC-012 | Navigation | Breadcrumb updates correctly on nested navigation | Medium | 1. Log in.<br>2. Navigate to **Parts** → select a **Part Category** → open a **Part**.<br>3. Observe the breadcrumb trail. | Breadcrumb reflects the full path (e.g., *Parts › Electronics › Resistors › R-10K*). Each segment is a clickable link. |
| TC-013 | Navigation | Clicking a breadcrumb segment navigates to the correct ancestor | Medium | 1. Open a Part detail page within a nested category (e.g., *Parts › Electronics › Resistors › R-10K*).<br>2. Click the **Electronics** breadcrumb segment. | Application navigates to the *Electronics* category page. Breadcrumb updates to *Parts › Electronics*. Parts list shows only parts within Electronics. |
| TC-014 | Navigation | Browser back button returns to the previous page | Low | 1. Navigate to the **Parts** list.<br>2. Open any part's detail page.<br>3. Click the browser **Back** button. | Browser returns to the Parts list at the previous scroll position. No authentication challenge or blank page is shown. |
| TC-015 | Navigation | Sidebar/left panel collapses and expands | Low | 1. Log in to the application.<br>2. Click the collapse/toggle icon for the left sidebar (if present).<br>3. Click it again to expand. | Sidebar collapses, giving more space to the main content area. Expanding restores the sidebar with all navigation items visible. |
| TC-016 | Part Creation | Create part with required fields only | High | 1. Navigate to **Parts** → click **New Part** (or **+** button).<br>2. Enter a unique value in the **Name** field (e.g., `TestPart-001`).<br>3. Leave all optional fields blank.<br>4. Click **Save**. | Part is created successfully. System navigates to the new part's detail page. Part appears in the Parts list. No validation errors are shown. |
| TC-017 | Part Creation | Create part with all optional fields populated | High | 1. Open the **New Part** form.<br>2. Fill in **Name**, **IPN**, **Description**, **Category**, **Keywords**, **Link**, **Units**, and **Notes**.<br>3. Set Boolean attributes as needed.<br>4. Click **Save**. | Part is created with all entered data persisted accurately. The detail page reflects every filled field. No data is truncated or lost. |
| TC-018 | Part Creation | Create part with Virtual attribute enabled | High | 1. Open the **New Part** form.<br>2. Enter a unique **Name**.<br>3. Toggle the **Virtual** attribute to enabled.<br>4. Click **Save**. | Part is created with the Virtual flag active. The detail page shows Virtual as enabled. Stock constraints for virtual parts are enforced (virtual parts cannot hold physical stock). |
| TC-019 | Part Creation | Create part with Template attribute enabled | High | 1. Open the **New Part** form.<br>2. Enter a unique **Name**.<br>3. Enable the **Template** attribute.<br>4. Click **Save**. | Part is saved as a Template part. The **Variants** tab on the detail page is available, allowing variant parts to be created under this template. |
| TC-020 | Part Creation | Create part with Assembly attribute enabled | High | 1. Open the **New Part** form.<br>2. Enter a unique **Name**.<br>3. Enable the **Assembly** attribute.<br>4. Click **Save**. | Part is saved with Assembly enabled. The **BOM** tab on the detail page is active and allows BOM line items to be added. Build Orders can be created for this part. |
| TC-021 | Part Creation | Create part with Component attribute enabled | High | 1. Open the **New Part** form.<br>2. Enter a unique **Name**.<br>3. Enable the **Component** attribute.<br>4. Click **Save**. | Part is saved with Component enabled, indicating it may be used as a sub-component in other assemblies' BOMs. |
| TC-022 | Part Creation | Create part with Trackable attribute enabled | High | 1. Open the **New Part** form.<br>2. Enter a unique **Name**.<br>3. Enable the **Trackable** attribute.<br>4. Click **Save**. | Part is created with Trackable enabled. Stock entries for this part require individual serial number tracking. The **Test Templates** tab becomes accessible. |
| TC-023 | Part Creation | Create part with Purchaseable attribute enabled | High | 1. Open the **New Part** form.<br>2. Enter a unique **Name**.<br>3. Enable the **Purchaseable** attribute.<br>4. Click **Save**. | Part is created with Purchaseable enabled. Supplier/pricing-related options and the ability to create Purchase Orders for this part become available. |
| TC-024 | Part Creation | Create part with Salable attribute enabled | High | 1. Open the **New Part** form.<br>2. Enter a unique **Name**.<br>3. Enable the **Salable** attribute.<br>4. Click **Save**. | Part is saved with Salable enabled, making it eligible to be added to Sales Orders. |
| TC-025 | Part Creation | Create part with Active set to Inactive | Medium | 1. Open the **New Part** form.<br>2. Enter a unique **Name**.<br>3. Uncheck/toggle **Active** to Inactive.<br>4. Click **Save**. | Part is created with Inactive status. It appears in the list with an Inactive indicator/badge. The system restricts adding stock or using this part in new orders. |
| TC-026 | Part Creation | Create part with Units of Measure configured | Medium | 1. Open the **New Part** form.<br>2. Enter a unique **Name**.<br>3. Set the **Units** field to a valid unit (e.g., `pcs`, `m`, `kg`).<br>4. Click **Save**. | Part is saved with the specified units. The unit is displayed on the part detail page and on stock entry forms for this part. |
| TC-027 | Part Creation | Import parts via CSV — all valid rows | High | 1. Navigate to **Parts** list and click **Import**.<br>2. Upload a valid CSV (5 rows with Name, IPN, Description, Category).<br>3. Map CSV columns to part fields.<br>4. Confirm and execute the import. | All 5 rows are imported as new parts. Import summary shows 5 created, 0 failures. Imported parts appear immediately in the Parts list. |
| TC-028 | Part Creation | Import parts via CSV — mixed valid and invalid rows | High | 1. Navigate to **Parts** → **Import**.<br>2. Upload a CSV where some rows have missing **Name** and some have duplicate **IPN**.<br>3. Map columns and execute import.<br>4. Review import results summary. | Valid rows are imported; invalid rows (missing Name, duplicate IPN) are rejected. Summary lists each failed row with a descriptive reason. No partial or corrupt records are created. |
| TC-029 | Part Creation | Cancel part creation form discards entered data | Medium | 1. Open the **New Part** form.<br>2. Enter **Name** and fill several fields.<br>3. Click **Cancel** (or close the modal without saving). | Form closes without creating a part. No new part appears in the Parts list. Entered data is discarded and not persisted. |
| TC-030 | Part Creation | Duplicate a part creates an independent copy | Medium | 1. Navigate to an existing part's detail page.<br>2. Click the **Duplicate** option (copy/clone action).<br>3. Modify the **Name** to be unique.<br>4. Click **Save**. | A new part is created with the same field values as the original (except Name). Modifying the duplicate does not affect the original. Both parts appear in the list independently. |
| TC-031 | Part Detail — Overview | Part detail page displays all core fields accurately | High | 1. Create a part with Name, IPN, Description, Category, and Boolean attributes set.<br>2. Navigate to that part's detail page.<br>3. Observe the Overview/Details section. | Detail page displays: Name, IPN, Description, Category (with link), Units, Keywords, Active status, and all Boolean attribute states. All values match what was entered at creation. |
| TC-032 | Part Detail — Stock | Stock tab displays current stock level and location breakdown | High | 1. Navigate to a part that has existing stock entries.<br>2. Click the **Stock** tab on the part detail page. | Stock tab displays a table of stock entries with columns for Location, Quantity, Status, and Serial Numbers (if Trackable). Total stock quantity equals the sum of all location quantities. |
| TC-033 | Part Detail — Stock | Add stock directly from the Stock tab | High | 1. Navigate to a part detail page and click the **Stock** tab.<br>2. Click **Add Stock** (or equivalent).<br>3. Enter quantity, select a location, and optionally add a note.<br>4. Click **Save**. | A new stock entry is created. The stock quantity on the Stock tab increases by the entered amount. The new entry appears in the stock list with the correct location. |
| TC-034 | Part Detail — BOM | BOM tab lists all sub-components for an Assembly part | High | 1. Navigate to an Assembly part with at least two BOM line items.<br>2. Click the **BOM** tab. | All BOM line items are listed with columns for Sub-Part, Quantity, Reference, and Notes. The total component count is accurate. Non-assembly parts do not display this tab as active. |
| TC-035 | Part Detail — BOM | Add a BOM line item to an Assembly part | High | 1. Navigate to an Assembly part → **BOM** tab.<br>2. Click **Add BOM Item**.<br>3. Search for and select a sub-part.<br>4. Enter quantity `2`.<br>5. Click **Save**. | The new BOM line item appears in the BOM table with the correct sub-part and quantity. Total component count updates accordingly. |
| TC-036 | Part Detail — BOM | Edit an existing BOM line item quantity | Medium | 1. Open the **BOM** tab of an Assembly part with existing line items.<br>2. Click **Edit** on a BOM line item.<br>3. Change the **Quantity** from `1` to `5`.<br>4. Click **Save**. | The BOM line item quantity is updated to `5`. The change is reflected immediately in the BOM table. |
| TC-037 | Part Detail — BOM | Delete a BOM line item | Medium | 1. Open the **BOM** tab of an Assembly part.<br>2. Click **Delete** on a BOM line item.<br>3. Confirm the deletion in the dialog. | The BOM line item is removed from the table. The total component count decreases accordingly. The deleted sub-part is no longer listed. |
| TC-038 | Part Detail — BOM | Validate BOM completion status | Medium | 1. Open the **BOM** tab of an Assembly part.<br>2. Check whether the BOM has been marked as complete or validated. | The BOM tab shows a validation status indicator (complete/incomplete). Only a validated BOM can be used for Build Order allocation. |
| TC-039 | Part Detail — Parameters | Parameters tab displays all defined parameter values | High | 1. Navigate to a part that has defined parameter values.<br>2. Click the **Parameters** tab. | All parameter values are listed with their Template name, Value, and Units. Display matches the values set during part creation or editing. |
| TC-040 | Part Detail — Parameters | Add a new parameter value on the Parameters tab | High | 1. Navigate to a part → **Parameters** tab.<br>2. Click **Add Parameter**.<br>3. Select a parameter template from the dropdown.<br>4. Enter a value.<br>5. Click **Save**. | The new parameter value appears in the Parameters table. The template name and value are displayed correctly. |
| TC-041 | Part Detail — Parameters | Edit an existing parameter value | Medium | 1. Open the **Parameters** tab of a part with at least one parameter.<br>2. Click **Edit** on a parameter entry.<br>3. Change the value.<br>4. Click **Save**. | The parameter value is updated and the new value appears immediately in the table. |
| TC-042 | Part Detail — Parameters | Delete a parameter value | Medium | 1. Open the **Parameters** tab.<br>2. Click **Delete** on a parameter entry.<br>3. Confirm deletion in the dialog. | The parameter entry is removed from the table. The part no longer has that parameter value associated. |
| TC-043 | Part Detail — Variants | Variants tab lists all part variants for a Template part | Medium | 1. Navigate to a Template part that has at least two variants.<br>2. Click the **Variants** tab. | All variant parts are listed with their Name, IPN, and Description. The variant count matches the actual number of variants created. |
| TC-044 | Part Detail — Variants | Create a new variant from a Template part | High | 1. Navigate to a Template part → **Variants** tab.<br>2. Click **Create Variant**.<br>3. Enter a unique **Name** and **IPN** for the variant.<br>4. Click **Save**. | The new variant part is created and appears in the Variants tab. The variant's detail page shows the parent Template part as its template. The variant appears in the Parts list. |
| TC-045 | Part Detail — Revisions | Revisions tab shows revision history | Medium | 1. Navigate to a part that has been revised.<br>2. Click the **Revisions** tab. | The Revisions tab lists all revisions of the part with their revision code, description, and date. The current revision is highlighted or indicated. |
| TC-046 | Part Detail — Attachments | Upload an attachment on the Attachments tab | Medium | 1. Navigate to a part detail page → **Attachments** tab.<br>2. Click **Upload Attachment**.<br>3. Select a file (e.g., PDF or image).<br>4. Optionally add a comment.<br>5. Click **Upload**. | The attachment is uploaded and appears in the Attachments tab with its filename, size, upload date, and optional comment. A download link is visible. |
| TC-047 | Part Detail — Attachments | Download a previously uploaded attachment | Medium | 1. Navigate to a part with an existing attachment → **Attachments** tab.<br>2. Click the **Download** link for an attachment. | The file downloads successfully to the local machine. The downloaded file matches the originally uploaded file (filename and content). |
| TC-048 | Part Detail — Attachments | Delete an attachment from the Attachments tab | Medium | 1. Navigate to a part with attachments → **Attachments** tab.<br>2. Click **Delete** on an attachment entry.<br>3. Confirm deletion. | The attachment is removed from the list. It is no longer downloadable. The remaining attachments are unaffected. |
| TC-049 | Part Detail — Related Parts | Add a related part on the Related Parts tab | Medium | 1. Navigate to a part detail page → **Related Parts** tab.<br>2. Click **Add Related Part**.<br>3. Search for and select another part.<br>4. Click **Save**. | The selected part appears in the Related Parts tab. |
| TC-050 | Part Detail — Related Parts | Related part relationship is bidirectional | Medium | 1. Add Part B as a related part of Part A (see TC-049).<br>2. Navigate to Part B's detail page → **Related Parts** tab. | Part A is listed as a related part of Part B without requiring a separate explicit relationship entry. |
| TC-051 | Part Detail — Test Templates | Test Templates tab displays configured test templates | Medium | 1. Navigate to a **Trackable** part that has defined test templates.<br>2. Click the **Test Templates** tab. | All test templates are listed with their Test Name, Description, Required flag, and Pass/Fail type. |
| TC-052 | Part Detail — Test Templates | Add a new test template to a Trackable part | Medium | 1. Navigate to a Trackable part → **Test Templates** tab.<br>2. Click **Add Test Template**.<br>3. Enter **Test Name** and **Description**, set **Required** to True.<br>4. Click **Save**. | The new test template appears in the tab with the correct name, description, and required flag. |
| TC-053 | Part Detail — Allocated | Allocated tab shows stock allocated to orders | Medium | 1. Navigate to a part that has stock allocated to a Build Order or Sales Order.<br>2. Click the **Allocated** tab. | The Allocated tab lists all allocations with the order reference, quantity allocated, and order type (Build/Sales). Total allocated quantity is shown. |
| TC-054 | Part Detail — Build Orders | Build Orders tab lists linked build orders | Medium | 1. Navigate to an **Assembly** part that has one or more Build Orders.<br>2. Click the **Build Orders** tab. | All Build Orders linked to this part are listed with their reference number, quantity, status (Pending/Active/Complete), and creation date. |
| TC-055 | Part Categories | Create a root-level part category | High | 1. Navigate to **Parts** → **Categories**.<br>2. Click **New Category**.<br>3. Enter a **Name** (e.g., `Electronics`) and optional **Description**.<br>4. Leave the **Parent** field empty.<br>5. Click **Save**. | The new root-level category is created and appears in the category tree without a parent. It is selectable when creating new parts. |
| TC-056 | Part Categories | Create a child category under an existing category | High | 1. Navigate to **Parts** → **Categories**.<br>2. Click **New Category**.<br>3. Enter a **Name** (e.g., `Resistors`).<br>4. Select an existing category (e.g., `Electronics`) as the **Parent**.<br>5. Click **Save**. | The child category is created and appears nested under the parent in the category tree. Parts assigned to this category are filtered correctly. |
| TC-057 | Part Categories | Create a grandchild category (3-level hierarchy) | Medium | 1. Create a root category (`Components`).<br>2. Create a child (`Passive Components`) under `Components`.<br>3. Create a grandchild (`Resistors`) under `Passive Components`.<br>4. Navigate the category tree. | A 3-level hierarchy is displayed in the category tree. Parts can be assigned to the grandchild category and filtered from any level of the hierarchy. |
| TC-058 | Part Categories | Filter parts list by category | High | 1. Log in and navigate to **Parts**.<br>2. Click on a specific category in the category tree/filter panel. | The parts list filters to show only parts within the selected category (and its sub-categories). The filter label shows the active category. Removing the filter shows all parts. |
| TC-059 | Part Categories | View parametric table for a category | Medium | 1. Navigate to a category that has defined parameter templates.<br>2. Click the **Parametric** view or tab for the category. | A table is displayed with parts as rows and their parameter values as columns. Parts without a value for a parameter show a blank cell. |
| TC-060 | Part Categories | Edit category name and description | Medium | 1. Navigate to a category's detail page.<br>2. Click **Edit**.<br>3. Change the **Name** and **Description**.<br>4. Click **Save**. | The category name and description are updated. The new name appears in the category tree and in breadcrumbs for all parts assigned to this category. |
| TC-061 | Part Categories | Delete an empty category | Medium | 1. Create a category with no parts assigned.<br>2. Click **Delete** on the category.<br>3. Confirm deletion. | The category is deleted and removed from the category tree. It is no longer selectable as a parent or for filtering. |
| TC-062 | Part Categories | Category default parameters applied to new parts | Medium | 1. Assign parameter templates to a category (via category settings).<br>2. Create a new part and assign it to that category. | The new part's **Parameters** tab pre-populates with the category's default parameter templates (empty values ready to be filled). |
| TC-063 | Part Categories | Sub-categories inherit parent category parameters | Medium | 1. Assign parameter templates to a parent category.<br>2. Create a child category.<br>3. Create a part in the child category and observe the Parameters tab. | The part in the child category inherits the parent category's parameter templates in addition to any templates defined on the child category itself. |
| TC-064 | Part Revisions | Create a revision of an existing part | High | 1. Navigate to an existing part's detail page.<br>2. Click the option to **Create Revision** (or navigate to Revisions tab → New).<br>3. Enter a unique **Revision Code** (e.g., `B`).<br>4. Click **Save**. | A revision of the part is created with the specified revision code. The revision appears in the Revisions tab. Both the original and revised part exist independently. |
| TC-065 | Part Revisions | Revision code must be unique within the same part | High | 1. Create a part revision with code `A`.<br>2. Attempt to create another revision of the same part with code `A`.<br>3. Click **Save**. | The system rejects the duplicate revision code. An error message states the revision code must be unique for this part. The duplicate revision is not created. |
| TC-066 | Part Revisions | Prevent creating a revision of a revision | High | 1. Create Part A with Revision B.<br>2. Navigate to Revision B's detail page.<br>3. Attempt to create a revision of Revision B. | The system blocks creation of a revision-of-revision. An error message explains that revisions cannot themselves be revised. |
| TC-067 | Part Revisions | Only Template parts can have variants | High | 1. Create a standard (non-Template) part.<br>2. Navigate to its detail page.<br>3. Attempt to create a variant from it. | The **Create Variant** option is not available or is disabled. Attempting to create a variant results in an error: only Template parts can have variants. |
| TC-068 | Part Revisions | Prevent circular revision reference | High | 1. Create Part A and Part B.<br>2. Set Part B as a revision of Part A.<br>3. Attempt to set Part A as a revision of Part B. | The system detects the circular reference and prevents it. An error message is displayed stating a circular revision reference is not allowed. |
| TC-069 | Part Revisions | Revision inherits key attributes from parent part | Medium | 1. Create a parent part with Assembly, Trackable, and Purchaseable attributes enabled.<br>2. Create a revision of this part.<br>3. Inspect the revision's attributes. | The revision inherits the parent's key attributes (Assembly, Trackable, Purchaseable, etc.) as defaults. These can be modified independently on the revision. |
| TC-070 | Stock Management | Add a new stock item for a part at a location | High | 1. Navigate to **Stock** → **New Stock Item** (or via Part detail → Stock tab → Add Stock).<br>2. Select a **Part**.<br>3. Enter a **Quantity**.<br>4. Select a **Stock Location**.<br>5. Click **Save**. | A new stock item is created. The part's total stock quantity increases by the entered amount. The item appears in the Stock list at the specified location. |
| TC-071 | Stock Management | Transfer stock between two locations | High | 1. Navigate to a stock item with quantity ≥ 1.<br>2. Click **Transfer**.<br>3. Select a different destination **Location**.<br>4. Enter the transfer **Quantity**.<br>5. Click **Confirm**. | Stock is transferred to the new location. The source location quantity decreases. The destination location quantity increases. Stock history records the transfer event. |
| TC-072 | Stock Management | Adjust stock quantity upward (count adjustment) | High | 1. Navigate to an existing stock item.<br>2. Click **Count** (stock count adjustment).<br>3. Enter a new quantity **higher** than current.<br>4. Click **Confirm**. | The stock quantity is updated to the new value. Stock history records the adjustment with before and after quantities. |
| TC-073 | Stock Management | Adjust stock quantity downward (count adjustment) | High | 1. Navigate to an existing stock item.<br>2. Click **Count** (stock count adjustment).<br>3. Enter a quantity **lower** than current.<br>4. Click **Confirm**. | The stock quantity is reduced to the new value. Stock history records the downward adjustment. |
| TC-074 | Stock Management | Scrap stock items with a reason | Medium | 1. Navigate to a stock item with quantity ≥ 1.<br>2. Click **Scrap**.<br>3. Enter the scrap **Quantity** and a **Reason/Note**.<br>4. Click **Confirm**. | The scrapped quantity is removed from inventory. Stock history records the scrap event with the reason. The part's total available stock decreases accordingly. |
| TC-075 | Stock Management | Stock history log records each transaction | Medium | 1. Perform a series of operations on a stock item: Add → Transfer → Count → Scrap.<br>2. Navigate to the stock item's **History** tab. | The history log lists each transaction in chronological order with the action type, quantity change, user, and timestamp. All four operations are present. |
| TC-076 | Stock Management | Assign serial numbers to a Trackable part's stock | High | 1. Navigate to a **Trackable** part.<br>2. Add a stock item with quantity `3`.<br>3. When prompted (or in the serial number field), enter serial numbers (e.g., `SN-001`, `SN-002`, `SN-003`).<br>4. Click **Save**. | Each unit is created as a separate stock item with a unique serial number. The stock list shows 3 individual items, each with its own serial number. |
| TC-077 | Stock Management | Duplicate serial number is rejected for Trackable parts | High | 1. Add stock for a **Trackable** part and assign serial number `SN-001`.<br>2. Attempt to add another stock item for the same part with serial number `SN-001`. | The system rejects the duplicate serial number. An error message states that serial number `SN-001` is already in use for this part. |
| TC-078 | Stock Management | Return stock to supplier via Return Order | Medium | 1. Navigate to an existing Purchase Order that has received stock.<br>2. Initiate a **Return Order** for a line item.<br>3. Specify the quantity to return.<br>4. Confirm the return. | The return order is created. The specified stock quantity is removed from inventory. A return reference is generated and linked to the original Purchase Order. |
| TC-079 | Build Orders | Create a Build Order for an Assembly part | High | 1. Navigate to **Build Orders** → **New Build Order**.<br>2. Select an **Assembly** part from the Part dropdown.<br>3. Enter a **Quantity** of `10`.<br>4. Set a **Target Date**.<br>5. Click **Save**. | A new Build Order is created with status *Pending*. It appears in the Build Orders list. The required component quantities (from the BOM) are calculated correctly. |
| TC-080 | Build Orders | Allocate stock to a Build Order | High | 1. Open an active Build Order with a BOM.<br>2. Click **Allocate Stock**.<br>3. For each BOM line, select available stock items and quantities.<br>4. Click **Confirm Allocation**. | Stock is allocated to the Build Order. The allocated quantities appear in the Build Order's allocation view. Available stock quantities decrease accordingly. |
| TC-081 | Build Orders | Complete a Build Order and verify output stock created | High | 1. Open a Build Order with all stock allocated.<br>2. Click **Complete Build Order**.<br>3. Confirm the action. | The Build Order status changes to *Complete*. The specified quantity of the assembly part is added to stock. A stock history entry records the build completion. |
| TC-082 | Build Orders | Cancel a Build Order and verify allocated stock is released | Medium | 1. Open an active Build Order with allocated stock.<br>2. Click **Cancel Build Order**.<br>3. Confirm cancellation. | The Build Order status changes to *Cancelled*. All previously allocated stock is released back to available inventory. |
| TC-083 | Build Orders | Build Order required quantities calculated from BOM | High | 1. Create an Assembly part with a BOM: Sub-Part A (qty 2), Sub-Part B (qty 3).<br>2. Create a Build Order for 5 assemblies.<br>3. View the **Required Quantity** column on the Build Order. | Required quantities are: Sub-Part A = 10, Sub-Part B = 15 (BOM qty × build quantity). The system calculates this automatically from the BOM. |
| TC-084 | Build Orders | Build Order cannot be created for non-Assembly part | High | 1. Navigate to **Build Orders** → **New Build Order**.<br>2. Select a **non-Assembly** part from the Part dropdown.<br>3. Attempt to save. | The system rejects the Build Order creation. An error message states that Build Orders can only be created for Assembly parts. |
| TC-085 | Purchase Orders | Create a Purchase Order for a Purchaseable part | High | 1. Navigate to **Purchase Orders** → **New Purchase Order**.<br>2. Select a **Supplier**.<br>3. Add a line item: select a **Purchaseable** part, enter **Quantity** and **Unit Price**.<br>4. Click **Save**. | A new Purchase Order is created with status *Pending*. It appears in the PO list with the correct supplier, line items, and quantities. |
| TC-086 | Purchase Orders | Receive goods against a Purchase Order line | High | 1. Open an issued Purchase Order.<br>2. Click **Receive Items**.<br>3. Select the line item and enter the **Quantity Received**.<br>4. Select a destination **Stock Location**.<br>5. Click **Confirm**. | The received quantity is added to stock at the specified location. The PO line item's received quantity updates. Stock history records the receipt event. |
| TC-087 | Purchase Orders | Partial receipt updates remaining PO quantity | High | 1. Create a PO for 10 units of a part.<br>2. Receive only 4 units (see TC-086).<br>3. View the PO line item status. | The PO line shows 4 received and 6 remaining. The PO status remains *In Progress* (not Complete). The 4 units appear in stock. |
| TC-088 | Purchase Orders | Close a fully received Purchase Order | Medium | 1. Create a PO and receive the full quantity for all line items.<br>2. Click **Close** or **Mark as Complete** on the PO.<br>3. Confirm. | The PO status changes to *Complete*. No further receiving actions can be performed on this PO. The PO remains visible in the archive/completed list. |
| TC-089 | Sales Orders | Create a Sales Order for a Salable part | High | 1. Navigate to **Sales Orders** → **New Sales Order**.<br>2. Select a **Customer**.<br>3. Add a line item: select a **Salable** part and enter **Quantity**.<br>4. Click **Save**. | A new Sales Order is created with status *Pending*. It appears in the SO list with the correct customer and line items. |
| TC-090 | Sales Orders | Allocate stock to a Sales Order line item | High | 1. Open an active Sales Order.<br>2. Click **Allocate Stock** for a line item.<br>3. Select available stock items and quantity.<br>4. Confirm allocation. | Stock is allocated to the Sales Order line. The allocated quantity is shown on the SO. Available stock quantity decreases by the allocated amount. |
| TC-091 | Sales Orders | Ship a Sales Order and verify stock is decremented | High | 1. Open a Sales Order with all line items fully allocated.<br>2. Click **Ship Order**.<br>3. Confirm the shipment. | The Sales Order status changes to *Shipped*. Allocated stock items are removed from inventory. Stock history records the shipment event with the SO reference. |
| TC-092 | Sales Orders | Cancel a Sales Order releases allocated stock | Medium | 1. Create and allocate stock to a Sales Order.<br>2. Click **Cancel Order** and confirm. | The SO is cancelled. All previously allocated stock is released back to available inventory. The SO appears in the list with a *Cancelled* status. |
| TC-093 | Parameter Templates | Create a new parameter template with name and units | Medium | 1. Navigate to **Settings** (or **Parts** → **Parameter Templates**).<br>2. Click **New Parameter Template**.<br>3. Enter **Name** (`Resistance`), **Units** (`Ω`), and **Description**.<br>4. Click **Save**. | The parameter template is created and appears in the templates list. It can now be assigned to part categories and used as a parameter on parts. |
| TC-094 | Parameter Templates | Assign a parameter template to a part category | Medium | 1. Navigate to a Part Category's settings.<br>2. Click **Add Parameter Template**.<br>3. Select an existing template from the dropdown.<br>4. Click **Save**. | The template is associated with the category. New parts created in this category automatically include this parameter template in their **Parameters** tab. |
| TC-095 | Parameter Templates | Parameter value constrained by template data type | Medium | 1. Create a parameter template with **Type** = `Number`.<br>2. Navigate to a part's **Parameters** tab.<br>3. Attempt to add a value for this template using alphabetic text (e.g., `abc`).<br>4. Click **Save**. | The system rejects the non-numeric value. An error message states the value must be a valid number per the template's data type. |
| TC-096 | Core Functional Flows | E2E: Create category → Create part → Add stock | High | 1. Create a new Part Category named `QA-Category`.<br>2. Create a new Part named `QA-Part-001` assigned to `QA-Category`.<br>3. Add a stock item of quantity 50 at a location.<br>4. Navigate to the Part's detail page and check the Stock tab. | The full flow completes without errors. The part appears in the correct category. The Stock tab shows 50 units at the specified location. |
| TC-097 | Core Functional Flows | E2E: Create part → Define BOM → Build Order → Complete | High | 1. Create an Assembly part with two BOM components.<br>2. Add sufficient stock for both components.<br>3. Create a Build Order for 5 assemblies.<br>4. Allocate stock and complete the Build Order. | Each step completes successfully. After completion, 5 units of the assembly appear in stock and component stock is reduced by the consumed amounts. |
| TC-098 | Core Functional Flows | Edit an existing part's name and verify change persists | High | 1. Navigate to a part's detail page.<br>2. Click **Edit**.<br>3. Change the **Name** field to a new unique name.<br>4. Click **Save**.<br>5. Navigate away and return to the part. | The updated name is shown on the part's detail page, in the parts list, and in any breadcrumbs. The change persists across page reloads. |
| TC-099 | Core Functional Flows | Delete a part with no stock | High | 1. Create a part with no stock entries.<br>2. Navigate to the part's detail page.<br>3. Click **Delete**.<br>4. Confirm deletion in the dialog. | The part is deleted. It no longer appears in the Parts list or in any dropdown for category/BOM references. |
| TC-100 | Core Functional Flows | Deactivate a part and confirm it is hidden from active searches | Medium | 1. Navigate to a part's detail page and click **Edit**.<br>2. Set **Active** to `False` (Inactive).<br>3. Save.<br>4. Return to the Parts list and search for the part without enabling "show inactive" filter. | The inactive part does not appear in default search results. Enabling the "Show Inactive" filter causes it to reappear with an inactive badge. |
| TC-101 | Core Functional Flows | Export parts list to CSV and verify file contents | Medium | 1. Navigate to the **Parts** list.<br>2. Apply a filter if desired.<br>3. Click **Export** (or download icon).<br>4. Select CSV format and confirm. | A CSV file downloads containing all visible columns (Name, IPN, Description, Category, etc.) for each listed part. The row count matches the on-screen count. |
| TC-102 | Core Functional Flows | E2E: Create supplier → Create PO → Receive stock | High | 1. Create a new Supplier in the system.<br>2. Create a Purchase Order from this supplier for a Purchaseable part (qty 20).<br>3. Issue the PO.<br>4. Receive 20 units to a stock location. | PO status becomes *Complete*. 20 units of the part appear in stock at the specified location. Stock history shows the receipt linked to the PO reference. |
| TC-103 | Core Functional Flows | Full Sales Order flow: create → allocate → ship → verify stock | High | 1. Ensure a Salable part has ≥ 10 units in stock.<br>2. Create a Sales Order for 10 units.<br>3. Allocate the 10 stock units to the SO.<br>4. Ship the SO. | SO status is *Shipped*. The part's stock quantity decreases by 10. Shipped items appear in stock history with the SO reference. Available stock is updated immediately. |
| TC-104 | Core Functional Flows | Part search returns correct results | High | 1. Navigate to **Parts** list.<br>2. Enter a known part name or partial IPN in the **Search** bar.<br>3. Observe results in real time. | The parts list filters to show only matching results. Search is case-insensitive and works on both Name and IPN fields. Clearing the search restores the full list. |
| TC-105 | Error Handling | Duplicate IPN rejected on part creation | High | 1. Note the IPN of an existing part (e.g., `RES-0001`).<br>2. Create a new part and set **IPN** to `RES-0001`.<br>3. Click **Save**. | The system rejects the duplicate IPN. An error message states that an IPN must be unique. The new part is not created. |
| TC-106 | Error Handling | Required field (Name) left blank on part creation | High | 1. Open the **New Part** form.<br>2. Leave the **Name** field blank.<br>3. Fill in optional fields.<br>4. Click **Save**. | The form fails validation. An inline error message adjacent to the **Name** field indicates it is required. The part is not created. |
| TC-107 | Error Handling | Part name exceeds maximum allowed length | Medium | 1. Open the **New Part** form.<br>2. Enter a **Name** that exceeds the maximum character limit (typically 250 characters).<br>3. Click **Save**. | The system rejects the overly long name. An error message states the name exceeds the maximum length. No part is created. |
| TC-108 | Error Handling | Invalid or non-existent category reference on part creation | Medium | 1. Attempt to create a part via the API (or manipulated form) with a non-existent category ID.<br>2. Submit the form. | The system returns a validation error. The part is not created. The error message indicates the category does not exist. |
| TC-109 | Error Handling | Inactive part cannot be used in a new stock entry | Medium | 1. Mark a part as **Inactive**.<br>2. Navigate to **Stock** → **New Stock Item**.<br>3. Attempt to select the inactive part from the Part dropdown.<br>4. Try to save. | The inactive part either does not appear in the Part dropdown (filtered out) or produces an error when selected, preventing the stock entry from being saved. |
| TC-110 | Error Handling | Delete a part with existing stock is blocked | High | 1. Create a part with at least one stock entry.<br>2. Navigate to the part's detail page.<br>3. Click **Delete** and confirm. | The system blocks the deletion. An error message states the part cannot be deleted while it has stock entries. The part remains intact. |
| TC-111 | Error Handling | Delete a category containing parts is blocked | High | 1. Navigate to a Part Category that has at least one part assigned.<br>2. Click **Delete** on the category and confirm. | Deletion is prevented. An error message states the category cannot be deleted while parts are assigned to it. The category and its parts remain unchanged. |
| TC-112 | Error Handling | Add BOM item to a non-Assembly part is blocked | High | 1. Navigate to a part that does **not** have the Assembly attribute enabled.<br>2. Attempt to access the BOM tab or add a BOM line item. | The BOM tab is inactive or not present. Attempting to add a BOM item returns an error stating this part is not an Assembly. |
| TC-113 | Error Handling | Circular BOM reference is prevented | High | 1. Create Part A (Assembly) with Part B as a BOM component.<br>2. Enable Assembly on Part B.<br>3. Attempt to add Part A as a BOM component of Part B. | The system detects the circular reference and blocks the addition. An error message states that adding Part A would create a circular BOM dependency. |
| TC-114 | Error Handling | BOM line quantity of zero is rejected | High | 1. Navigate to an Assembly part → **BOM** tab → **Add BOM Item**.<br>2. Select a sub-part.<br>3. Enter **Quantity** as `0`.<br>4. Click **Save**. | The system rejects the entry. An error message states the quantity must be greater than zero. The BOM line item is not added. |
| TC-115 | Error Handling | BOM line quantity as negative number is rejected | High | 1. Navigate to an Assembly part → **BOM** tab → **Add BOM Item**.<br>2. Select a sub-part.<br>3. Enter **Quantity** as `-1`.<br>4. Click **Save**. | The system rejects the negative quantity. An error message states the quantity must be a positive number. |
| TC-116 | Error Handling | Upload unsupported file type as attachment is rejected | Medium | 1. Navigate to a part's **Attachments** tab.<br>2. Click **Upload Attachment**.<br>3. Select a file type not on the allowed list (e.g., `.exe`).<br>4. Attempt to upload. | The system rejects the file. An error message states the file type is not allowed. The attachment is not stored. |
| TC-117 | Error Handling | Session timeout after inactivity redirects to login | Medium | 1. Log in and remain idle for the session timeout period (check settings for duration).<br>2. After timeout, attempt to perform any action (e.g., navigate to Parts). | The session is invalidated. The user is redirected to the login page. An optional message may state the session has expired. |
| TC-118 | Error Handling | Duplicate revision code within same part is rejected | High | 1. Create Part A with revision code `A`.<br>2. Attempt to create a second revision of Part A with code `A`. | The system rejects the duplicate revision code. An error message states revision codes must be unique per part. |
| TC-119 | Error Handling | Creating a variant from a non-Template part is blocked | High | 1. Navigate to a standard (non-Template) part's detail page.<br>2. Attempt to create a variant. | The Create Variant option is absent or disabled. If forced, an error states only Template parts can have variants. |
| TC-120 | Error Handling | Stock transfer to a non-existent location is rejected | Medium | 1. Navigate to a stock item.<br>2. Click **Transfer** and attempt to enter or select an invalid location.<br>3. Confirm. | The system rejects the transfer. An error message states the destination location does not exist or is invalid. The stock item remains at its original location. |
| TC-121 | UI Validation | Login page layout and field labels render correctly | Medium | 1. Navigate to `https://demo.inventree.org/web/login`.<br>2. Observe the page layout, field labels, and button text. | The login page displays: **Username** label, **Password** label, **Login** button. The page title and logo/branding are visible. No layout-breaking CSS issues are present. |
| TC-122 | UI Validation | Part creation form field labels and placeholders are correct | Medium | 1. Open the **New Part** form.<br>2. Observe all field labels, placeholder text, and help icons. | All fields have descriptive labels. Required fields are clearly marked (asterisk or colour). Placeholder text gives example values. No misspellings in labels. |
| TC-123 | UI Validation | Boolean attribute toggles change state visually | Medium | 1. Open the **New Part** form.<br>2. Click each Boolean attribute toggle (Assembly, Trackable, etc.) to enable.<br>3. Click again to disable. | Each toggle visually changes state (e.g., grey → green for enabled, green → grey for disabled). The aria-checked attribute reflects the current state. |
| TC-124 | UI Validation | Mandatory fields are visually distinguished | Medium | 1. Open the **New Part** form.<br>2. Observe the visual distinction of required vs optional fields. | Required fields are marked with an asterisk (`*`) or displayed with a different colour/border compared to optional fields. The distinction is clear and consistent. |
| TC-125 | UI Validation | Search bar on parts list returns matching results in real-time | High | 1. Navigate to the **Parts** list.<br>2. Type a partial part name (e.g., `res`) into the search bar.<br>3. Observe the results as you type. | The parts list filters in real-time (or on pressing Enter) to show matching parts. The filter is applied correctly without requiring a page reload. |
| TC-126 | UI Validation | Pagination controls work on parts list | Medium | 1. Ensure enough parts exist to span multiple pages (e.g., > 25).<br>2. Navigate to the **Parts** list.<br>3. Click the **Next Page** button.<br>4. Click **Previous Page**. | Next page shows the second set of results. Previous page returns to the first set. The current page indicator updates correctly. Page size selector (if present) changes the number of rows. |
| TC-127 | UI Validation | Column sorting on parts list table | Medium | 1. Navigate to the **Parts** list.<br>2. Click the **Name** column header once, then again. | Clicking once sorts parts ascending by Name (A→Z). Clicking again sorts descending (Z→A). Sort indicator (arrow) changes direction accordingly. |
| TC-128 | UI Validation | Responsive layout at 1280 × 800 viewport | Low | 1. Set the browser viewport to 1280 × 800 pixels.<br>2. Navigate through: login page, Parts list, Part detail, Category view, New Part form. | All pages render without horizontal scroll bars. Text, buttons, and form fields are not clipped or overlapping. The layout is usable at this resolution. |
| TC-129 | UI Validation | Page title and browser tab title reflect current page | Low | 1. Navigate to: the login page, the Parts list, a Part detail page, the Build Orders list.<br>2. Check the browser tab title and any `<h1>` or page headings at each location. | Browser tab title and on-page heading update to reflect the current page (e.g., *InventTress — Parts*, *InventTress — Build Orders*). |
| TC-130 | UI Validation | Empty state message shown when category has no parts | Medium | 1. Create a new Part Category with no parts assigned.<br>2. Navigate to that category and view its parts list. | An empty state message (e.g., *"No parts found in this category"*) is displayed instead of an empty table. An action button to create a new part may also be shown. |
| TC-131 | UI Validation | Loading spinner displays during data fetch operations | Medium | 1. On a slow connection (or with throttling enabled in DevTools), navigate to the Parts list or open a part detail page.<br>2. Observe the loading state. | A loading spinner or skeleton screen is displayed while data is being fetched from the server. Once loaded, the spinner disappears and data appears. |
| TC-132 | UI Validation | Confirmation dialog appears before destructive actions | High | 1. Navigate to a Part and click **Delete**.<br>2. Observe the dialog that appears. | A confirmation dialog/modal appears asking the user to confirm the deletion. The dialog includes the part name, a **Confirm** button, and a **Cancel** button. Clicking Cancel aborts the action. |
| TC-133 | UI Validation | Success toast notification appears after create/update/delete | Medium | 1. Create a new Part.<br>2. Edit an existing Part's name.<br>3. Delete a Part with no stock. | After each operation, a temporary success notification (toast/snackbar) appears at the top or bottom of the screen confirming the action (e.g., *"Part created successfully"*). It disappears automatically. |
| TC-134 | UI Validation | Form retains field values after a failed validation submission | Medium | 1. Open the **New Part** form.<br>2. Fill in **Name**, **IPN**, **Description**, and **Keywords**.<br>3. Deliberately leave a required field blank or enter an invalid value.<br>4. Click **Save**. | The form is not cleared after the failed submission. All previously entered valid field values are retained so the user only needs to correct the invalid field(s). |
| TC-135 | UI Validation | Inline error messages displayed adjacent to the invalid field | High | 1. Open the **New Part** form.<br>2. Submit without filling in **Name**.<br>3. Observe where the error message appears. | The error message (e.g., *"This field is required"*) appears directly beneath or beside the **Name** field — not as a generic page-level banner. The field may also be highlighted with a red border. |

---

## Detailed Test Cases

> The following sections expand each test case with full preconditions, steps, expected result, and pass criteria.

---

### TC-001 · Successful login with valid credentials
**Area:** Authentication | **Priority:** High

**Preconditions:** User account exists in InventTress with a known username and password. Application is accessible at `https://demo.inventree.org`.

**Steps:**
1. Navigate to `https://demo.inventree.org/web/login`.
2. Enter a valid **Username** (e.g., `admin`).
3. Enter the corresponding valid **Password**.
4. Click the **Login** button.

**Expected Result:** User is redirected to the application home/dashboard page. The username or user avatar is visible in the top navigation bar. No error messages are displayed. A valid session cookie is set.

**Pass Criteria:** Dashboard loads within 5 seconds; authenticated user indicator visible; URL is no longer the login page.

---

### TC-002 · Login rejected with incorrect password
**Area:** Authentication | **Priority:** High

**Preconditions:** Application is accessible. A valid user account exists.

**Steps:**
1. Navigate to the login page.
2. Enter a valid **Username**.
3. Enter a deliberate **incorrect** password (e.g., `wrongpassword123`).
4. Click **Login**.

**Expected Result:** Login is rejected. An inline error message such as *"Please enter a correct username and password. Note that both fields may be case-sensitive."* is displayed beneath the form. The user remains on the login page. No session cookie is issued.

**Pass Criteria:** Error message visible; URL remains the login URL; no authenticated session.

---

### TC-003 · Login rejected with empty Username
**Area:** Authentication | **Priority:** High

**Preconditions:** Login page is loaded.

**Steps:**
1. Leave the **Username** field completely blank.
2. Enter any value in the **Password** field.
3. Click **Login**.

**Expected Result:** Browser HTML5 validation or server-side validation prevents submission. An error indicating the username is required is shown adjacent to the field. The user remains on the login page.

---

### TC-004 · Login rejected with empty Password
**Area:** Authentication | **Priority:** High

**Preconditions:** Login page is loaded.

**Steps:**
1. Enter a valid **Username**.
2. Leave the **Password** field blank.
3. Click **Login**.

**Expected Result:** Validation error displayed for the password field. Submission is blocked. The user remains on the login page.

---

### TC-005 · Login rejected when both fields are empty
**Area:** Authentication | **Priority:** High

**Preconditions:** Login page is loaded with both fields empty.

**Steps:**
1. Leave both **Username** and **Password** blank.
2. Click **Login**.

**Expected Result:** Validation errors for both fields are shown simultaneously. Form is not submitted.

---

### TC-006 · Successful logout redirects to login page
**Area:** Authentication | **Priority:** High

**Preconditions:** User is authenticated and on any page within the application.

**Steps:**
1. Click the user avatar or profile dropdown in the top navigation bar.
2. Select **Logout** from the menu.

**Expected Result:** Session is terminated. The user is redirected to the login page (`/web/login`). Attempting to navigate directly to any protected URL (e.g., `/web/part/`) redirects back to the login page.

---

### TC-007 · Session persists after page refresh
**Area:** Authentication | **Priority:** Medium

**Preconditions:** User is logged in and on any internal page.

**Steps:**
1. Navigate to the **Parts** list.
2. Press **F5** (or use the browser reload button).

**Expected Result:** The page reloads successfully. The user remains authenticated — the nav bar still shows the user avatar/name. No redirect to the login page occurs.

---

### TC-008 · Unauthenticated access redirects to login
**Area:** Authentication | **Priority:** High

**Preconditions:** No active session (fresh browser or after logout).

**Steps:**
1. Enter `https://demo.inventree.org/web/part/` directly in the browser address bar.
2. Press **Enter**.

**Expected Result:** The application redirects to the login page. The original URL may be preserved as a `?next=` query parameter so the user is redirected there after login.

---

### TC-009 · Password field masks characters
**Area:** Authentication | **Priority:** Medium

**Preconditions:** Login page is open.

**Steps:**
1. Click the **Password** input field.
2. Type any characters.
3. Observe the display of those characters.

**Expected Result:** Characters appear as bullet dots (`•••`) or asterisks, not as plain text. If a show/hide toggle (eye icon) exists: clicking it temporarily reveals the password in plain text; clicking again re-masks the characters.

---

### TC-010 · Post-login redirect honours original URL
**Area:** Authentication | **Priority:** Medium

**Preconditions:** User is not logged in.

**Steps:**
1. Navigate directly to `https://demo.inventree.org/web/part/5/`.
2. Observe that the login page opens with `?next=/web/part/5/` in the URL.
3. Enter valid credentials and click **Login**.

**Expected Result:** After successful authentication, the user is redirected to `/web/part/5/` — the originally requested page — not the generic dashboard.

---

### TC-015 · Create part with required fields only
**Area:** Part Creation | **Priority:** High

**Preconditions:** User is logged in. At least one Part Category exists.

**Steps:**
1. Navigate to **Parts** → click **New Part** (or **+** icon).
2. Enter a unique value in the **Name** field (e.g., `QA-TestPart-001`).
3. Leave all optional fields (IPN, Description, Category, etc.) blank.
4. Click **Save** / **Create**.

**Expected Result:** The part is created successfully. The system navigates to the new part's detail page. The part appears in the Parts list. No validation errors are shown. Default Boolean attributes (Assembly = False, Trackable = False, etc.) reflect the system defaults.

---

### TC-016 · Create part with all optional fields populated
**Area:** Part Creation | **Priority:** High

**Preconditions:** At least one Part Category and at least one Unit of Measure exist.

**Steps:**
1. Navigate to **Parts** → **New Part**.
2. Fill in: **Name** (`QA-Full-001`), **IPN** (`QA-IPN-001`), **Description** (`Full field test part`), **Category** (select existing), **Keywords** (`test qa resistor`), **Link** (`https://example.com`), **Units** (`pcs`), **Notes** (`Created for QA testing`).
3. Enable: **Assembly**, **Component**, **Trackable**, **Purchaseable**, **Salable**.
4. Click **Save**.

**Expected Result:** Part is created with every entered value persisted accurately. The detail page reflects all fields. No data is truncated or lost. All enabled Boolean attributes show as active on the detail page.

---

### TC-055 · Create a root-level part category
**Area:** Part Categories | **Priority:** High

**Preconditions:** User is logged in.

**Steps:**
1. Navigate to **Parts** → **Categories** (or the category management section).
2. Click **New Category**.
3. Enter **Name**: `QA-Root-Category`.
4. Enter **Description**: `Root category for QA testing`.
5. Leave **Parent Category** empty.
6. Click **Save**.

**Expected Result:** The new root-level category is created and appears at the top level of the category tree. It has no parent. It is selectable as a category when creating new parts.

---

### TC-056 · Create a child category under an existing category
**Area:** Part Categories | **Priority:** High

**Preconditions:** At least one root category exists (e.g., from TC-055).

**Steps:**
1. Navigate to **Parts** → **Categories** → **New Category**.
2. Enter **Name**: `QA-Child-Category`.
3. Set **Parent Category** to `QA-Root-Category`.
4. Click **Save**.

**Expected Result:** The child category is created and appears nested under `QA-Root-Category` in the category tree. Parts assigned to `QA-Child-Category` are also visible when browsing `QA-Root-Category`.

---

### TC-064 · Create a revision of an existing part
**Area:** Part Revisions | **Priority:** High

**Preconditions:** An existing part exists. Revision functionality is enabled in system settings.

**Steps:**
1. Navigate to an existing part's detail page (e.g., `QA-Part-001`).
2. Click the **Create Revision** option (or go to **Revisions** tab → **New Revision**).
3. Enter **Revision Code**: `B`.
4. Optionally enter a revision **Description**.
5. Click **Save**.

**Expected Result:** A revision of the part is created with revision code `B`. The revision appears in the **Revisions** tab of the original part. The revised part appears as a separate entity in the parts list with its revision code shown. Both the original and revised part coexist independently.

---

### TC-065 · Revision code must be unique within the same part
**Area:** Part Revisions | **Priority:** High

**Preconditions:** Part `QA-Part-001` has a revision with code `A`.

**Steps:**
1. Navigate to `QA-Part-001`'s Revisions tab.
2. Attempt to create another revision with code `A`.
3. Click **Save**.

**Expected Result:** The system rejects the duplicate revision code. An error message (e.g., *"Revision code 'A' already exists for this part"*) is displayed. No duplicate revision is created.

---

### TC-079 · Create a Build Order for an Assembly part
**Area:** Build Orders | **Priority:** High

**Preconditions:** An Assembly part exists with a validated BOM. Sufficient component stock is available.

**Steps:**
1. Navigate to **Build Orders** → **New Build Order**.
2. Select an **Assembly** part from the Part dropdown.
3. Enter **Quantity**: `10`.
4. Set a **Target Date** (future date).
5. Optionally add a **Reference** and **Notes**.
6. Click **Save**.

**Expected Result:** A new Build Order is created with status *Pending*. The Build Order appears in the Build Orders list. Required component quantities are automatically calculated from the BOM (BOM qty × 10). The reference number is assigned.

---

### TC-085 · Create a Purchase Order for a Purchaseable part
**Area:** Purchase Orders | **Priority:** High

**Preconditions:** At least one Supplier and one Purchaseable part exist.

**Steps:**
1. Navigate to **Purchase Orders** → **New Purchase Order**.
2. Select a **Supplier** from the dropdown.
3. Add a line item: select a **Purchaseable** part, enter **Quantity** `20`, **Unit Price** `1.50`.
4. Set a **Target Date**.
5. Click **Save**.

**Expected Result:** A new Purchase Order is created with status *Pending*. It appears in the PO list with the correct supplier, line item, total value (20 × 1.50 = 30.00), and date. The PO reference number is generated automatically.

---

### TC-089 · Create a Sales Order for a Salable part
**Area:** Sales Orders | **Priority:** High

**Preconditions:** At least one Customer and one Salable part with stock exist.

**Steps:**
1. Navigate to **Sales Orders** → **New Sales Order**.
2. Select a **Customer**.
3. Add a line item: select a **Salable** part, enter **Quantity** `5`, **Unit Price** `10.00`.
4. Set a **Target Date**.
5. Click **Save**.

**Expected Result:** A new Sales Order is created with status *Pending*. It appears in the SO list with the correct customer, line item, and total value (5 × 10.00 = 50.00). The SO reference number is auto-generated.

---

### TC-096 · E2E — Create category → Create part → Add stock
**Area:** Core Functional Flows | **Priority:** High

**Preconditions:** User is logged in. A Stock Location exists.

**Steps:**
1. Create a new Part Category: `E2E-Category`.
2. Create a new Part: `E2E-Part-001` assigned to `E2E-Category`, with Component and Purchaseable enabled.
3. Navigate to the part's **Stock** tab and click **Add Stock**.
4. Enter Quantity: `100`, Location: any available location.
5. Click **Save**.
6. Verify the Part detail → Stock tab.

**Expected Result:** All three steps complete without errors. The part appears in `E2E-Category`. The Stock tab shows 100 units at the selected location. The part's overview shows the total stock as 100.

---

### TC-097 · E2E — Create part → BOM → Build Order → Complete
**Area:** Core Functional Flows | **Priority:** High

**Preconditions:** User is logged in. A Stock Location exists with available stock for component parts.

**Steps:**
1. Create an Assembly part: `E2E-Assembly-001`.
2. Create two Component parts: `E2E-Comp-A` and `E2E-Comp-B`, each with 50 units in stock.
3. Add BOM items to `E2E-Assembly-001`: Comp-A (qty 2), Comp-B (qty 3).
4. Validate the BOM.
5. Create a Build Order for `E2E-Assembly-001` with Quantity `5`.
6. Allocate stock (10 × Comp-A, 15 × Comp-B).
7. Complete the Build Order.

**Expected Result:** Build Order status becomes *Complete*. 5 units of `E2E-Assembly-001` appear in stock. `E2E-Comp-A` stock reduces by 10; `E2E-Comp-B` stock reduces by 15. Stock history records the build completion.

---

### TC-105 · Duplicate IPN rejected on part creation
**Area:** Error Handling | **Priority:** High

**Preconditions:** A part with IPN `QA-IPN-DUP` exists.

**Steps:**
1. Navigate to **Parts** → **New Part**.
2. Enter any unique **Name**.
3. Enter **IPN**: `QA-IPN-DUP` (the existing IPN).
4. Click **Save**.

**Expected Result:** The system rejects the part creation. An error message is displayed adjacent to the IPN field stating the IPN must be unique. The new part is not created. The existing part is unaffected.

---

### TC-110 · Delete a part with existing stock is blocked
**Area:** Error Handling | **Priority:** High

**Preconditions:** A part with at least one stock entry exists.

**Steps:**
1. Navigate to the part's detail page.
2. Click **Delete** / **Actions** → **Delete Part**.
3. Confirm the deletion in the dialog.

**Expected Result:** Deletion is blocked. An error message is displayed stating *"Cannot delete part: stock items exist"* (or equivalent). The part and its stock entries remain intact.

---

### TC-113 · Circular BOM reference is prevented
**Area:** Error Handling | **Priority:** High

**Preconditions:** Part A is an Assembly. Part B is also an Assembly.

**Steps:**
1. Add Part B as a BOM component of Part A.
2. Navigate to Part B's **BOM** tab.
3. Attempt to add Part A as a BOM component of Part B.
4. Click **Save**.

**Expected Result:** The system detects the circular reference and prevents the save. An error message states that adding Part A would create a circular BOM dependency (A → B → A). The BOM for Part B is unchanged.

---

### TC-132 · Confirmation dialog appears before destructive actions
**Area:** UI Validation | **Priority:** High

**Preconditions:** User is logged in. A deletable part (no stock) exists.

**Steps:**
1. Navigate to a Part's detail page.
2. Click **Delete** (or Actions → Delete).
3. Observe the dialog/modal that appears.
4. Click **Cancel** on the dialog.

**Expected Result:** A modal confirmation dialog appears showing the part name and asking for confirmation. It includes a **Confirm** / **Delete** button and a **Cancel** button. Clicking **Cancel** closes the dialog without deleting the part. The part remains in the system.

---

### TC-135 · Inline error messages displayed adjacent to the invalid field
**Area:** UI Validation | **Priority:** High

**Preconditions:** User has the **New Part** form open.

**Steps:**
1. Leave the **Name** field blank.
2. Enter all other optional fields.
3. Click **Save**.
4. Observe the placement of the error message.

**Expected Result:** The error message (e.g., *"This field is required"* or *"Name cannot be blank"*) appears directly beneath or beside the **Name** field, not as a generic top-of-page banner. The **Name** field border or label may be highlighted in red to draw attention. No other valid field values are cleared.

---

*End of InventTress UI / Manual Test Cases — 135 test cases across 14 areas.*
