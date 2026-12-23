# Defining Method Containers
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3a0ec560a818c9e10000000a42189e.html?locale=en-US&version=202510.001

## Use

The method container holds the method parameters, which are used for information exchange between the caller of a method and the method. At runtime, method parameters are:

- Passed to the method (import parameters)
- Returned from the method (export parameters)

The definition of the parameters determines the interface of the method call.

The method container is called when the binding from the method to the single-step task is called.

## Features

All method parameters are container elements of the method container, which is created automatically by the system when the method is defined.

> **Note**
>
> The object reference to the object on which the method operates is not a container element of the method container.

You can display the content of the method container from the binding definition in the container editor.
