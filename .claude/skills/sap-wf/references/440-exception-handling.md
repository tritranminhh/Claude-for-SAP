# Exception Handling
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4834ace1f36d4baf9ff676d7035fb47e.html?locale=en-US&version=202510.001

## Macro exit\_with\_runtime\_exception

### Syntax

```
exit_with_runtime_exception <exception>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| exception | An exception of `cx_swo_runtime_error` type. The error message is passed back to the caller of the method. |

### Remark

The macro can be used only within method implementations. It has been added in order
to support the new exception classes.
