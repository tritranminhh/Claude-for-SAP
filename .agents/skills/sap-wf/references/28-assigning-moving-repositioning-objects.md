# Assigning/Moving/Repositioning Objects
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef29e337fec2f9be10000000a42189d.html?locale=en-US&version=202510.001

## Use

An organizational plan depicts the functional relationships in your enterprise. To depict such relationships (the hierarchy of organizational units or the staffing of positions by persons, for example), you assign objects to each other. Objects can be

- **newly assigned** if they are not yet assigned.
- **moved**, that is, you end the object's current assignment in a structure and create a new assignment within the same structure.
- **repositioned** within a hierarchy level in a structure.

The following can be target positions:

- An
  **organizational unit** can be assigned to objects of the following types:

  Organizational Unit,
  Task,
  Standard Task,
  Workflow Template,
  Task Group
- A
  **position** can be assigned to objects of the following types:

  Organizational Unit,
  Task,
  Standard Task,
  Workflow Template,
  Task Group
- A
  **person (employee)** or
  **user** can be assigned to objects of the following types:

  Position,
  Task,
  Standard Task,
  Workflow Template,
  Task Group
- A
  **position** can be assigned to objects of the following types:

  Position,
  Task,
  Standard Task,
  Workflow Template,
  Task Group
- A
  **task**, a
  **standard task**, a
  **workflow template**, or a
  **task group** can be assigned to objects of the following types:

  Organizational Unit,
  Position,
  Job,
  Person,
  User,
  Task,
  Standard Task,
  Workflow Template,
  Task Group.

## Prerequisites

You are familiar with
[Validity](16-validity.md). Select a key date and preview period.

You can only assign
standard tasks,
workflow templates, and
task groups in the
**Organization and Staffing (Workflow)** view.

Which objects you can assign/move/reposition depends on which display type is currently in the
**overview area**. Check which assignments can be depicted in a particular case by choosing
. If necessary, check which assignments can be displayed in your particular case, using
.

For more information on the displays, see
[Displaying/Editing Objects](25-displaying-changing-objects.md).

## Procedure

**Assigning Objects**

1. Search for an object that already exists, but does not yet belong to the current structure. For more information, see
   [Finding Objects](22-finding-selecting-objects.md).
2. In the selection area, select the object that you want to assign to another object.
3. Holding down the left mouse button, drag the object to the target position. The target position can be an object in a structural display or a field in the staff assignments (list) display.

   The system assigns the object.
4. Save your entries by choosing
.

**Moving Objects**

1. In the overview area, select the object that you want to move.
2. Hold down the left mouse button and drag the object to the object to which you want to assign it.

   The object has moved and is therefore newly-assigned.
3. Save your entries by choosing
.

**Repositioning Objects**

1. In the overview area, select the object that you want to reposition.
2. Choose
   or
   to reposition the object in a higher or lower position within the hierarchy level.

   The object has been repositioned. Therefore, the sequence of objects on a hierarchy level has changed.
3. Save your entries by choosing
.

**Assigning/Moving Using a Pushbutton**

As an alternative to assigning or moving with drag & drop, you can also use the
pushbutton.

1. In the overview area, select the object that you want to assign to another object.
2. Choose
.

   The
   **Restrict allowed values** dialog box appears.
3. Search for the object that you want to assign, select it and then choose
.
4. Save your entries by choosing
.
