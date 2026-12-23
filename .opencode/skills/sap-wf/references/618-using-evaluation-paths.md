# Using Evaluation Paths
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2779dbf0e95687e10000000a42189b.html?locale=en-US&version=202510.001

## Use

Evaluation paths are used in connection with the definition of
[rules](497-rule-resolution.md) and views.

> **Note**
>
> **Example**
> The evaluation path O-S-P describes the relationship chain
> **Organizational Unit** >
> **Position** >
> **Employee**.

Evaluation paths are used to select other objects from one particular organizational object. The system evaluates the organizational plan along the evaluation path.

> **Note**
>
> Starting from an organizational unit, evaluation path O-S-P is used to establish all persons who belong to this organizational unit or subordinate organizational units using their positions.

## Integration

The evaluation paths are defined in the standard system. The evaluation paths available include both elementary evaluation paths with just one relationship (for example
**A003**
**belongs to**,
**B007**
**is described by**), and complex evaluation paths (for example
**O-S-P**
**internal persons per organizational unit**, as described above).

You can use the evaluation paths available or define your own.

Evaluation paths can be tested and analyzed using the report
[RHSTRU00](616-organizational-management-administration.md).

## More Information

For more information, see
[Views](58-views.md).
