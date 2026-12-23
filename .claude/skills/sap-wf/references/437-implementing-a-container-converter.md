# Implementing a Container Converter
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/a849ad9c6dc64041ba8f51a93842a3b7.html?locale=en-US&version=202510.001

To handle method parameters that have been changed incompatibly, you have to
implement the `convert_container` method of the corresponding mapping
class.

## Context

> **Note**
>
> The implementation of a container converter does not require you to implement the methods
> that deal with key conversion and vice versa. If the key of the object type is
> not affected by the domain extension, just create a subclass of the
> `CL_SWO_KEY_CONVERTER_ROOT` class and redefine this method.

## Procedure

1. If the object type does yet have a mapping class, create a subclass of the
   `CL_SWO_KEY_CONVERTER_ROOT` class.

   You can copy the `CL_SWO_TEMPLATE_CONTAINER_CONV` class.
2. Redefine the `CONVERT_CONTAINER` method:

   | Method Name | Description |
   | --- | --- |
   | CONVERT\_CONTAINER | This method takes as input parameters the name of the invoked method, the source version, and the requested version. The container is passed as a changing parameter. As a result, the method must convert the container content from the source to the requested version. |
3. [Optional: ] If you have created a new mapping class, follow the subsequent steps:
   1. Run transaction `SWO1`.

      The **Business Object Builder: Initial Screen**
      screen is opened.
   2. In the Object/Interface Type input field, enter the name of the
      business object and press the Change
      button.

      The **Change Object Type** screen is opened.
   3. In the toolbar, choose the Basic Data
      button.
   4. In the **General** tab, choose the
      Edit button next to the Key
      Converter input field.

      The **Change Key Converter** dialog is opened.
   5. In the Key Converter input field, enter the name of the converter
      class.
   6. Confirm the dialog.
   7. Save the changes.
   8. Choose the button from the
      toolbar to generate the object type.

## Results

After the method is implemented, the business object runtime is able to convert
containers into the format that is required for the called system.
