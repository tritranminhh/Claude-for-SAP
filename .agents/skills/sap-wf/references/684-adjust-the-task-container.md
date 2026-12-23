# Adjust the Task Container
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/257861aec9174680b23ce938e3b91141.html?locale=en-US&version=202510.001

## Context

All importing parameters of the task container, excluding the system parameters, are read and the start context of the `workflow capability within the SAP Workflow Management service` is generated. This context is rendered like this:

```
{
    "ExchangeData": {
        "AnyBo": {
            "Instid": "",
            "Typeid": "FORMABSENC",
            "Catid": "BO"
        },
        "AnyClassRef": {
            "Instid": "0001680294",
            "Typeid": "CL_SWF_FORMABSENC",
            "Catid": "CL"
        },
        "AnyStruct": {
            "Instid": "",
            "Typeid": "",
            "Catid": ""
        },
        "AnyTable": [],
        "AnySimpleTable": []
    }
}
```

Once the completion callback is triggered, all exporting parameters of the task container, excluding of the system parameters, are read
and are mapped back from the `workflow capability within the SAP Workflow Management service` context to the task
container.

You can use standard mapping in the workflow editor to map the parameters into the task container and back to the workflow container
once the task is completed.

## Procedure

1. Add your importing and exporting parameters into the task container.
2. Map from the workflow to the task and back.

   The transfer to the `workflow capability within the SAP Workflow Management service` and back is executed
   automatically. Be aware, that the naming follows fixed rules and you can't change it.

   > **Caution**
   >
   > Never change the terminating event definition of your copy of the generic extension task. This is the indicator of an
   > extension task and special handling is applied.
