# Program Exit
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/e323ff2f3bc74165a3a058adc3049623.html?locale=en-US&version=202510.001

To hide or change decision options at runtime, a program exit for user decisions is available.

Generic user decisions commonly provide a static set of decision options. However, applications need to hide or change decision options at
runtime (per work item) depending on the runtime data. The **Approve** button, for example, must be hidden if the
amount in a request is higher than a certain preset limit. For this, a program exit for user decisions is available.

The application developers must create an ABAP class that implements the IF\_SWF\_WORKITEM\_EXIT interface. The **Class**
field on the **Program exit** tab, must contain the class name.

At runtime while the work item is executed, the IF\_SWF\_IFS\_WORKITEM\_EXIT~EVENT\_RAISED method is called for various events. To change
decision options, use the event name BEF\_DECI of constant SWFCO\_EVENT\_BEFORE\_DECISION. Using the IM\_WORKITEM\_CONTEXT, the developer has
access to a large range of runtime data, for example, the workflow container. The GET\_DECISION\_ALTS method returns a table of static
decision alternatives. To set the modified list, the developer can use the SET\_DECISION\_ALTS method.

Example: Class CL\_SWH\_T\_DECISION\_EXIT of workflow definition WS77400143.
