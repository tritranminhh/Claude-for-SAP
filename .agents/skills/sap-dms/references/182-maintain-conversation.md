# Maintain Conversation
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/ae8bb1519668a04fe10000000a44538d.html?locale=en-US&version=2025.001

## Prerequisites

You display the original application file with the integrated viewer in the standard SAP system.

**See also:** [SAP 3D Visual Enterprise Viewer for Displaying Original Applicat](179-sap-3d-visual-enterprise-viewer-for-displaying-original-appl.md)

**Create Conversation**

You can create a conversation from the **Collaboration**window.

> **Note**
>
> In the **Collaboration**window, the entry **Conversation** appears when at least one conversation exists for an original application file.
> You see a list of all existing conversations in the **Collaboration** window.

Redlining functions are done using the active conversation. The system determines the selected conversation as the active conversation.

****Creating Conversations Using the Collaboration Window****

The **Collaboration**window is active if you display the original application file with the integrated viewer and click on.

**See also:** [SAP 3D Visual Enterprise Viewer for Displaying Original Applicat](179-sap-3d-visual-enterprise-viewer-for-displaying-original-appl.md)

1. In the collaboration window, click on.

   The **Create Conversation** dialog box appears. The system creates a new conversation.
2. Enter a conversation name in the dialog box, and choose **OK**.

   The remainder of the procedure depends on whether you have redlining categories maintained for your enterprise in Customizing.
3. Create comments or shapes using the Collaboration toolbar.

   - You can add a text, for example:

     - Choose and click on the spot where you want to add the text.

       A dialog box appears for entering text.
     - Enter the text and choose**OK**.

       The system closes the dialog box and positions the comment box where you have clicked.
   - You can add a shape, for example:

     Choose and click on the spot where you want to add the shape.

     The system positions the shape where you have clicked.
4. Save the conversation using

   The dialog box **Redlining Categories** appears.

|  |  |
| --- | --- |
| **Redlining Categories Maintained** | **Procedure** |
| Engineering | The dialog box **Redlining categories**appears where the categories are listed that are maintained in your enterprise.  Double-click on the **Engineering** category and the system assigns the new conversation that is to be created to this category. |
| Production | The dialog box **Redlining categories**appears where the categories are listed that are maintained in your enterprise.  Double-click on the **Production** category and the system assigns the new conversation that is to be created to this category. |

**Change Conversation**

You display the original application file with the integrated viewer in the standard SAP system.

1. Choose.

   You see a list of all existing conversations.
2. Choose the desired conversation to see the comments and shapes added in the conversation.

   The Collaboration window contains all the functions you can use in the current processing situation, such as:

   - Enter a new text.

     Choose and click on the spot where you want to add the text.

     A dialog box appears for entering text.

     Enter the text and choose**OK**.

     The system closes the dialog box and positions the comment box where you have clicked.
   - Enter a new shape

     Choose and click on the spot where you want to add the shape.

     The system positions the shape where you have clicked.
3. Save the changes made to the Conversation using

**Delete Conversation**

You display the original application file with the integrated viewer in the standard system.

1. Choose.

   You see a list of all existing conversations.
2. Choose the desired conversation to delete from the list.
3. Choose

   The dialog box **Delete Conversation** appears.
4. Choose **OK** to confirm the deletion process.
5. Save the changes made to the conversation using

## Context

You can create comments for an original application file without changing the original application file itself. You save these comments in a conversation. Users can check these comments, and perhaps change them, or add their own remarks in a new conversation.

The procedure does not dependent on the format of the original application files.

> **Note**
>
> “Layer” in ECL Viewer is called as “Conversation” in SAP 3D VE Viewer
