# Automatic Template Determination
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173544"></a>Use

The program Mass Generation of Permit to Work Objects allows you to determine that the system should select the appropriate work permit templates for each maintenance order automatically based on the template assignments you have maintained for matching combinations of order type, planning plant, technical object, and task list\.

## <a id="_Toc229173545"></a>Prerequisites

To use the automatic template determination, you need to perform the following steps:

1. Define the template determination logic by implementing the Business Add\-In BADI\_PTW\_DTMN\_TEMPLATES \(BAdI: Template Determination for Generation of Work Permits\)\. You can find this BAdI in Customizing for Plant Maintenance and Customer Service under Work Clearance Management  Permit to Work  Enhancements \. SAP provides an example implementation with a predefined determination logic\. The BAdI allows you to create diﬀerent implementations depending on the planning plant\.
2. Assign work permit templates to specific combinations of planning plant, technical object, task list, and order type using the mapping table in transaction PTWDTMNTMPL or through the corresponding Fiori tile, which provides an alternative entry point for maintaining these template assignments\.

The program can then select the appropriate templates for each order by comparing the entries in the mapping table with the relevant order details\. The system uses the determination logic you have implemented to identify matching entries for each order\.

## <a id="_Toc229173546"></a>Example

The following example illustrates how the system selects templates for several orders from the mapping table based on the determination logic that is defined in the example implementation of the BAdI\.

### <a id="_Toc229173547"></a>Determination Logic

You have created a BAdI implementation for planning plant 0001 by copying the example implementation and maintaining the value 0001 for filter IWERK\. The example implementation uses the following logic to select the relevant templates for each order from the mapping table:

1. The system selects the templates that are assigned to entries with the same combination of planning plant, technical object, task list, and order type\.
2. If no matching entry is found, the system selects the templates that are assigned to entries with the same combination of planning plant, technical object, and task list\. The column for the order type must be empty in these entries\.
3. If no matching entry is found, the system selects the templates that are assigned to entries with the same combination of planning plant and technical object\. The columns for the order type and task list must be empty in these entries\.
4. If no matching entry is found, the system does not generate a work permit for the relevant order\.

 Note

- 
	- If an order matches several entries or if diﬀerent work permit templates are assigned to entries with identical combinations of order details, the system will create one work permit based on each identified template for the relevant order\.
	- The system only considers technical objects in the order header\.

### <a id="_Toc229173548"></a>Template Assignments

You have maintained entries with the following details in the mapping table:

| Planning Plant | Technical Object | Technical Object Type | Task List Type | Task List Group | Group Counter | Order Type | Work Permit Template |
|---|---|---|---|---|---|---|---|
| 0001 | EQ\-1 | Equipment | E | 1 | 1 | PM01 | 200000001 |
| 0001 | EQ\-1 | Equipment | E | 1 | 1 | PM01 | 200000002 |
| 0001 | FLOC\-1 | Functional Location | T | 1 | 1 | PM01 | 200000003 |
| 0001 | EQ\-1 | Equipment | E | 1 | 1 | | 200000004 |
| 0001 | EQ\-1 | Equipment | | | | | 200000005 |

### <a id="_Toc229173549"></a>Template Selection

The following work permit templates will be selected for each maintenance order when you execute the program:

| Maintenance Order | Relevant Order Details | Created Work Permits |
|---|---|---|
| Order 1 | Planning Plant: 0001 Equipment: EQ\-1 Task List: E/1/1 Order Type: PM01 | The system creates two work permits based on the templates 200000001 and 200000002\. |
| Order 2 | Planning Plant: 0001 Functional Location: FLOC\-1 Equipment: EQ\-1 Task Lists: E/1/1 T/1/1 Order Type: PM01 | The system creates three work permits based on the templates 200000001, 200000002, and 200000003\. |
| Order 3 | Planning Plant: 0001 Equipment: EQ\-1 Task List: E/1/1 Order Type: PM02 | The system creates one work permit based on the template 200000004\. |
| Order 4 | Planning Plant: 0001 Equipment: EQ\-1 Task List: A/1/1 Order Type: PM02 | The system creates one work permit based on the template 200000005\. |
| Order 5 | Planning Plant: 0001 Functional Location: FLOC\-1 Task List: T/1/1 Order Type: PM02 | The system does not create any work permits\. |
