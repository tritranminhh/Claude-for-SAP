# Permit Closure Needed for De\-isolation
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

This procedure validates that all assigned work permits are closed before isolation items can be finally untagged \(de\-isolated\)\.

You can activate Work Permit Closure Required for De\-Isolation in the Customizing activity Maintain Permit to Work Profile for Planning Plant to prevent final untagging of the isolation certificate until all related work permits are closed\.

## <a id="_Toc229173487"></a>System Behavior

- The system verifies that the work permit has reached Closed status before allowing de\-isolation\.
- Optionally, you can enable Allow Override of Work Permit in De\-isolation, which allows authorized users bypass this check when necessary\.

This ensures that equipment is restored only after all work activities are completed and the work permit is formally closed\.
