# WCM Object
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173581"></a>Definition

Object that supports you during [Work Clearance Management](104-classic-work-clearance-management.md) \.

## <a id="_Toc229173582"></a>Use

In WCM objects, you can:

- Maintain administrative data, the reference object, responsibilities, location data, and planning data
- Assign, set, and revoke user statuses
- Assign [partners](145-partner.md) with diﬀerent roles
- Assign long texts
- Assign [documents](146-document.md) using Document Management
- Assign, issue, and revoke [approvals](144-approvals.md)
- Assign two [catalogs](147-catalog.md)
- Assign technical objects using the [object list](148-reference-object-and-object-list.md)
- Use [generic object services](149-object-services.md)

Many settings for a WCM object depend on its usage, for example, the operational cycle feature for the Operational WCD or the validity for the application\.

By means of the usage, you can also override basic settings for a WCM object, such as the description or the view profile\. You can define [user\-specific settings](157-user-specific-settings.md) for the individual WCM objects\.

## <a id="_Toc229173583"></a>Structure

The following table shows which WCM objects occur in which areas of responsibility and in which forms:

| WCM Object | Area of Responsibility | Form |
|---|---|---|
| [Work approval](112-work-approval.md) | Plant Maintenance, Production | |
| [Application](122-lockouttagout.md) | Plant Maintenance, Production | [Work clearance application](114-work-clearance-application.md), Possible [additional applications](115-additional-applications.md) for example, for fire protection \(fire certificate\) or radiation protection \(radiation certificate\) |
| [Work clearance document](116-work-clearance-document.md) | Production | [Operational WCD](118-operational-wcd.md), [WCD template](117-wcd-template.md) |

The following table contains the system statuses that are possible for all WCM objects:

| ID | Name | Description |
|---|---|---|
| CRTE | Created | Initial status of a WCM object |
| PREP | Prepared | The WCM object is prepared\. [Authorization](150-authorizations.md) is required\. Further changes are not allowed\. This status can be revoked\. |
| CHNG | Change mode | The WCM object can be changed again\. Authorization is required\. This status can be revoked\. |
| PWP | [Work permit printed](04-work-permit.md) | The work permit is printed\. Authorization is required\. Printing is dependent on approval status\. |
| CLSD | Closed | The WCM object is closed\. Authorization is required\. The WCM object was processed successfully\. No more changes/activities are allowed\. |
| REJC | Rejected | The WCM object is rejected\. Authorization is required\. No more changes/activities are allowed\. |
| INAC | Object deactivated | The WCM object is inactive\. No more changes/activities are allowed\. This status can be revoked\. |
| DLFL | Deletion flag set | The WCM object is flagged for deletion\. No more changes/activities are allowed\. This status can be revoked\. |

## <a id="_Toc229173584"></a>Integration

Good communication between departments is essential when using WCM objects:

- [Work approvals](112-work-approval.md) and [applications](122-lockouttagout.md) require communication between units performing the work \(for example, plant maintenance\) and administrative units \(for example, the security oﬃce\)\.
- The [Operational WCD](118-operational-wcd.md) and [work clearance applications](114-work-clearance-application.md) require communication between administrative units \(for example, the security oﬃce\) and units performing the work \(for example, production\)\.
