# Determining Whether an Object Exists
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/bce5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

**Use**

BAdI method OBJECT\_CHECK (Object Data Check) replaces the checks of the function module **object\_check\_[object].**

This implementation allows you to do the following:

- You can create links from document management to SAP objects that do not yet exist.

- When you release documents, you can check that the linked objects actually exist in the database. You can also make these checks when you are using BAPIs.

The application program must implement the checks in these methods. The passed parameter RUN\_NO\_ACTION should be set to ‘X’. In this case the module **object\_check\_[object]** is not called.

You can find further information on these methods and the corresponding parameters under: [Implementation Interface](244-implementation-interface.md).
