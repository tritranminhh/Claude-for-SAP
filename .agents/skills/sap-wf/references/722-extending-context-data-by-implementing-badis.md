# Extending Context Data by Implementing BAdIs
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/7050953bb04d4015ad940c4c7ba776fa.html?locale=en-US&version=202510.001

To extend the context data you need to implement two BAdIs.

Implement BAdI `SWF\_PROC\_VISIBILITY\_CONTXT\_DEF`
where you define the name of the additional context field and the data type. With BAdI
`SWF\_PROC\_VISIBILITY\_CONTXT\_RUN` you must
provide the corresponding name you have added in the definition BAdI and assign a
value.

You can add a BAdI implementation with transaction
`se18`. The corresponding Enhancement Spot is
`SWF\_PROCESS\_VISIBILITY\_CONTXT`. Here you can
also find additional documentation on how to use the BAdIs. Both BAdIs offer a filter
for the Workflow Scenario identifier.

For more information regarding the importing and changing parameters, see the BAdI
documentation and the sample implementation of both BAdIs. Note that when you copy the
sample implementation, the ABAP language version is set to `ABAP for
Key Users`, hence you can only use APIs that have been released
for the cloud in your implementation. You can change this setting.
