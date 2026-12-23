# Ensuring Correct Container Handling
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/9c99fc41d3294701bd83a68e47263540.html?locale=en-US&version=202510.001

Changes to central data elements also imply incompatible changes to ABAP Dictionary
structures. If such structures are used as method parameters, you will have to implement
mapping for the containers.

Check whether any of the ABAP Dictionary structures that are used for the declaration of method
parameters (multi-line or single-line) contain fields that have been extended and are
not located at the end.

If this is the case, continue as follows:

1. If it has not yet been done, create a mapping class or simply increase the version
   number.
2. Implement the `CONVERT_CONTAINER` method or extend it such that it can handle
   the affected methods.
