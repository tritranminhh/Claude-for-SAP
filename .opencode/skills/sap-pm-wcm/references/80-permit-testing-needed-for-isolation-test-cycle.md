# Permit Testing Needed for Isolation Test Cycle
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

This procedure validates that all assigned work permits are in the testing phase when isolation items are moved to the testing cycle\.

You can activate Work Permit Required in Testing Phase in the Customizing activity Maintain Permit to Work Profile for Planning Plant to prevent the isolation certificate from proceeding through the test cycle until the related work permit has been moved to testing\.

## <a id="_Toc229173485"></a>Behavior

- The system validates the work permit status before allowing isolation items to enter the testing phase\.
- Optionally, you can enable Allow Override of Work Permit in Testing, which permits bypassing this check under authorized conditions\.

This check ensures that both isolation and work permit processes align during testing activities\.
