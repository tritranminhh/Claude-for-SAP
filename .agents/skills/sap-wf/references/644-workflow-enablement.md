# Workflow Enablement
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/faafe9d8e6134ef0a7895f6386af0045.html?locale=en-US&version=202510.001

This is to describe how to use the EPM scenario within SAP Business
Workflow.

To be able to use the various EPM business objects for modeling in SAP Business Workflow,
several wrapper classes are provided for the individual objects that implement the
marker interface `IF\_WORKFLOW`. These classes can
be referred to in elements of containers used in workflows, task definitions,
expressions and conditions as objects of type **ABAP class**. All
classes only provide read access to the underlying EPM object using the corresponding
CDS view from package `SEPM\_CDS\_REF`.

The following tables gives you an overview of the different EPM objects with ABAP classes and
CDS views used.

| EPM object | ABAP class | CDS view |
| --- | --- | --- |
| Purchase Order | CL\_SWX\_EPM\_PO | SEPM\_I\_PURCHASEORDER |
| Purchse Order Item | CL\_SWX\_EPM\_PO\_ITEM | SEPM\_I\_PURCHASEORDERITEM |
| Product | CL\_SWX\_EPM\_PROD | SWX\_EPM\_PROD |
| Business Partner | CL\_SWX\_EPM\_BP | SEPM\_I\_BUSINESSPARTNER |
| Address | CL\_SWX\_EPM\_ADDR | SEPM\_I\_ADDRESS |
| Employee | CL\_SWX\_EPM\_EMPL | SEPM\_I\_EMPLOYEE\_E |
| Text/Short text | CL\_SWX\_EPM\_TEXT | SEPM\_I\_SHORTTEXT |

> **Note**
>
> In addition to that, for the EPM scenario, a particular listener class
> `CL\_SWX\_EPM\_BO\_LISTENER` is available for
> creating events. As a subclass of the generic EPM BO listener class, its method
> `ON\_AFTER\_SAVE` is called whenever an EPM
> object is saved.
