# Create a Condition
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/fc1164a454ef4f218eb7d4e8de93ddc0.html?locale=en-US&version=202510.001

Define conditions to make them available in the Manage Workflows app.

## Procedure

1. Start transaction SWDD\_SCENARIO, open your workflow scenario, and go to the **Conditions** tab.
2. To create a new condition, choose the **Create New Entry** button.
3. Enter a **Unique Name**, a **Short Text**, and a **Description**.
4. To use the condition at the workflow start, set the **Start condition** flag.
5. To use a parameter in the condition, add it in the table. Enter the parameter name, short text, description, data type and
   whether the parameter is mandatory.
   - You can create 2 parameters. If the input is required, then set mandatory flag. Only create parameters that you really need.
   - Start conditions can only use importing and changing parameters of the workflow container.
   - Only parameters defined with data elements that refer to one of these domains: XSDBOOLEAN, BOOLE, XFLAG, or XFELD
     are exposed as boolean.
   - Length restrictions or decimal places are not supported by the XML conversion.
   - Validation for `xs:integer`l only allows values with up to 9 digits
     (-2147483648 to 2147483647).
   - Validation for `xs:long` only allows values with up to 15 digits
     (-999999999999999 to 999999999999999).
   - Parameter values mapped to an `xs:string` are converted to upper case if
     lowercase is not set to true in the domain and no value help is attached to the parameter.
   - The following conversions are supported:

     | ABAP Type | XSD Data Type |
     | --- | --- |
     | T | xs:time |
     | s | xs:integer |
     | P | xs:integer (if decimals = 0 and up to 9 digits)  xs:long (if decimals = 0)  xs:decimal (if decimals > 0) |
     | N | xs:integer |
     | I | xs:integer |
     | F | xs:decimal (integer digits up to 53 and decimal digits up to 8) |
     | e | xs:integer |
     | D | xs:date |
     | C (domains XSDBOOLEAN, SWFXST\_BOOLEAN, XFLAG, XFELD, BOOLE) | xs:boolean |
     | xs:string | xs:string |
     | b | xs:integer |
     | all others | xs:string |
     | a | xs:integer |
     | 8 | xs:long |
6. Choose **Continue**.
7. To define expressions, choose **Edit Condition**, then double-click the element to define.
8. In the same popup, define the operator for the condition.
   - Combining several conditions is supported by logical operators and parentheses.
   - In conditions, you can combine the filtering on parameters and constants.
9. Choose **Confirm** on the popup, then choose **Save**.
