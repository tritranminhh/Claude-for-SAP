# Output Management for Isolation Certificate
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

As an administrator, you can define when and how to issue an output in the Output Parameter Determination app\. With this app, you set output rules for the Isolation Certificate object\. The application provides the following options:

- 
	- Display a list of output items issued for an isolation certificate\.
	- Assign the output type\.
	- Choose the printer settings and the form \(PDF\) template used for your output items\.
	- Create your own form template consisting of a custom layout of the output PDF and the fields in the standard form data provider\.
	- Preview output items \(for example, the PDF of a job card\)\.
	- Send output and resend output\.

The various determination steps to configure output are as below:

- 
	- Output Type: In the Output Type determination step, you define business rules that control the type of output to be issued for each maintenance order\. The supported output types are:

 ISOLATION\_CERTIFICATE\_HEADER

 ISOLATION\_CERTIFICATE\_ITEM

The dispatch time supported for all the above types are immediate and scheduled\. If the dispatch time is set as scheduled, you need to set up jobs to send the output items\.

- 
	- Printer Settings: In the Printer Settings determination step, define the print queue to be used and the number of copies that should be printed\.
	- Channel: In the Channel determination step, choose a channel to define how to issue the output\. Print an email channels are supported\.
	- Form Template: The form template defines the layout and content of the PDF document that is to be created for print and email attachments\. You create your own form template and assign it to the output type\.
	- Receiver: The receiver is required to determine the recipient address\. As the recipient address is a mandatory entry, you must create at least an entry with the role XX\.
	- Output Relevance: Output relevance defines the conditions that must be met for the output to be issued\.

 Note

- 
	- 
		- Extend Adobe Output Forms for Maintenance Orders: Key users can extend the Adobe output forms for maintenance orders according to the business needs\. The forms can be extended using the Adobe LiveCycle Designer with standard SAP fields available in the data connection of the form\. For more information about how to edit form layouts with the Adobe LiveCycle Designer, see [SAP Netweaver](https://help.sap.com/nw)\. Choose SAP NetWeaver 7\.5 and then UI Technologies in SAP NetWeaver  SAP Interactive Forms by Adobe  Enabling Form\-Based Processing of Business Data  Providing Output Forms and Interactive Oﬄine Forms  Defining Form Templates  Defining the Layout of a Form Template 

Creating Layouts with Adobe LiveCycle Designer  \.

- 
	- 
		- Application Condition Parameters: You can use several attributes as condition parameters such as Order Type, Location Plant and so on\.

## <a id="_Toc229173511"></a>Related Information

[Configuring SAP S/4HANA Output Control](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e72f747389b340229f7fa343975bfa57/cdd1576869b644ae8a225f3849ed7a4e.html?locale=en-US&state=PRODUCTION&version=2025.001)
