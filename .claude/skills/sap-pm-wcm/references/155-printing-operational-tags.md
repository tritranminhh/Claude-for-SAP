# Printing Operational Tags
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

Use

An operational tag is a printout of an item of an [Operational WCD](118-operational-wcd.md) \. This printout is given on site to a technical object and indicates that the technical object is switched\.

In order to document a [lockout/tagout](122-lockouttagout.md) , you can print an operational tag for each item of an Operational WCD\. You need special [authorization](150-authorizations.md) to print an operational tag\. We distinguish between the first printout \(original\) and the following printout \(copy\)\.

Operational tags are normally printed in the [operational cycle](123-operational-cycle.md) \. However, you can also bring the printout forward in time\. This is necessary when you perform a revision, as all the shop papers must be prepared in advance\.

There are two types of operational tags:

- Operational tag

This operational tag is given on site to a technical object and indicates that the technical object is tagged \.

You can print operational tags in the first tagging phase\. When printing an operational tag, the status PTAG \( Tag printed \) is set in the Operational WCD item\.

You can define possible tag print formats in [Customizing for Work Clearance Management](152-printing.md) \. You specify the final print format in the Operational WCD\.

- Test tag

This operational tag is on site given to a technical object and indicates that the technical object is temporarily untagged

for testing purposes\.

You can print test tags in the first temporary untagging phase\. When printing a test tag, the status PTST \( Test tag printed \) is set in the Operational WCD item\.

You specify the printing format for test tags in Customizing for Work Clearance Management by assigning a corresponding print format for test tags to each tag print format\.

See also:

[Operational Cycle](123-operational-cycle.md)
