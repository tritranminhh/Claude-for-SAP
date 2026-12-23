# Work Permit Related Checks
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

Work permit related checks ensure that isolation certificates and work permits are synchronized during critical phases of the isolation process\. These checks enforce safety compliance by validating the status of assigned isolation certificates before key work permit actions such as printing, testing, or handout\.

## <a id="_Toc229173480"></a>Use

These checks prevent unsafe operations by blocking work permit actions if isolation requirements are not met\. They apply during the following scenarios:

- Issuing a work permit when isolation certificates are not fully tagged\. For more information see [Isolation Certificate](05-isolation-certificate.md) [Processing Check](05-isolation-certificate.md)\.
- Moving isolation items to testing when work permits are not in the testing phase\. For more information, see [Permit Testing](80-permit-testing-needed-for-isolation-test-cycle.md) [Needed for Isolation Test Cycle](80-permit-testing-needed-for-isolation-test-cycle.md)
- Performing de\-isolation when work permits are not closed\. For more information, see [Permit Closure Needed for](81-permit-closure-needed-for-de-isolation.md) [De\-isolation](81-permit-closure-needed-for-de-isolation.md)
