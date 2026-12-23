# Isolation Certificate Processing Check
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

This check ensures that all assigned isolation certificates are fully tagged before a work permit can be issued\.

## <a id="_Toc229173482"></a>Activities

Enable the Block Work Permit if Isolation is not Tagged checkbox in the Customizing activity Maintain Permit to Work Profile for Planning Plant to ensure that a work permit cannot be issued if any associated isolation certificate header has not yet reached the tagged state\.

## <a id="_Toc229173483"></a>Behavior

If all associated isolation certificates are in the tagged state, the work permit proceeds to the WPHO \(Work Permit Handed Out\) status\. If any isolation certificate is not fully tagged, the system blocks the issuance of the work permit and displays an error message\.

This ensures that isolation activities are completed before technicians receive authorization to start work\.
