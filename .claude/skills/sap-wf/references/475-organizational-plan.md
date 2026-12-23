# Organizational Plan
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/43540f2f47c7453ca599497e12e2f831.html?locale=en-US&version=202510.001

##

Representation of the task-related, functional structure of your enterprise, created using tools from the **Organizational Management** component.

The organizational plan differs from the administrative enterprise or personnel structure, whose structural elements are relevant to Payroll or Accounting (company code, personnel subarea, or employee group, for example). These structures are found in their corresponding components.

## Use

You can create several organizational plans in different [plan versions](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef2928f7fdc5f8ae10000000a42189b.html?locale=en-US&version=202510.001). This provides you with the following options

in [Organizational Management](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4eeba6cb0c9157dce10000000a421bc1.html?locale=en-US&version=202510.001):

- In one plan version, you depict your current valid organizational plan, which you use for your current business processes (evaluations, Workflow, personnel planning, for example).
- In additional plan versions, you can depict organizational plans as planning scenarios (for Business Process Re-Engineering, for example).

You can compare the current organizational plan with the planning scenarios and transfer data from the simulated structures into the current organizational plan.

## Structure

You normally create organizational plans by assigning **objects** of the following **types** to each other:

- [Organizational Unit](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef28c547fdc5f89e10000000a42189b.html?locale=en-US&version=202510.001)
- [Position](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef28f337fdc5f8ae10000000a42189b.html?locale=en-US&version=202510.001)
- [Job](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef294407fdc5f8ae10000000a42189b.html?locale=en-US&version=202510.001)
- [Task](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef2ff497f4f1b01e10000000a421bc1.html?locale=en-US&version=202510.001)

If you are using your organizational plan for Workflow, the following object types are also available:

- [Standard Task](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef293f47fdc5f8ae10000000a42189b.html?locale=en-US&version=202510.001)
- [Workflow Template](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef294897fdc5f8ae10000000a42189b.html?locale=en-US&version=202510.001)
- [Task Group](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef2ff467f4f1b01e10000000a421bc1.html?locale=en-US&version=202510.001)

![diagram](images/475-organizational-plan-img1.png)Organizational Plan

The main elements of an organizational plan are

- An [organizational](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef28e0c7fdc5f8ae10000000a42189b.html?locale=en-US&version=202510.001) structure, which depicts the reporting structure and task distribution at the organizational unit (for example, department) level
- [Staff assignments](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef2f6cc7fdc5f86e10000000a42189b.html?locale=en-US&version=202510.001) for each organizational unit, which list current persons (employees), users, and vacancies

## Integration

Organizational plans are generally related to objects from other components.

- If [Integration with Personnel Administration](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4eebbdfa0d1857dee10000000a421bc1.html?locale=en-US&version=202510.001) is active, the personal data for the staff assignments comes from the **Personnel Administration** component.

  These functional (organizational plan) and administrative (personnel and enterprise structures) structures come into contact if a person is assigned to an organizational plan (as the holder of a position) as well as to an enterprise or personnel structure (that is, to a personnel subarea and so on).
- If the enterprise organization is active, account assignment data can be obtained from **Controlling**.
