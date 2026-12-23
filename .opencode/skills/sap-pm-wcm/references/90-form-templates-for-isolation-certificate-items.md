# Form Templates for Isolation Certificate Items
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

For isolation certificate items, the following template is available:

Output Type

Form Template

Email Template

ISOLATION\_CERTIFICATE\_ITEM

ASM\_ISLTN\_CERTIFICATE\_ITEM

ASM\_ISLTN\_CERTIFICATE\_ITEM

## <a id="_Toc229173515"></a>Customizing Details

The following Customizing must be configured before using the form template:

- 
	- You can define output types under Cross\-Application Components  Output Control  Define Output Types  or via SM30 and the view APOC\_I\_OUTP\_TYPV\. Choose Application Object Type: ISOLATION\_CERTIFICATE\_ITEM and Output Type: ISOLATION\_CERTIFICATE\_ITEM\.
	- You can assign form templates under Cross\-Application Components  Output Control  Assign Form Templates  or via SM30 and the view APOC\_C\_FORMV\. Choose Application Object Type: ISOLATION\_CERTIFICATE\_ITEM, Output

Type: ISOLATION\_CERTIFICATE\_ITEM, Form Type: Output Forms \(Gateway interface\), and Form Template ID:

ASM\_ISLTN\_CERTIFICATE\_ITEM\.

- 
	- You can assign email templates under Cross\-Application Components  Output Control  Assign Email Templates  or via SM30 and the view APOC\_C\_EMAILTV\. Choose Application Object Type: ISOLATION\_CERTIFICATE\_ITEM, Output Type: ISOLATION\_CERTIFICATE\_ITEM, and Email Template ID: ASM\_ISLTN\_CERTIFICATE\_ITEM\.
