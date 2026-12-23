# Writing a Table into a Container
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3bfb475cc018c8e10000000a42189e.html?locale=en-US&version=202510.001

## Prerequisites

The following prerequisites must be fulfilled in order to write a multiline field value into a container:

- The container must have been
  [created and initialized](396-declaration-and-initialization-of-a-container.md).
- For function modules, the include file <
  `CNTN01`> must be incorporated in the program. For ABAP classes, the include files <
  `CNTN02`> and <
  `CNTN03`> must be incorporated. For more information, see
  [Macro Instructions for Processing a Container](395-macro-instructions-for-processing-a-container.md).

  > **Note**
  >
  > These prerequisites are always fulfilled if you are in the
  > implementation program. The container is then addressed with the name
  > `CONTAINER`.

## Procedure



1. Create a variable for the table.

   > **Caution**
   >
   > If the container is used in a workflow binding, you must ensure that the table has the same
   > data type reference as the container element defined in the container definition.
2. Assign values to the table.
3. Write the table into the container using the following macro instruction:

   `SWC_SET_TABLE <Container> <ContainerElement> <Value>.`

   > **Caution**
   >
   > Upper and lower case are not distinguished for the container element ID. If the container is used in the binding of a workflow, you must ensure that a container element of the same name is defined in the container definition.

   > **Note**
   >
   > To append a value to a table, you must first read the table from the container, then append the value, and finally write the table back into the container.

## Results

If the container element with this ID is not yet in the container, it is inserted into the container with its value. If there is already a container element with this ID in the container, the old value is overwritten with the new value.
