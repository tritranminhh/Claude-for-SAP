# Check/Simulation
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173631"></a>Use

You can use checks to ensure that [lockout/tagout](122-lockouttagout.md) can be processed safely and free of conflict\. The checks run automatically\. Some checks are mandatory, some are optional\. You can deactivate optional checks in Customizing\.

We distinguish between general checks and dedicated checks\. The general checks run during every operational step; the dedicated checks only run for certain operational steps\.

## <a id="_Toc229173632"></a>Features

The system uses the general checks to check, among other things, whether:

1. An [authorization](150-authorizations.md) is available
2. Switching is blocked by an [approval](144-approvals.md)
3. The operational step is valid
4. Switching is blocked by an [operational protection](133-operational-protection.md) In addition, there are also the following dedicated checks:
	- [Tagged or untagged](125-check-tagged-or-untagged.md)
	- [Completeness and correctness](126-check-completeness-and-correctness.md)
	- [Test cycle](127-check-test-cycle.md)
	- [Untagging](128-check-untagging.md)
	- [Time frame](129-check-time-frame.md)
	- [Reference object](130-check-reference-object.md)
	- [Conflict](131-check-conflict.md)

You can also execute the dedicated checks as a simulation:

- 
	- On the maintenance screen of the [work clearance document](116-work-clearance-document.md) you can simulate whether the items can be completely tagged or untagged\.
	- On the switching screen of the [Operational WCD](118-operational-wcd.md) you can simulate what would happen if you tag or \(temporarily\) untag the selected items\. In this case, the system simulates the checks that would be executed subject to the respective planned status\.

If you set the status PREP \(Prepared\), the system automatically executes the check “Tagged or untagged”: All other dedicated checks occur with the following statuses:

| Check/Simulation | Status BTG \(Tag\) | Status BTUG \(Untag Temporarily\) | Status BUG \(Untag\) |
|---|---|---|---|
| Completeness and correctness | X | X | |
| Test cycle | | X | |
| Untagging | | | X |
| Time frame | X | X | X |
| Reference object | X | | |
| Conflict | X | X | X |
The graphic shows the order in which the dedicated checks and simulations are executed\.

![diagram](images/124-checksimulation-img1.png)
