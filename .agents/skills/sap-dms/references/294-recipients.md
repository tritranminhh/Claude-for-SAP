# Recipients
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/13e8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Name of the recipient who should receive a copy of the document.

Different recipient types are defined in the system. For example, you can distribute the documents to recipients who are maintained in central address management, SAPoffice, or as an organizational unit.

## Use

Documents in document management are distributed to predefined recipients who have either been defined in the system, or who can be reached using the SAPconnect interface.

If you think you will want to send documents to the same group of recipients again, you can group the recipients together in a [recipient list](296-recipient-lists.md).

## Structure

The data that you maintain for each recipient depends on the recipient type.

For example, the following recipient types are supported for documents:

- Internal user in central address management (CAM),

  for example, you enter the name
- SAPoffice recipient lists,

  for example, a personal distribution list and you enter a title
- External addresses in central address management (CAM),

  for example, you enter the name and the company
- Addresses and internal users

  for example, you enter the name and the address
- Organizational units

  for example, organizational unit, position, work center, person from the organizational structure department of the company

When you start the distribution, you can also enter recipients in the recipient list or the distribution order that no data exists for in the system. The master record for these recipients is created directly from the recipient list or the distribution order. This function is supported for the following recipient types:

- New Internet address
- New FAX number
- New RML address

  > **Note**
  >
  > The following recipients in the list of possible entries when you maintain a recipient list or a distribution order are of **no** significance for document distribution: SAP object instances and X.400 address.
  > You can enter a plotter as a recipient if the plotter has already been defined in Customizing for **Document Distribution**.

## Integration

You can use a distribution order to send several documents to several recipients. The [distribution type](303-defining-the-distribution-type.md) determines how the recipient receives the documents. The distribution types are based on the SAPoffice [communication types](304-distribution-type-and-communication-type.md).

The system generates a distribution order for each document and recipient. The individual orders are grouped together for each recipient and distribution type to form distribution order packages. These are then sent according to the distribution type.
