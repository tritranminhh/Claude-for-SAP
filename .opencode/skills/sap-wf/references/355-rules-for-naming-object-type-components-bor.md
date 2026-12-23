# Rules for Naming Object Type Components (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3c1106944e2b93e10000000a42189e.html?locale=en-US&version=202510.001

## Use

The following naming rules apply to each object type component's **ID**, **name**, and **description**:

**ID**

- The ID of an object type component must be **unique**. An ID already allocated to a key field, for example, can no longer be used as an ID for an attribute, a method or an event.
- The ID of a object type component has an identifying character. It has a **maximum of 20 characters**, and should be in **English** and comprehensible semantically. The ID begins with a letter, which is followed by letters, digits and underscores.
- **Upper/lower cases** are **not** significant for identification since only upper case is used. Upper case only can therefore be changed easily into upper/lower case. Upper/lower case always improves legibility even within a word.
- The ID of an object type component **should not repeat the ID of the object type or the object name**. The object type ID precedes the object type component ID in a list. The object type ID and object type component ID are separated with a period.

  > **Note**
  >
  > **Example**
  > Examples of object type component IDs of the object type `Material` are:
  > - Key field: `Material.Material`
  > - Attribute: `Material.Industry`
  > - Method: `Material.Display`
  > - Event: `Material.Created`

**Name**

This is a short, **language-dependent text** with a length of 20 characters. The name can be used on screens or dialog boxes to identify a component. Names should be language-dependent translations of the ID of the object type component. Neither the ID of the object type nor the object name should precede the object type component name.

**Description**

The description is an explanatory, **language-dependent text** with a length of 80 characters, which can be used in lists of components or for brief documentation.

**Key Fields**

**Key Fields**

The ID must be an English noun.

> **Note**
>
> If the ID is generated automatically from **ABAP Dictionary** fields, it should be checked afterwards.

**Attributes**

**Attributes**

The ID must be an English noun. The ID must be an English noun.

> **Note**
>
> If the ID is generated automatically from **ABAP Dictionary** fields, it should be checked afterwards. Be careful with abbreviations.

**Methods**

**Methods**

The ID must be an English verb in the basic form. If the method refers to a specific aspect, attribute or part of an object, put this reference in front in the ID.

> **Note**
>
> **Example**
> Method **ItemAdd**

**Events**

The ID must be an English verb that describes the status change.
