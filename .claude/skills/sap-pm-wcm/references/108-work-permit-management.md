# Work Permit Management
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173568"></a>Purpose

By using work permits, you can make sure that safety measures for carrying out certain works are complied with, and safety barriers are not taken out of service unless compensating measures are put in place\. The work permit is an operational safety barrier to protect against undesired incidents\.

A work permit is a written document that authorizes specified persons to carry out specified work at a specified time\. It describes both the work to be carried out and the requirements that must be fulfilled\. At the same time, it ensures that necessary and adequate safety measures are carried out before work can start\.

particular piece of work\.

Work permits are categorized in diﬀerent levels, depending on risk considerations and the need for coordination\.

The oil and gas industry distinguishes between two levels of work permits:

Work permits of level 1are used for work that involves high risks and hazards\. This work requires a comprehensive safety and approval process\. It includes hot work, work in an area with special entry restrictions, and so on\.

Level 1 work permits are usually valid for only one working shift\. An extension of the work permit is only possible under certain conditions \(for example, 4 hours\)\. Afterwards, the work permit can no longer be extended\. If the work is not yet completed at this point in time, a new work permit must be applied for\.

Work permits of level 2are used for all work with lower risks/hazards\. This work must also be completed within a predefined time period, although the time period is defined more generously \(for example, 14 days\)\.

By using work permits, the following points can be fulfilled:

They provide guidelines as to which work requires a work permit\.

They ensure that the permission to carry out specific work is given in agreement with the persons responsible for the technical asset\.

They describe in detail the requirements to be fulfilled, including the risks that may arise from hazardous substances, electricity, and other energy forms\.

All persons have access to the all required information in the system\. Coordination of simultaneous activities is possible\.

When the work permit is returned after completion of the work, this ensures the following:

The technical asset aﬀected by the work is in a safe condition\. The technical asset can be commissioned again\.

Cleaning and clearing up have taken place on site\.

A work permit can be created for a [WCM\-relevant order](109-order.md) or for one or more operations\.

Structure

The work permit is represented in the system by an [application](122-lockouttagout.md) \. There are two options for representing diﬀerent levels: By the work clearance application based on its usage \(if lockout/tagout is required for several levels\)

By diﬀerent application types \(if lockout/tagout is required for only one level\)

## <a id="_Toc229173569"></a>Integration

SAP Enterprise Portal/NetWeaver Business Client – Integration

Work permit management is integrated in the role\-based content that is available for simplified planning and execution of maintenance activities\. This means that you can use work permits on the Web\-based user interface of SAP Enterprise Portal or SAP Business Client\.

For more information, see Business Package for Generic EAM Functions and Business Package for Maintenance Worker \.

## <a id="_Toc229173570"></a>Prerequisites

Work permit management presupposes the [enhanced model](107-enhanced-model.md) \.

[Valuation](162-valuation.md) and [work clearance management for the operation](110-operations.md) must not be active\.

In Customizing for Work Clearance Management , you have defined the settings under Master Data__→__Architecture__→__Configure Work Permits

We also recommend that you define the following settings in Customizing:

Under Master Data , you define the work to be carried out and requirements to be fulfilled\.

Under Master Data → View Profiles , you define a suitable view profile and assign it to the work permit\. This view profile should provide, in particular, subscreens for the work to be carried out and the requirements to be fulfilled\.

If you want to use work permits on the Web\-based user interface, you must first install Business Package for Generic EAM Functions and Business Package for Maintenance Worker

## <a id="_Toc229173571"></a>Process Flow

The maintenance planner creates a maintenance order for the repair\.

Since the work involves high risks and hazards, the technician who is to carry out the work creates a level 1 work permit for the maintenance order, which is valid the next day\.

The work permit describes the work to be carried out and the requirements to be fulfilled\.

In the afternoon, there is a coordination meeting to check all work permits for the next day\. They are added to if necessary and [approved](144-approvals.md) by the person responsible\.

At the end of the meeting, all approved [work permits are printed](04-work-permit.md) and set out to be picked up the next day\. The next morning, the technician who is to carry out the work picks up his or her printed work permits\.

At this point in time, the work permit is not yet active\. This means that you cannot start the work\.

Together with the person responsible for the technical asset, all of the required safety measures are put in place\.

The person responsible for the technical asset confirms the execution of all safety measures to the control room and applies for activation of the work permit\.

The work permit is activated by the person responsible in the control room, and after this the technician who is to carry out the work can start work\.

Once the technician has carried out the work, he or she does the cleaning and clearing up work on site\.

The technician gives the work permit back\.

All returned work permits are closed in the system\. See also:

[View Profiles for WCM Objects](158-view-profiles-for-wcm-objects.md)
