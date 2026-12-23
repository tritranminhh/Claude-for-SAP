# Container Conversion
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/7499a315a3ea48ee865a606bd1a5c3f4.html?locale=en-US&version=202510.001

Even if the key of the object type is not directly affected by the domain extension, it
may still be necessary to increase the version of the object type. This is the case if the
object type contains methods that are called differently due to the extension.

Take, for example, a method with a parameter that is defined with a structure having the
following fields (`BORTEST_PARAM_STRUCTURE`), before and after the field
extension:

| Old domain | | Extended domain | |
| --- | --- | --- | --- |
| FIELD1 | SHORT\_FIELD | FIELD1 | LONG\_FIELD |
| FIELD2 | SHORT\_FIELD | FIELD2 | SHORT\_FIELD |
| FIELD3 | SHORT\_FIELD | FIELD3 | SHORT\_FIELD |
| RESULT | NUMC4 | RESULT | NUMC4 |

Consider a remote method call between a system that still has the old field length, and a
system with the extended field length. As the data containers that are used to carry the
parameters contain them in concatenated form, this change to the parameter definition
will lead to an incorrect data transport between the systems. Neither the calling system
nor the called system will receive the intended data.

In order to resolve this issue, the parameters can be converted to a format that is understood
by the called system and the calling system, respectively. The system assumes that the
version of the containers always adheres to the version of the object key that was used
during the instantiation. This default behavior can be overridden by passing the
container version directly during the method call. The new
`CONTAINER_VERSION` parameter of `SWO_INVOKE` function
module has been introduced for this purpose.

The following diagram shows an invocation of a method in a remote system using a higher object
key version. During the instantiation (`SWO_CREATE` function module), the
key is converted to its final representation in the remote system.

Whenever methods are invoked for this instance, the converted key is passed to the remote
system in order to identify the instance. The called system detects that the object type
version in the calling system is lower than the current type version. As a consequence,
the container is upgraded to the current version prior to the method call. After the
method call, the container is downgraded to the caller version.

The communication to a system with a lower object type version is similar; however, in this
case the key and container conversions take place on the calling side.

In order to achieve this, a different method of the converter class has to be implemented:
`CONVERT_CONTAINER`. The implementation of this method is required
if, and only if, at least one method has a non-scalar parameter (structure or table)
that was changed incompatibly. All changes, with the exception of adding new fields, are
incompatible in this regard. This implies that it is not necessary to implement this
method:

- …in the case where methods are implemented by BAPIs since incompatible parameter changes are
  not allowed for BAPIs.
- …if scalar parameters have been changed

![Method invocation from a system with a lower object type version to a remote system with a higher object type version](images/436-container-conversion-img1.png "Method invocation from a system with a lower object type version to a remote system with a higher object type version")Method invocation from a system with a lower object type version to a remote system with a higher object type version
