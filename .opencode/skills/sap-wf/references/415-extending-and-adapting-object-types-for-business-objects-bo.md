# Extending and Adapting Object Types for Business Objects (BO)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/ba4c3967375e4e8faf9d768ca1413ce6.html?locale=en-US&version=202510.001

Instances of business object (BO) types are identified by the values of their key
fields. Extending the business object domain, for example, by increasing the length of the
material number, requires the adaptation of the key domain in order to be able to address
all business entities. This adaptation has to be done in a way that does not invalidate keys
of the former domain. Another consequence of the domain extension are changes in the way the
object types are used.

## Extending the Key Domain

The extension of a domain can affect business object types in two ways:

- If the domain is used for the type definition of the key attributes, the
  extension will change the object key.
- If the domain is used for the type definition of structured method
  parameters, the extension may change the parameters incompatibly.

If a business object type is affected by the extension, it is necessary to increase the
version of the object type. Since the Business Object Repository (BOR) has to be
able to distinguish former and new object keys, the last 4 characters of the key are
used for a 4-digit version number of the key. An empty version number (just spaces)
is treated as version 0000. Since keys of BO types are limited to 70 characters, the
object key itself must therefore not be longer than 66 characters. Object types that
use longer keys have to be kept unchanged, and new object types have to be defined
that are able to handle the extended domain. If the key length were to exceed 66
characters after the domain extension, technical keys would have to be introduced in
order to adhere to the 66 character limit.

After the business object type version has been increased, the system must still be able to
process keys and containers that were created for the old version. Such old keys may
still, for example, be stored in database tables or may be sent from another system
that does not support the new version. To facilitate the required conversion, you
have to implement a mapping class for each object type that has more than one key
version. Subtypes inherit the mapping class of their respective supertype, but it is
possible to redefine the mapping class of a subtype.

## Implementation Overview

![Overview that displays the involved entities](images/415-extending-and-adapting-object-types-for-business-objects-bo-img1.png "Overview that displays the involved entities")Overview that displays the entities involved

The definition of a business object type involves the following three main parts:

- The metadata that defines the key, the attributes, method signatures, and
  events
- The object program that contains the implementation of all methods
- [Optional:] The mapper class that contains the implementation of the
  conversion algorithms

The `<CNTN0x>` includes as well as the
`<CNTN01_SWC>` include contain useful macros for the
implementation of the object program. Furthermore, the macros can be used inside the
application coding in order to access business object types.

In contrast to ABAP application programming, where macros are supposed to be used,
external users must use the RFC-enabled function modules of the BOR API. For this
purpose, the central `SWO_CREATE` and `SWO_INVOKE` modules
have been extended with new parameters, and further function modules have been
introduced.

In the subsequent chapters, you will find further information on how to define object type
versions and how to use object types with versions.
