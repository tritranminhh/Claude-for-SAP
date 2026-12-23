# Electronic Signature
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173738"></a>Use

A complete electronic processing and tracking of [safety measures](122-lockouttagout.md) in Work Clearance Management requires the connection of an electronic signature system\.

For example, the standard [authorization concept](150-authorizations.md) is not suﬃcient to issue an [approval](144-approvals.md) \. The identity of the user must be confirmed through the connection to an external system \(for example, a card reader\)\.

## <a id="_Toc229173739"></a>Integration

The following authorization objects are supported by electronic signature:

| Authorization Object | Description | Authorization Field (See also Legend) | Use |
|---|---|---|---|
| `I_SOGEN` | [Approvals](144-approvals.md) | \(SWERK, PMSOG\) | All WCM objects |
| `I_CONFLICT` | [Checks/simulations](124-checksimulation.md) | \(IWERK, WC\_CONFTYP\) | [Operational WCDs](118-operational-wcd.md) |
| `I_FCODE` | Function codes | \(IWERK, OBJART, OBJTYP, WC\_FCODE\) | All WCM objects |
| `I_VAL` | [Valuation](162-valuation.md) | \(IWERK, VAL\) | [Order](109-order.md), [Operation](110-operations.md) |

Prerequisites

You have connected an external system\.

In Customizing for Work Clearance Management you have activated the electronic signature in the application profile\.

## <a id="_Toc229173740"></a>Example

Issuing an approval with the aid of a card reader

When issuing an approval, the system asks you to identify yourself to the system\. You must swipe your card through the card reader and enter your PIN\. After you have entered the correct PIN, the system checks whether the cardholder is authorized to issue the approval\.

See also:

[Secure Store & Forward / Digital Signatures \(BC\-SEC\-SSF\)](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e72f747389b340229f7fa343975bfa57/53251a355d0c4d78e10000009b38f83b.html?locale=en-US&state=PRODUCTION&version=2025.001)
