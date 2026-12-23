# Explaining Flexible Workflow
Source: https://learning.sap.com/courses/sap-workflow-overview-basics-strategy-and-extensibility/explaining-flexible-workflow

Unit: Exploring Flexible Workflow · 105 min

Objective: Explain Flexible Workflow

## Flexible Workflow, Introduction

![The image shows the Purpose of Flexible Workflow with its goals and Means](images/13-explaining-flexible-workflow-img1.png)

Flexible workflow is a new extension to SAP Business Workflow coded especially for S/4HANA needs. You can think of it as a new hybrid engine and new user-interface to workflow usage and design.

The goals for Flexible Workflow, dictated by S/4HANA‘s simplification approach, were:

1. A business process expert can create and maintain simple workflows, such as sequential approvals, without the need to hand the task over to the IT department. Simple enough to do without training, and with guidance to avoid mistakes.
2. The business process expert can do this directly from their own domain, without trespassing on other domains. The tile to maintain such approval workflows is delivered as part of the applications role catalogue and accessible from the user ‘s SAP Fiori Launchpad.
3. The flexible workflow needs vary from application to application. But the symmetry of how this is presented needs to be preserved. So that there is common ground between an engineer using flexible workflow in Product Lifecycle Management (PLM) to create a one-off ad-hoc collaboration workflow (to be used with a change record), and an administrative approval workflow in procurement.

The approach is to:

- Embrace the SAP Fiori UI.
- Use a wizard-based instead of a graphical designer (UX studies showed that even the standards-based BPMN modelers are too complex for typical business domain experts).
- Focus on the 80% straight-through path, rather than the exception handling (which is taken care of by the flexible workflow engine).

### Driving Principles in Flexible Workflow

![The screenshot of Driving Principles in Flexible Workflow](images/13-explaining-flexible-workflow-img2.png)

The example in the figure illustrates the principles of Flexible Workflow. The Business User creates a new approval flow using the wizard without programming or a complex graphical view on the flow details. The workflow is a two-step approval (4-eyes), which is only used for purchase requisitions for employees ordering Notebook, where the value exceeds 2000€.

Clearly only simple processes can be modeled in this way, but experience shows that in a lot of use-cases other parts of the process are static. And could typically be handled with a combination of SAP built-in logic (code) and customizing.

![The illustration of Flexibility and Simplicity in Approval Workflows](images/13-explaining-flexible-workflow-img3.png)

The outer ring is illustrating what IT Department & Developer are responsible for and business has no influence on.

The inner part is flexible (soft); ready for: "Approval flows"; "Business is responsible for".

Think of a typical business process as a boiled candy with a soft center.

There is no need to keep all parts of the process flexible. Most of a process is static and does not change (check existing business workflows), but the core needs to be flexible to change. So rather than creating large complex flows to control the complete process end-to-end, it is much more efficient to have the static parts of the process automated by application logic (code) and customizing, and keep the inner part - the approval procedure - flexible.

This is the ethos of flexible workflows. A workflow scenario is developed as a combination of code and customizing together with the flexible artifacts: activities; roles; deadline-handling; conditions, that the business expert can string together flexibly and simply.

The outer ring is what the IT Department & Developer are responsible for and business has no influence on.

The inner part is flexible and Business is responsible for.

So perhaps some cases are automatically approved and other need a three-step approval. But once the decision is reached, the document is always released (outer core).


## Prerequisites

### Enablement of SAP S/4HANA Workflow

SAP Business Workflow needs to be enabled on the development system. The easiest way to do this is by executing the automatic customizing on the system.

More detail is provided in Unit 1, Introduction, Lesson 1, Explaining Workflow at SAP and in SAP S/4HANA, of this training.

- Special authorizations are needed to execute the automatic customizing. Normally, this action is done by the system administrators.
- Red crosses does not necessarily mean that the system is incorrectly configured.
- You can check the customizing of the workflow runtime by executing the verification workflow.

### Needed Authorizations

The following are the required authorizations:

Scenario Definition
:   To execute the Scenario Editor, you need the authorization to call the transaction `SWDD_SCENARIO`. In the test environment, the transaction code `SWUS` is checked. To deliver the scenario, you need the authorizations to create transport requests.

Scenario Activation
:   Authorization to do changes in maintenance view *V\_SWF\_FLEX\_SCACT*.

    The Manage Workflows editor retrieves and changes data of the back-end system by OData service *SWF\_FLEX\_DEF\_SRV*, which checks the authorizations of the user with authorization object *S\_WFFLXDEF*.

    For the implementation and configuration of the *Manage Workflows* app, follow the description you can find in the SAP Help Portal: <https://help.sap.com/viewer/b4367b1cec3243c4989f0ff3d727c4ab/7.5.9/en-US/1f469487cf9a49d7971c94a90c4c025f.html> area.

    - The development group responsible for the scenario is responsible for delivering appropriate roles to enable the usage of the scenario in the *Manage Workflows* editor.
    - Especially in cloud environments, it is mandatory to deliver these roles, because the roles cannot be defined by the customers.

Running Workflows
:   Workflow instances can be executed by all responsible users. The responsibility is determined by the evaluation of agent rules, which are defined at the scenario.


## Scenario Definition

### The Scenario Editor

Open the *Scenario Editor*, transaction `SWDD_SCENARIO`. The last selected scenario will be opened automatically. If there is none, an empty definition is shown. In either case, you can create a new one with the *Create New Workflow* toolbar function (CTRL+SHIFT+F5).

![The screenshot of The Scenario Editor](images/13-explaining-flexible-workflow-img4.png)

The Scenario Editor is similar to the SAP Business Workflow editor. It is divided into different areas, which will be described here in the following.

The following are explanations about the *Scenario Editor*:

#### Information Area

![screenshot of Information Area](images/13-explaining-flexible-workflow-img5.png)

The technical identifier, the version, and the current status of a scenario is shown. The identifier is generated by the system at first save of your scenario. For scenarios, which are not local, an object catalog entry is created with the program ID *R3TR* and object type *PDWS* and the system will ask for a transport request to which the scenario should be assigned. For test purposes, scenarios stored as local objects are also supported, but to deliver a scenario it needs to be assigned to a development package, which is transported.

- All language-dependent texts defined at a scenario can be translated to other languages, which are derived from the language vector of the development package. The mechanism is identical to the well-known behavior of other development objects like classes, reports, and so on.
- A scenario can be transported manually by creating a transport request and appending object R3TR PDWS <WFD\_ID>, where WFD\_ID is the ID of the scenario without the prefix WS. Example: If the ID of a scenario is WS12345678, then R3TR PDWS 12345678 should be included in a transport request.

#### Navigation Area

![Screenshot of The navigation area shows a list of all already defined steps and allows you to open the detail screen of the steps.](images/13-explaining-flexible-workflow-img6.png)

The navigation area shows a list of all already defined steps and allows you to open the detail screen of the steps.

#### Scenario Context (Workflow Container)

![The container elements of a scenario that can be opened and edited, and new container elements can be created.](images/13-explaining-flexible-workflow-img7.png)

The container elements of a scenario are shown here, they can be opened and edited, and new container elements can be created. This view can be changed so that your own scenarios are shown by clicking on the arrow in the control at the top.

#### Graphical Model

![Screenshot of a graphical representation. The right part allows fast navigation in the graphic and zooming in or out. By double-clicking on a graphic element, the details of this step are opened.](images/13-explaining-flexible-workflow-img8.png)

The scenario is shown in a graphical representation. The right part allows fast navigation in the graphic and zooming in or out. By double-clicking on a graphic element, the details of this step are opened.

> **Note**
>
> This does not work for each and any node type of the step.

The order of steps in flexible workflow is defined in the *Manage Workflow* app. Hence, the graphical model can be ignored.

#### Result Area

In this area, the Scenario Editor displays information, warnings, or errors raised by checks of the Scenario Editor. For some of the checks, a direct navigation to the element for which a check failed is supported.

### To Create a Scenario

A scenario should be created in a way, which allows customers to flexibly assign predefined steps to an existing workflow definition to create, approve, or reject vacation requests of employees. In the Scenario Editor, we want to define these steps and all needed artifacts. The Business Object Repository (BOR) is integrated, as is well-known from the SAP Business Workflow editor (transaction `SWDD`). Therefore, we can simply use already defined BOR objects. The BOR is not part of the scope of this document.

To Create a Scenario:

1. Open the Scenario Editor with transaction code `SWDD_SCENARIO`.

   ![The screenshot shows Opening the Scenario Editor](images/13-explaining-flexible-workflow-img9.png)
2. A flexible block is already included as a step in the scenario definition. Double-click on the icon (0000000002). The first *Process data* tab contains information that belongs to the scenario. Most of it is not version-dependent. They represent the interface of the scenario and should never be changed later on because that can invalidate running instances or affect the start of new ones.

   ![Screenshot of Create Scenario](images/13-explaining-flexible-workflow-img10.png)
3. Specify an abbreviation and a description for the scenario.

   > **Note**
   >
   > - Both values can be changed in the scenario basic data (CTRL+F8).
   > - The name of the scenario is shown to the end user in the *Manage Workflows* editor, in which the customer can assign the provided steps to a workflow definition. Therefore a descriptive name should be used that customers understand the sense for which the scenario has been defined.
4. Now you can save the scenario if you want to. Next, the system will ask for the development package to which the scenario definition should be assigned.

   ![Dialog box in which the development package for the development is assigned.](images/13-explaining-flexible-workflow-img11.png)

   The figure shows the dialog box in which the development package for the development is assigned.


## Scenario Objects

### Scenario Leading Object

First, we assign the business object to the scenario that should be used as leading object. To do this, assign business object *FORMABSENC* to the container by creating a new container element.

![Screenshot of business object to the scenario that should be used as leading object.](images/13-explaining-flexible-workflow-img12.png)

To use the object in the *Start* event and its conditions later, it needs to be marked as *Import* element, which can be specified on the *Properties* tab.

![Screenshot of Setting the Import Flag](images/13-explaining-flexible-workflow-img13.png)

The leading object can now be selected on the *Process Data* tab. This marks the container element from scenario context as leading object. A scenario can only have one leading object.

- Business objects defined either in the BOR repository or as ABAP OO objects implementing standard interface IF\_WORKFLOW can be used here.
- In this document, we will not explain how to define and implement a business object using the BOR repository or as ABAP OO class with IF\_WORKFLOW, because this is not related to the Scenario Editor.

The leading object defines the interface of the scenario and should never be changed after activation and transport of a scenario.

### Scenario Start Events

To automate the creation of instances for the scenario, start events of a scenario can be defined on  the *Process data* tab or *Start Events* of the *Basic Data* (CTRL+F8). For a BOR object, choose category *BO* and select the BOR object and the event via the value help.

![Screenshot of Start Events](images/13-explaining-flexible-workflow-img14.png)

- Start events can be defined for business objects (BO) or ABAP classes (CL).
- Start events are part of the scenario interface and should never be changed or deleted later.

![Screenshot of Binding, which is normally automatically suggested by the system or can be generated.](images/13-explaining-flexible-workflow-img15.png)

Activate the start condition and define the binding, which is normally automatically suggested by the system or can be generated.

If the start depends on special attributes of a business object, a start condition can be defined.

![Screenshot of Workflow Start Conditions](images/13-explaining-flexible-workflow-img16.png)

This is how the start event will look at the end.

![Screenshot of Start Event Triggers](images/13-explaining-flexible-workflow-img17.png)

> **Note**
>
> The *Start* event and *condition* are not a flexible part of the scenario. This means that both cannot be changed by the *Manage Workflow* app.

### Scenario Runtime Events

![Screenshot of Runtime Events](images/13-explaining-flexible-workflow-img18.png)

Runtime events can be used to change the behavior of a running process instance **from outside**.

A workflow event is a registration for a business object event. Commonly, it is an event of the leading object. Workflow events are active with the start of the workflow instance and will be deleted when the workflow has reached a final state. The instance linkage can be checked in `SWE3`.

When an event was raised on an object instance, all currently running instances that were started with the same object instance are affected. Commonly, there is a 1:1 relationship between object instance and workflow instance, but it can be 1:n.

How to use: Select a container element of type object (leading object) and define the action (receiver type). More than one event can trigger same action. The following actions can be maintained in the scenario definition:

Cancel Workflow
:   For example, the workflow listens for the *WITHDRAWN\_FROM\_APPROVAL* event of the corresponding leading object instance. If a request was withdrawn, the workflow instance will be cancelled automatically because it makes no sense to process further.

Restart Workflow
:   For example, the leading object was changed outside of the process. The change invalidates all granted approvals. The corresponding process must be restarted. The runtime will cancel all active task instances and redo the evaluation of the start conditions and will include the found workflow in the running workflow instance. As result, the business user will see all the tasks that were executed in the history.


## Flexible Artifact Definition

### Control

Now, we can start defining the artifacts of the flexible block.

![Screenshot of Artifacts of the Flexible Block](images/13-explaining-flexible-workflow-img19.png)

You can set a meaningful name of the flexible block on the *Control* tab. This name is relevant for developers, not for customers, who will not check the scenario definition in the back end. Also, own application classes can be assigned for the definition and runtime environment.

- By default, the system suggests using class *CL\_SWF\_FLEX\_IFS\_DEF\_APPL\_BASE* for the Definition Data and *CL\_SWF\_FLEX\_IFS\_RUN\_APPL\_BASE* for the Runtime Data. These classes should be used if no special application logic is needed.
- *CL\_SWF\_FLEX\_SCENARIO\_BASE* and *CL\_SWF\_FLEX\_RUN\_APPL\_BASE* have been deprecated, but still supported.
- Definition data implementations have to derive from *CL\_SWF\_FLEX\_IFS\_DEF\_APPL\_BASE* and methods interface *IF\_SWF\_FLEX\_IFS\_DEF\_APPL\_BASE* can be redefined.
- The supported methods are:
- #### Supported Messages for Redefining Methods

  | Method | Remark | Can be Redefined | |
  | --- | --- | --- | --- |
  | GET\_REUSABLE\_STEPS | Returns the steps, which can be used | Yes |  |
  | GET\_REUSABLE\_AGENT\_RULE\_DETAIL | Returns details to an agent rule | Yes |  |
  | GET\_REUSABLE\_CONDITIONS | Returns the conditions, which can be used | Yes |  |
  | GET\_REUSABLE\_CONDITION\_DETAIL | Returns details to a condition | Yes |  |
  | GET\_REUSABLE\_AGENT\_RULES | Returns the agent rules, which can be used | Yes |  |
  | GET\_ID | Returns workflow template ID | No | WS77400599 |
  | GET\_VERSION | Returns workflow template version | No | 0000 |
  | GET\_ISOLA | Returns ISO language | No | EN |
  | GET\_DESCRIPTION | Returns description of scenario | Yes |  |
  | GET\_SUBJECT | Returns subject of scenario | Yes |  |
  | GET\_HEADER\_DATA | Returns scenario header data | No |  |
  | GET\_STREAM | Returns XML representation of the scenario | No |  |
  | GET\_NAMESPACE | Returns scenario namespace | Yes |  |
  | GET\_LANGUAGE\_ORDER | Returns language vector | No |  |
  | GET\_PROPERTIES | Returns a list of properties that can be assigned to artifacts within a workflow, that is, a phase property to an activity must be redefined in scenario-specific subclass; default implementation in the base class will return an empty list | Yes | see implementation in CL\_SWF\_FLEX\_DEMO\_SCN\_FORMABS |
  | GET\_TYPE\_DETAILS | Returns information about OData services to be used by the modeling application as value help for entering values for condition parameters | Yes | see implementation in CL\_SWX\_EPM\_PO\_FLEX\_SCN |
  | GET\_PEOPLE\_PICKER\_DETAILS | Returns information about OData service to be used by the modeling application as value help for users that are explicitly assigned to a step | Yes | see implementation in CL\_SWX\_EPM\_PO\_FLEX\_SCN |
  | GET\_STAGES | Returns stages, which can be used in the scenario | Yes |  |
  | GET\_TEMPLATEPICKER | Link to OData service returning the value help to the scenario templates | No |  |
- In general, implementations must ensure that text properties like *SUBJECT* and *DESCRIPTION* are returned in the actual logon language, `SY-LANGU`, as these properties are supposed to be displayed in the *Manage Workflow* app, while ID is a language-independent stable identifier for the individual artifact. When redefining a base class method, it is recommended to always call the base class implementation via *SUPER* and modify its results by adding entries or modifying/deleting them where applicable.

  For details of the interface methods and parameters, check the interface documentation of the ABAP workbench.
- Own runtime data implementations have to derive from CL\_SWF\_FLEX\_RUN\_APPL\_BASE and should implement interface IF\_SWF\_FLEX\_RUN\_APPL. The supported methods are:

  #### Supported Methods for Own Runtime Data Implementations

  | Method | Remark |
  | --- | --- |
  | GET\_APPL\_CONDITION\_EXECUTION | Condition evaluation is done by the application. An object reference needs to be returned implementing the EVALUATE method of interface IF\_SWF\_FLEX\_RUN\_CONDITION |
  | GET\_APPL\_AGENT\_RULE\_EXECUTION | Application owned agent rule evaluation. An object needs to be returned implementing the EVALUATE method of interface IF\_SWF\_FLEX\_RUN\_AGENT\_RULE |
  | MITIGATE\_START\_COND\_EVALUATION | Application implements mitigation if no workflow is found to be started |
  | MITIGATE\_AGENT\_RULE\_EVALUATION | Application returns the responsible agents for a step if no agents for an activity are found |
  | RESULT\_CALLBACK | Application can react on the workflow completion |

### Agent Rule mitigation

When starting the scenario, the runtime of the flexible workflow will evaluate the start conditions of the defined workflow templates. If no conditions apply for any workflow and also no active sap-delivered workflow is found, no workflow is started. If the application shall react to this use case, the checkbox *Confirmation Obligatory* has to be checked by the developer. Additionally, in the result callback *MITIGATE\_AGENT\_RULE\_EVALUATION* of the provided scenario runtime class, where the application programmatically reacts to the use case, returning parameter *RV\_RESOLVED* has to be set to **`X`** (true), to indicate to the engine that the mitigation was handled successfully. Otherwise, the workflow instance will go into error.

### Activities

Each flexible artifact consists of a:

- Unique name
- Short text
- Description

![The figure shows the screenshot of Activities to define the workflow in the Manage Workflows editor..](images/13-explaining-flexible-workflow-img20.png)

An activity defines an action that can be executed by a user or in the background. Activities can be used later to define the workflow in the *Manage Workflows* editor. The sequence of the activities at the scenario is not important. Every activity has general data like a name, a short text, and description. In addition, the activity type, activity (ID), and corresponding task will be shown.

The following types of an activity are currently supported:

- Activity
- User decision
- Extension

Further explanations:

Activity
:   An activity is a common workflow activity based on a task.

User decision
:   The (generic) user decision is a special case of an activity. It is used to define a set of alternatives. At runtime, the user can choose one of them to make a decision that influences the process flow.

Extension
:   Over an Extension Step it is possible to call a workflow in SAP Workflow Management on BTP.

The unique name is a technical identifier that will not be translated. It is used to get access to the artifact in exits and callback calls. The short text and the description are translatable and are shown to customers in the *Manage Workflows* editor.

The creation of a new artifact follows a two-step approach. First, the general data will be entered in a pop-up. In the second step, the specific data for activity, condition, or agent rule can be entered.

![The figure shows the screenshot of Creation of an Activity and the Data to fill in.](images/13-explaining-flexible-workflow-img21.png)

To create a new activity, press the *Create* button. Enter the general data in the pop-up. Please note that the unique name cannot be changed after the pop-up is confirmed. On the pop-up, you can decide which activity type will be created. For a user decision, a generic task will be used. If you want to create an activity, you can enter or select a task here. Otherwise, an activity with a placeholder will be generated. After confirming the pop-up, you jump into the next screen.

![The figure shows the screenshot of Entering Texts](images/13-explaining-flexible-workflow-img22.png)

For a generic user decision, the possible decisions and the outcome of the decisions can be defined. The decision texts are end-user-relevant and translatable.

![The figure shows where IDs for possible outcomes of a step are entered.](images/13-explaining-flexible-workflow-img23.png)

The figure shows where IDs for possible outcomes of a step are entered.

### Program Exit

Generic user decisions commonly provide a static set of decision options. But applications need to hide or change decision options at runtime (per work item) depending on runtime data (for example, hide the *Approve* button in case of amount higher than x). For this, we provide a program exit for user decisions. The developer of this application has to create an ABAP-class, implementing the interface *IF\_SWF\_WORKITEM\_EXIT*. The class name has to be set into class field on the *Program exit* tab.

At runtime, the *IF\_SWF\_IFS\_WORKITEM\_EXIT~EVENT\_RAISED* method will be called for different events while work item execution. To change decision options, event *BEF\_DECI* (constant *SWFCO\_EVENT\_BEFORE\_DECISION*) is used. Via *IM\_WORKITEM\_CONTEXT*, the developer gets access to a lot of runtime data (for example, workflow container). Method *GET\_DECISION\_ALTS* returns a table of static decision alternatives. To set the modified list, you can use method *SET\_DECISION\_ALTS*.

**Example**: class *CL\_SWH\_T\_DECISION\_EXIT* of workflow definition WS77400143.

After creation, you return to the activities overview. You can jump into the activity via the *Activity* button or clicking on the unique name. You can't change the unique name because it is an incompatible change of the scenario, but you can copy an activity. If you delete one or more lines, the activities will be deleted as well. Please note that this will be an incompatible change, so store it as a new version.

To unassign an activity, use the context menu (function *Remove and Delete Activity*) on the *Activities* column.

![Entering Short Text.](images/13-explaining-flexible-workflow-img24.png)

The short text and description may have 255 characters. Because the ALV grid can handle only 128 characters, longer texts will be maintained in a pop-up.

### Activity for Outcome Handler

Some activities are used for managing an exception within the process flow. An exception can be every outcome of a step; commonly, it will be a NEGATIVE outcome. These special activities cannot be included in the normal process flow, but in an exceptional case only. You can set the property during creation of an activity. The flag is displayed next to the *Task* column.

On the *Properties* tab of an activity or user decision, you'll find the setting under `sap.bc.bmt.wfm.flex.outcome.activity`.


## Conditions

### Flexible Conditions

The flexible conditions for the scenario can be defined here. Customers can decide, in the *Manage Workflows* editor, which of these conditions will be used during runtime. If the condition should be evaluated at workflow start the *Start Condition* flag has to be set. Parameters that should be used in the condition can be maintained via the *Parameter* button. Conditions have a language-dependent short text and description. The short text of the Condition and the Parameters will be shown in the selection UIs of the SAP Fiori apps and components. The description is now only documentation, but might be exposed to one of the SAP Fiori front ends at a later point in time.

![Screenshot of Conditions in the Scenario Editor.](images/13-explaining-flexible-workflow-img25.png)

In our example, we want to support different conditions. Depending on the number of absence days, other responsible employees have to confirm. For example, the manager for a short absence or the HR department (and maybe additionally by the manager) for a long vacation. The following screenshots show how to define the manager approval with a special parameter. We start by defining the condition by clicking on the *Create* button.

![Screenshot of Entering Text.](images/13-explaining-flexible-workflow-img26.png)

Enter a unique name, short text, and description. Then, set the *Start Condition* flag and define a new parameter, which can be set by workflow start, for example, by the application triggering the workflow, and which will be used in the condition.

First we define the parameter specifying the absence hours on which the start condition should be evaluated.

- If needed, You can create several parameters (currently a maximum of two is supported).
- Create only parameters that are really needed.
- Start conditions can use importing and changing parameters of the workflow container only.
- If the input is required, set the *Mandatory* flag.
- Only parameters defined with data elements referring one of the domains *XSDBOOLEAN, BOOLE, XFLAG*, or *XFELD* will be exposed as Boolean.
- Length restrictions or decimal places are not supported by the XML conversion.
- Validation will only allow values from *min\_int* to *max\_int*  (-2147483648 to 2147483647).
- Currently, the following conversions are supported:

  #### Supported Conversions

  | ABAP Type | XSD Data Type |
  | --- | --- |
  | N | xs:integer |
  | I | xs:integer |
  | s | xs:integer |
  | b | xs:integer |
  | P | xs:integer |
  | 8 | xs:integer |
  | a | xs:integer |
  | e | xs:integer |
  | F | xs:integer |
  | D | xs:date |
  | T | xs:time |
  | C | xs:string |
  | C (domains XSDBOOLEAN, SWFXST\_BOOLEAN, XFLAG, XFELD, BOOLE) | xs:boolean |
  | all others | xs:string |
- Parameter values mapped to an `xs:string` will be converted to uppercase if lowercase is not set to true in the domain and no value help is attached to the parameter.

![Entering Conditions.](images/13-explaining-flexible-workflow-img27.png)

Now we have defined the parameter and can use it in the condition. To do so, press the *Condition* button in the grid. The container on the right side will show our business object and the new parameter, *AbsenceHours*. By double-clicking on the corresponding container elements we can define the expressions. Additionally, we can specify the operator for the condition.

- Combining several conditions is supported by logical operators and parentheses.
- Filtering on parameters and constants can be combined in conditions.

In the Scenario Editor, you have two ways to define a value help for condition parameter:

- *Parameter* container pop-up
- *Value help* tab

![The figure shows the screenshot of Value Help Texts.](images/13-explaining-flexible-workflow-img28.png)

On the *Parameter* container pop-up, you can define a value help by using the *Help* button. If no value help yet exists, it is grey and you can then define it from here. After you have entered a value help, or if the value help for the *typename* already exists, the button has a green icon. Then you can display (but no longer change) value help settings via the *Help* button.

> **Note**
>
> The value help belongs to the *typename* within a scenario. If you have a value help for a *typename*, all parameters with the same *typename* have the same value help.

![Screenshot of Value Help Tab that is used to maintain value help definition.](images/13-explaining-flexible-workflow-img29.png)

The *Value help* tab is used to maintain value help definition. For each *typename* that is used by a condition parameter, you'll automatically get an entry here. Define the service path, entity, and property to activate a value help for the *typename*.

> **Note**
>
> The setting will be used for all parameters that use the same *typename* within this particular scenario. You cannot delete an entry as long as the *typename* is used in any parameter. While you save and reload a scenario, the value help settings of non existing *typenames* will be removed automatically.

### Scenario Conditions

Additionally start conditions can be defined at the start events of the scenario.

### Customer-Owned Condition Fields

Customers can add their own condition fields in ABAP for key users. Enhancement spot *SWF\_PROCESS\_WORKFLOW\_CONDITION* has been provided for this purpose. It contains BAdI implementations *SWF\_WORKFLOW\_CONDITION\_DEF* and *SWF\_WORKFLOW\_CONDITION\_EVAL*.

BAdI implementation *SWF\_WORKFLOW\_CONDITION\_DEF* is based on interface *IF\_SWF\_FLEX\_IFS\_CONDITION\_DEF* with method *GET\_CONDITIONS* by which conditions can be added. The method, constants, and types are documented by ABAP doc.

BAdI implementation *SWF\_WORKFLOW\_CONDITION\_EVAL* is basing on interface *IF\_SWF\_FLEX\_IFS\_CONDITION\_EVAL* with method *EVALUATE\_CONDITION*, which will be called to evaluate the values for customer owned conditions. The method, constants, and types are documented by ABAP doc.

- *IF\_SWF\_FLEX\_IFS\_CONDITION\_EVAL~EVALUATE\_CONDITION* will be called only for conditions that have been added by *IF\_SWF\_FLEX\_IFS\_CONDITION\_DEF~GET\_CONDITIONS*.
- For conditions added by *IF\_SWF\_FLEX\_IFS\_CONDITION\_DEF~GET\_CONDITIONS*, an evaluation by *IF\_SWF\_FLEX\_IFS\_CONDITION\_EVAL~EVALUATE\_CONDITION* is mandatory.
- The framework ensures that logical operators (AND/OR) are correctly taken into account.

The customer must be enabled by the application to create the enhancement implementation (in the *Custom Fields and Logic* app of the extensibility framework). For this, the developer of the application has to add the BAdI to their corresponding business context.

### People Picker

The value help for people picker can be defined on the *Value help* tab. There is an item predefined for **people picker**. The setting is valid for the whole scenario, so it can be defined only once here. You activate the value help by entering service path, entity, and property.

### Agent Rules

The standard agent rules for the workflow initiator, the manager of the workflow initiator, and the workflow system administrator are predefined automatically. Agent rules that are not needed for the scenario can be deleted. You can find them in the *Agent Rules* tab.

All rule logics known from SAP Business Workflow are supported. For details, check the documentation of SAP Business Workflow.![Agent Rules tab.](images/13-explaining-flexible-workflow-img30.png)

For all rules, the binding needs to be defined. This can be done manually or, more comfortably, it can be automatically generated by pressing the *Generate* button.

![model of the scenario.](images/13-explaining-flexible-workflow-img31.png)

When you close the details of the flexible block, the model of the scenario is shown, as in this screenshot.


## How to Create a Workflow Scenario

In this demonstration, the trainer will demonstrate the steps of the following exercise. So, for the steps and data of this demonstration, refer to the exercise: **Create a Workflow Scenario**.


## Create a Workflow Scenario

### Business Scenario

As workflow expert, you are required to use the new workflow in SAP S/4HANA. In this exercise, you will create a flexible workflow.

> **Note**
>
> In this exercise, when a value or an object name includes ##, replace ## with the number that your instructor assigned to you.

### Task 1: Create a New Scenario

#### Steps

1. Create a new workflow pattern.

   Use the following data:

   | Field | Value |
   | --- | --- |
   | Abbr. | Z##\_FWFS |
   | Name | ScenarioGroup## |

   1. If not already logged in, log in to *S4D* (SAP S/4HANA back-end server).

      The required steps are described in the exercise: **Create a Workflow**.
   2. Start transaction `SWDD_SCENARIO` (Scenario Editor).
   3. Choose *Save*. In the pop-up, enter the values from the table above.

      ![New Workflow Pattern name window](images/13-explaining-flexible-workflow-img32.png)
   4. On the pop-up, choose *Confirm (Enter)* to save the new scenario.
   5. In the next pop-up, assign the newly created object as *Local Object*.
2. Create a new object in your workflow container.

   Use the following data:

   | Field | Value |
   | --- | --- |
   | Element | PurchaseOrder |
   | Name | Order |
   | Short Description | Order |
   | Object Type | ABAP Class |
   |  | CL\_SWX\_EPM\_PO |
   | *Properties* tab | |
   | Import | <flag> |

   1. In the workflow container (on the lower left side), double-click on *Double Click to Create*.
   2. On the *D. Type* tab, enter the data from the table above.

      ![Create container element window, D-type tab](images/13-explaining-flexible-workflow-img33.png)
   3. Switch to the *Properties* tab and set the *Import* flag.

      ![Create container element window, Properties tab](images/13-explaining-flexible-workflow-img34.png)
   4. Choose *Confirm (Enter)*.
   5. If another pop-up displays, choose *Accept and Back to Graphic*.
3. Assign the newly created element to the workflow.

   Use the following data:

   | Field | Value |
   | --- | --- |
   | Leading Object | <the newly created element> |

   1. In the *Graphical Model*, double-click on the *Flexible Block*.
   2. In the *Process Data* tab, below *Properties*, in the *Leading Object* field, use the F4–Help, to choose the newly created element.

      ![Flexible Block, Process Data tab](images/13-explaining-flexible-workflow-img35.png)
   3. Choose *Confirm (Enter)*.
   4. Choose the *Control* tab and in the *Step Name* field, enter **`Approve_Order`**.

      ![Flexible Block,, Control tab, Step Name](images/13-explaining-flexible-workflow-img36.png)
   5. Click *Transfer and back*.
   6. Back in the *Scenario Editor*, choose *Save*.

### Task 2: Maintain the Scenario

#### Steps

1. Create a new activity.

   Use the following data:

   | Field | Value |
   | --- | --- |
   | Unique Name | <of your choice>, for example Approve\_Reject |
   | Short Text | <of your choice>, for example Approve or Reject 04 |
   | User Decision | <flag> |
   | Task number | TS77408390 |

   1. Choose the *Activities* tab.
   2. Choose *Create New Entry*.
   3. In the *Unique Name* field, enter a text of your choice (see above). In the *Short Text* field, enter a text of your choice (see above).
   4. In the *What do you want to create?* section, choose the *User Decision* radio button.

      ![Create Activity](images/13-explaining-flexible-workflow-img37.png)
   5. Choose *Transfer and back* to confirm the user decision step.
2. Insert the decision options.

   Use the following data:

   | Field | Value |
   | --- | --- |
   | **First row** | |
   | Decision Texts | Approve |
   | Outcome Name | approved |
   | Justification | <remains empty> |
   | **Second row** | |
   | Decision Texts | Reject |
   | Outcome Name | rejected |
   | Justification | Mandatory |

   1. Enter the possible decision options with additional information. See the table above.
   2. Go to the *Control* tab of the *User Decision* task and change the *Tasknumber* to **`TS77408390`**.

      ![User Decision, Control tab](images/13-explaining-flexible-workflow-img38.png)
   3. Hit *Enter*. On the next pop-up, except the automatic proposed data binding with *Continue (Enter)*.
   4. Open the *Outcomes* tab. It should look like:

      ![User Decision, Outcomes tab](images/13-explaining-flexible-workflow-img39.png)

      > **Note**
      >
      > If nothing displays, enter the character and ID displayed in the screenshot.
   5. Click on *Transfer and Back* to confirm the Activity.

      ![Transfer and Back](images/13-explaining-flexible-workflow-img40.png)
   6. Click on *Transfer and Back* to confirm the flexible block.
   7. Save the scenario.
3. Create a new condition.

   Use the following data:

   | Field | Value |
   | --- | --- |
   | Unique Name | <of your choice>, for example Netamount## |
   | Short Text | <of your choice>, for example Netamount higher or equal |
   | Start Condition | <flag> |
   | Condition | for example Netamount |
   | **Parameter** | |
   | Parameter name | Netamount |
   | Short text | Netamount |
   | Description | Netamount |
   | Input will be required | <flag> |
   | Data type | SNWD\_TTL\_NET\_AMOUNT |

   1. In the *Navigation area*, double-click on the step 000002 to open the *Flexible Block*.
   2. Choose the *Conditions* tab.
   3. In the *Conditions* field, choose *Create*.
   4. A pop-up opens. In the *Unique Name* and *Short Text* fields, enter a text of your choice. See the table above.
   5. Set the *Start Condition* flag.
   6. Enter the data from the table above below **Parameter**. It should look like the following:

      ![Creation of Condition](images/13-explaining-flexible-workflow-img41.png)
   7. Confirm the pop–up with *Continue (Enter)*.

      The Condition Editor opens.
4. Enter the condition.

   Use the following data:

   | Field | Value |
   | --- | --- |
   | **Condition 1** | |
   | Expression 1 | Order.NETAMOUNT |
   | Operator | Greater or equal |
   | Expression 2 | Netamount |

   1. In the *Condition Editor* pop-up, expand *Order*→*Netamount*
   2. Double-click it.

      It displays on the left side of the formula.
   3. In the *Operator* field, select *Greater or equal than* from the *Operators* on the upper left side.
   4. Click into the *Express. 2* field. As *Expression 2*, enter **`Netamount`** by double-clicking `Netamount` in the list above the *Condition*.

      See the screenshot for an example.![Condition editor](images/13-explaining-flexible-workflow-img42.png)
   5. On the pop-up, choose *Transfer condition*.
5. Create a second condition "startuser".

   Use the following data:

   | Field | Value |
   | --- | --- |
   | Unique Name | <of your choice>, for example Startuser ## |
   | Short Text | <of your choice>, for example Startuser ## equals |
   | Start Condition | <flag> |
   | Condition | WF Initiator equals &startuser& |
   | **Parameter** | |
   | Parameter name | Startuser |
   | Short text | Startuser |
   | Description | Startuser |
   | Input will be required | <flag> |
   | Data type | SWP\_INITIA |

   1. Perform the steps as described above.

      Check the following figures:![Create condition startuser](images/13-explaining-flexible-workflow-img43.png)![condition startuser](images/13-explaining-flexible-workflow-img44.png)![Creation of Condition](images/13-explaining-flexible-workflow-img45.png)
6. Create a second condition.

   Use the following data:

   | Field | Value |
   | --- | --- |
   | **Condition 2** | |
   | Expression 1 | Workflow Initiator condition Equals |
   | Operator | Equals |
   | Expression 2 | Startuser |

   1. Perform the steps as described in step 4.
7. Add a start event of your choice and create a new runtime version.

   Use the following data:

   | Field | Value |
   | --- | --- |
   | Category | CL |
   | Object Type | CL\_SWX\_EPM\_PO |
   | Event of the object | CREATED |

   1. Choose *Transfer and back*.
   2. Click on *Basic Data*.
   3. Click on the *Start Events* tab.
   4. Enter the data from the table above to add a start event like the following.

      > **Note**
      >
      > You need to proof the dataflow and activate the event.

      ![Start Event](images/13-explaining-flexible-workflow-img46.png)
   5. When the data is entered, choose the![diagram](images/13-explaining-flexible-workflow-img47.png)*Binding* button.

      This is the second button in the row.
   6. A pop-up opens, choose **`Exit Binding Editor (Enter)`**.

      ![Exit Binding Editor (Enter)](images/13-explaining-flexible-workflow-img48.png)
   7. Choose the *Activate* button.

      This is the first of the three buttons.
   8. If a *Prompt for Customizing request* displays, assign your transport request and choose *Enter* on the pop-up
   9. Choose *Save*.
   10. Choose *Back*.
   11. Create a new runtime version by clicking the magic wand.
   12. It should look like:

       ![Create a new runtime version](images/13-explaining-flexible-workflow-img49.png)
8. Note down the scenario number and the step number of the flexible block.

   Scenario number: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

   Step ID: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

   > **Note**
   >
   > You will check these numbers later in the *Flexible Workflow Customizing* table.

   1. Check the entries in the *Information Area* and note them down.
