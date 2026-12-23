# Assigning Isolation Certificates to Work Permit
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

An isolation certificate can be integrated with a work permit when the maintenance job requires isolation of equipment, systems, or energy sources to ensure safe execution of the work\.

## <a id="_Toc229173359"></a>Context

An isolation certificate can be attached to a work permit manually or it can be generated from the reference objects\. You can assign isolation certificates to a work permit in the following ways:

Manually:

- When an isolation certificate is assigned to a work permit in the Manage Work Permits app
- When a work permit is assigned to an isolation certificate in the Manage Isolation Certificates app

From Reference Objects:

- When a work permit is created with reference to a work permit template that has isolation certificate templates assigned
- When a work permit is created with reference to another work permit that has isolation certificates assigned

The assignment is updated in the respective sections in the Manage Work Permits and the Manage Isolation Certificates apps\. Isolation certificates must meet the following conditions when they are assigned to a work permit:

- The work permit and the isolation certificates must belong to the same planning plant\.
- The isolation certificates must not be closed, canceled, or deleted\.

The following procedure explains how to assign isolation certificates manually in a work permit:

## <a id="_Toc229173360"></a>Procedure

1. On the Assigned Certificates tab, choose Add\.

The Isolation Certificates screen appears with the available isolation certificates\.

1. Select the required isolation certificates and choose OK\.

You are only allowed to add isolation certificates when the work permit is in a specific processing status\.

1. Choose Save to add the items to the work permit\.

## <a id="_Toc229173361"></a>Results

The selected isolation certificates are assigned to the work permit\.
