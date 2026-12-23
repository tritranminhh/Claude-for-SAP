# Definition of a Container
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3a0f8360a818c9e10000000a42189e.html?locale=en-US&version=202510.001

## Use

The elements of a
container are described with ID,
data type reference and other properties.
**Container definition** is carried out with the container editor.

> **Note**
>
> The container is stored in an XML table. The structure persistence is still available for workflows that were created before Release 6.10. Here, the tables used until Release 4.6D are used. You are to use the XML tables.

## Integration

A container definition is not an independent action. Container definitions are
**always** carried out within a definition tool using the editor provided.

## Features

**Container definition**

To describe which data a container can hold at runtime, of which type and under which ID, the container must first be defined. This container definition defines which container elements a container holds. You can define the following containers as required:

- [Method container](333-defining-method-containers.md)
- [Event container](334-definition-of-event-container.md)
- [Rule container](499-rule-container.md)
- [Task container](196-definition-of-the-task-container.md)
- [Workflow container](171-definition-of-the-workflow-container.md)

  > **Note**
  >
  > Usually containers are already defined. These containers hold standard container elements defined by the workflow system. These container elements will often be adequate for your requirements meaning that a more extensive container definition will not be necessary.

**Container Instance**

A container instance is an instance of a container at runtime. It contains a value of the defined data type for each container element.

If a container contains elements that refer to structures and you use the
[structure persistence](168-control-tab-page.md), you can optimize the saving of the container. To do this, condense the containers and check whether these container elements should be saved independently. For more information, see
[Workflow Runtime Administration](528-workflow-runtime-administration.md).

**Binding**

Values can be assigned to container elements in different ways.

- Value assignment using a
  [binding](335-definition-of-binding.md) from another container according to a binding definition carried out previously.
- Value assignment directly to a container instance in the program of an application.
- Value assignment with an initial value determined at definition time when the container instance is created.

  > **Note**
  >
  > If a target container from a source container element is to be filled with a binding at runtime and if the source container element is initial, then determine in the options of the binding instruction whether the target container element is changed.

When processing container instances within a program for object type implementation (write and read accesses), use the
[macro instructions](395-macro-instructions-for-processing-a-container.md) provided.

## Activities

You can perform these activities from the container editor. The editor is called at the following places:

- For the method container or the event container in the
  **Business Object Builder**.

  > **Note**
  >
  > When you create a method parameter or an event parameter, it is automatically stored in the relevant container.
- For the task container or the workflow container in the task definition or the workflow definition
- For the rule container in the definition of the rules for agent determination

**Creating Container Elements**

To
[create a new container element](172-creating-container-elements.md), select
.

**Editing container elements**

Double-click on the relevant table entry to edit a container element.

**Copying, cutting, or pasting container elements**

You select an element in a container by positioning the cursor on the relevant line and choosing
. You can copy or cut selected container elements. If they are pasted in again, you must rename them.

**Display conventions**

The following conventions apply in the container editor:

- Workflow system elements have a green background and are locked for processing
- Container elements with import or export indicator set have a gray background
- Local container elements have a white background

Container elements have the following symbols in the Workflow Builder:

- Local container element
- Container element with import indicator set
- Container element with import and export indicators set
- Container element with export indicator set
