# Implementing BAdIs
Source: https://learning.sap.com/courses/sap-workflow-overview-basics-strategy-and-extensibility/implementing-badis

Unit: Setting Up and Configuring My Inbox App · 35 min

Objective: Implement BAdIs

## BAdI Implementation

### Further important BAdIs:

- Besides the update BAdI there are some more available to configure and control the Workitem processing in MyInbox:
  - BAdI for Actions and Displayed Information: WF\_TASK\_SUPPORT (since ECC).
  - BAdI for Attachments: WF\_ATTACHMENT\_PROVIDER (since 1809).
  - BAdI for Comments: WF\_COMMENT\_PROVIDER (availability of BAdI comment attachments ABAP Platform Cloud 2102).
  - BAdI to filter forwarding in MyInbox: WF\_WI\_FORWARD (new one available ABAP Platform Cloud 2105 SWF\_WI\_FORWARD\_AGENTS\_GET).
- See also the course appendix with a summary of BAdIs or this [blog](https://community.sap.com/t5/technology-blog-posts-by-sap/sap-business-workflow-and-flexible-workflow-extensibility-via-business-add/ba-p/14312609).

### To Implement the BAdI for Task Outcomes

To handle a decision that is made on the task we need to configure and implement a BAdI that will contain the logic for doing this. The BAdI class needs to contain the same logic for completing the task that is used in the assigned BOR object dialog method. These dialog methods are all slightly different, so you need to take it on a case-by-case basis when implementing the decision BAdI. Understanding how the step works in the workflow and how the dialog method is implemented is key in this process.

To implement the BAdI for *Task Outcomes*:

1. Create the BAdI configuration and class for decision handling. To do so, follow steps a through u.

   1. Remain in the back-end ZME system, enter transaction `/NSE18`, and press *Enter* on your keyboard.
   2. The enhancement spot for getting business context data is `/IWWRK/ES_WF_WI_BEFORE_UPD_IB`. Enter that into the *Enhancement Spot* field then choose the *Display* button:

      ![Screenshot of Display Enhancement Spot](images/10-implementing-badis-img1.png)

      You should now see the following:

      ![The image shows the screenshot of Enhancement Spot Display](images/10-implementing-badis-img2.png)
   3. Expand the BAdI definition so you see the following:

      ![Screenshot of Expand BAdI Definition](images/10-implementing-badis-img3.png)
   4. Right-click the *Implementations* node and choose *Create BAdI Implementation* in the context menu.

      ![Screenshot of Create BAdI Implementation](images/10-implementing-badis-img4.png)
   5. In the dialog box, choose the *Create* icon in the bottom right-hand corner.

      ![Screenshot of Create Icon](images/10-implementing-badis-img5.png)
   6. In the *Create Enhancement Implementation* window, enter the details as shown below (replace **`00`** with your number) and choose the green check mark.

      ![Screenshot of Enhancement Implementation Details](images/10-implementing-badis-img6.png)
   7. If you receive the *Create Object Directory Entry* dialog box, enter **`$TMP`** as the package and choose the *Save* button.

      ![Screenshot of Create Object Directory Entry](images/10-implementing-badis-img7.png)
   8. You will be brought back to the *Select or Create Enhancement Implementation* dialog box. Make sure your newly created enhancement implementation is selected as shown below and choose the green check mark.

      ![Screenshot of Select or Create Enhancement Implementation](images/10-implementing-badis-img8.png)
   9. The *Create BAdI Implementation* dialog box is displayed. Enter the details as shown below, and choose the green check mark.

      #### Possible Entries in the Create BAdI Implementation dialog box

      | Field | Value |
      | --- | --- |
      | *BAdI Implementation* | **`Z_BADI_ABSENCE_FORM`** |
      | *Description* | **`Z BADI Implementation Absence Form`** |
      | *Implementing Class* | **`Z_IC_ABSENCE_FORM`** |

      ![Screenshot of Create BAdI Implementation](images/10-implementing-badis-img9.png)
   10. In the *Create Object Directory Entry* dialog box, choose the *Save* button.

       ![Screenshot of Save Button](images/10-implementing-badis-img10.png)

       You should now see the following:

       ![Screenshot of Enhancement Implementation](images/10-implementing-badis-img11.png)
   11. Enter change mode by choosing the *Display/Change* button.

       ![Screenshot of Display/Change](images/10-implementing-badis-img12.png)
   12. Expand the BAdI implementation you just created and double-click *Filter Val.*.

       ![Screenshot of Filter Values](images/10-implementing-badis-img13.png)
   13. On the right-hand side, you will see the filter details view displayed. Choose the *Create Filter Combination* button (if it is not enabled, choose the *Display/Change* button again).

       ![Screenshot of Create Filter Combination](images/10-implementing-badis-img14.png)
   14. In the dialog box, select both *WORKFLOW\_ID* and *STEP\_ID* by holding down the *Shift* button on your keyboard and choosing the gray box next to each. Then choose the green check box.

       ![Screenshot of Choose Filter](images/10-implementing-badis-img15.png)

       You should now see the following:

       ![Screenshot of Filter Values](images/10-implementing-badis-img16.png)
   15. Double-click in the *Value 1* column of the *STEP\_ID* row. You should see the following dialog box:

       ![Screenshot of Change Filter Value](images/10-implementing-badis-img17.png)
   16. Enter **`48`** in the *Value 1* field (**`48`** is the step ID for *Approve absence notification*) and set *Comparator 1* to "**`=`**". The filter should now look as follows:

       ![Screenshot of Change Filter Value Filled](images/10-implementing-badis-img18.png)
   17. Choose *Continue* (the green check mark).
   18. Now set the *WORKFLOW\_ID* filter by double-clicking the *Value 1* setting and entering a value of **`WSXXXXXXXX`** (where the **`X`**s are replaced with your assigned number) and set *Comparator 1* to **`=`**.
   19. Choose *Continue* (the green check mark).Your filters should now be set as shown below:

       ![Screenshot of Filter Values Changed](images/10-implementing-badis-img19.png)
   20. Activate your BAdI by choosing the *Activate* button.

       ![Screenshot of Activate BAdI](images/10-implementing-badis-img20.png)
   21. In the *Inactive Objects for FIORI* window, choose the green check mark.

       ![Screenshot of Inactive Objects for FIORI](images/10-implementing-badis-img21.png)

       > **Note**
       >
       > You might see a warning telling you that the method that holds the actual implementation code has not been implemented. This will be done in the following section.

       Congratulations. You have created a BAdI that can be called to access the business context data of the absence approval notification step.
2. Implement BAdI class for decision handling.

   The BAdI class implementation for decision handling is going to be dependent on the workflow, the task, and the BOR object dialog method that the task is bound to. You will need to examine all of those elements to determine the necessary implementation. In any case, you will be making use of the SAP\_WAPI\* business workflow functions.

   1. In your enhancement implementation, switch to the *Enh. Implementation Elements* tab and double-click the *Implementing Class* node.

      ![Screenshot of Implementing Class](images/10-implementing-badis-img22.png)
   2. Double-click the method on the right-hand side.

      ![Screenshot of Method](images/10-implementing-badis-img23.png)
   3. In the *Create Method Implementation* dialog box, choose *Yes*.

      ![Screenshot of Create Method Implementation](images/10-implementing-badis-img24.png)
   4. Switch to change mode and add the required code, overwriting the existing code in the method.

      ![Screenshot of Change Mode](images/10-implementing-badis-img25.png)
   5. Overwrite the *method* and *endmethod* lines in the existing code. Here is the code being implemented in the method:

      Code snippetCopy code

      ```
      DATA ls_object TYPE swr_obj_2.
        DATA lv_objtype TYPE swr_struct-object_typ.
        DATA lv_objkey TYPE SWR_STRUCT-OBJECT_KEY.
        DATA lv_retcode TYPE sy-subrc.
        DATA lt_container TYPE TABLE OF swr_cont.
        DATA ls_container_line TYPE swr_cont.
        DATA FORMNUMBER TYPE SWXFORMABS-FORMNUMBER.
        DATA ls_formabs TYPE swxformabs.

      "Access the workflow data
        CALL FUNCTION 'SAP_WAPI_GET_OBJECTS'
            EXPORTING
              workitem_id      = is_wi_details-wi_id
            IMPORTING
              leading_object_2 = ls_object.

      "Get the formnumber which is the key to the absence table
        MOVE ls_object-instid TO formnumber.

      "Select the details of the absence from the table SWXFORMABS
        select single * from swxformabs
          into ls_formabs
          where formnumber = formnumber.

      "Read the workflow's container data
        CALL FUNCTION 'SAP_WAPI_READ_CONTAINER'
           EXPORTING
             workitem_id                    = is_wi_details-wi_id
          IMPORTING
            return_code                    = lv_retcode
          TABLES
            simple_container               = lt_container.

      " Check which decision was selected and set the data
      " values appropriately
        CASE iv_decision_key.
          WHEN 0001.  "Approved
            ls_container_line-value = 'A'.
            ls_formabs-procstate = 'A'.
          WHEN 0002.  "Rejected
            ls_container_line-value = 'R'.
            ls_formabs-procstate = 'R'.
        ENDCASE.

        "_WI_RESULT is what the workflow keys off to determine
        "which path to follow - Approve or Reject path
        ls_container_line-element = '_WI_RESULT'.

        "Modify the workflow's container data - we are updating the row that
        "holds _WI_RESULT which will be in the second row of the table
        MODIFY lt_container INDEX 2 FROM ls_container_line TRANSPORTING value.

        "Write the updated container back to the workflow engine
        CALL FUNCTION 'SAP_WAPI_WRITE_CONTAINER'
          EXPORTING
            WORKITEM_ID                    = is_wi_details-wi_id
            DO_COMMIT                      = 'X'
          IMPORTING
            RETURN_CODE                    = lv_retcode
          TABLES
            SIMPLE_CONTAINER               = lt_container.
        IF lv_retcode NE 0.
          "Handle error

        ENDIF.

        "Update the Absence table with the updated data
        ls_formabs-approvdate = sy-datum.
        ls_formabs-approvby = sy-uname.
        update swxformabs from ls_formabs.

        "Complete the task
        CALL FUNCTION 'SAP_WAPI_WORKITEM_COMPLETE'
          EXPORTING
            WORKITEM_ID                    = is_wi_details-wi_id.
        "This task requires a confirm to be fully completed
        "and start the next step in the workflow
        CALL FUNCTION 'SAP_WAPI_WORKITEM_CONFIRM'
          EXPORTING
            WORKITEM_ID          = is_wi_details-wi_id.
      ```

      Expand
   6. Save and activate your changes.

      ![Screenshot of Activate Code](images/10-implementing-badis-img26.png)
   7. In the *Inactive Objects for Fiori* dialog box, choose the green check mark.

      ![Screenshot of My Inbox Tile](images/10-implementing-badis-img27.png)
3. Test the scenario: approve from SAP Fiori Approve Requests.

   1. Launch the SAP Fiori launchpad by going to Google Chrome and choosing the Launchpad quick link. If prompted, enter your logon credentials.
   2. Choose the *My Inbox* tile we created in an earlier step.
   3. Choose the *Approve* icon.

      ![Screenshot of Approve Icon](images/10-implementing-badis-img28.png)
   4. Make a comment and choose *Submit*.
   5. You should receive a successful message and the workflow item should be removed from the list. If not, clear the browser history and close, then reopen the launchpad.


## How to Implement a BAdI for the My Inbox Tile

In this demonstration, the trainer will demonstrate the steps of the following exercise. So, for the steps and data of this demonstration, refer to the exercise **Implement a BAdI for the My Inbox Tile**.


## Implement a BAdI for the My Inbox Tile

### Business Scenario

As workflow expert, you are required to adapt the possible actions in My Inbox for a specific Task. In this exercise, you will implement a BAdI to add further applications to that launchpad.

> **Note**
>
> To successfully perform this exercise, it is required that you have completed exercise **Create a Workflow**.

> **Note**
>
> In this exercise, when a value or an object name includes ##, replace ## with the number that your instructor assigned to you.

### Task 1: Create a new Customer-Specific Task

#### Steps

1. Create a new customer-specific task.

   Use the following data:

   | Field | Value |
   | --- | --- |
   | Abbreviation | DECISION## |
   | Name | Generic decision task## |

   1. If not already there, log on to the SAP S/4HANA back-end server (S4D).
   2. Start Transaction `SWDD`.
   3. Open your Workflow.

      See the ID in the exercise **Create a Workflow**.
   4. Go to your decision task.
   5. Create a customer-specific task based on the generic Decision Task (Copy Task from Template).

      ![Decision Task](images/10-implementing-badis-img29.png)
   6. Enter the *Abbreviation* and *Name* from the table above.

      ![Abbreviation and Name](images/10-implementing-badis-img30.png)
   7. Save as local object and note down the Task-ID.

      ![Save as Local Object](images/10-implementing-badis-img31.png)Task ID: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
   8. Save the Task.

      ![Save Task](images/10-implementing-badis-img32.png)
   9. Choose *Agent Assignment for task*.

      ![Agent Assignment for task](images/10-implementing-badis-img33.png)
   10. Define the task as *General Task* and choose *Transfer*.

       ![Define the task as General Task and choose Transfer](images/10-implementing-badis-img34.png)
   11. Save the Workflow.
   12. Activate the Workflow.

### Task 2: Test the Workflow

#### Steps

1. Test the Workflow.

   1. Open the test environment.

      ![Test the Workflow](images/10-implementing-badis-img35.png)
   2. Execute the Workflow.

      ![Execute the Workflow](images/10-implementing-badis-img36.png)

### Task 3: Implement the BAdI-Builder

#### Steps

1. Create a first enhancement implementation.

   Use the following data:

   | Field | Value |
   | --- | --- |
   | Enhancement Implementation | Z\_##\_BIT602\_MyInbox |
   | Short Text | BIT602\_MyInbox Enhancement ## |

   1. Execute transaction `SE18` on the back-end server (S4D)
   2. Display the enhancement spot *WF\_INBOX\_TASK\_SUPPORTS*.

      ![enhancement spot WF_INBOX_TASK_SUPPORTS](images/10-implementing-badis-img37.png)
   3. Open *Create BAdI Implementation*.

      ![Create BAdI Implementation](images/10-implementing-badis-img38.png)
   4. Choose *Create Enhancement Implementation (F8)*.

      ![Create Enhancement Implementation (F8)](images/10-implementing-badis-img39.png)
   5. Enter the data from the table above.

      ![Create Enhancement Implementation window](images/10-implementing-badis-img40.png)
   6. Save as local Object.

      ![Local Object](images/10-implementing-badis-img41.png)
2. Create a first enhancement implementation.

   Use the following data:

   | Field | Value |
   | --- | --- |
   | BAdI Implementation | Z\_##\_BADI\_MYINBOX |
   | Description | BAdI MyInbox ## |
   | Implementing Class | Z\_##\_BADI\_MYINBOX |

   1. Select new *Enhancement Implementation*.

      ![Enhancement Implementation](images/10-implementing-badis-img42.png)
   2. See the steps above.
   3. Save as local Object.
3. Change and activate the implementing class.

   Use the following code:

   Code snippetCopy code

   ```
   FIELD-SYMBOLS: <fs_task> TYPE
   if_wf_task_support=>t_task_supports.

       READ TABLE ch_tasks_supports WITH TABLE KEY task =
    'YOURTASKID' ASSIGNING <fs_task>.
   IF <fs_task> IS ASSIGNED.
       <fs_task>-addattachments = abap_false.
   ENDIF.
   ```

   Expand
   1. Double-click on *Implementing Class*
   2. Switch to *Edit*.
   3. Remove the supported action for adding attachments for your Task-ID by implementing method *IF\_WF\_TASK\_SUPPORT~GET\_MULTIPLE\_TASK\_SUPPORT*.
   4. Use the code, displayed above.
   5. Activate your Implementation.
   6. Test your Implementation.

### Task 4: Test your Implementation

#### Steps

1. Test the Workflow.

   1. Open the test environment.

      ![Test environment](images/10-implementing-badis-img43.png)
   2. Execute the Workflow.

      ![Execute the Workflow](images/10-implementing-badis-img44.png)
   1. Go to MyInbox

      The upload link for attachments in My Inbox for all workitems based on your task ID is no longer enabled.
