# Instantiating Business Objects
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/f835e37f8f9e4f7598a26ec09e85cc05.html?locale=en-US&version=202510.001

So that the object type version for which a key is valid can be identified, the version
is stored as part of the key. Each change to the object key also increases the version of
the object type:

![Example of the composition from an object key version](images/429-instantiating-business-objects-img1.png "Example of the composition from an object key version")Example of the composition from an object key version

Usually, keys are used that adhere to the currently valid object type version. This is achieved
using the `SWC_CREATE_OBJECT` macro, for example. In some cases, however,
the object keys are also persisted in database tables for later reference. In these
cases, it is important to adhere to the version that is stored as part of the key when
the object is instantiated again – in particular, if the current object type version
differs from the one of the key.
