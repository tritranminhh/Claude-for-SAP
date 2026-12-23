# Creation of Events via Message Control
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3d091d70421617e10000000a42189b.html?locale=en-US&version=202510.001

## Use

One of the options for customer-specific creation of events is fully integrated in Message Control. For this, you must create a separate output type and
**declare 9** (workflow event) as
**transmission medium**.

## Prerequisites

This function is not available in a decoupled system.

## Features

Message control is used for the exchange of information between different partners.

**Scope of Delivery System**

**Delivery System**
`EVEN` ("trigger event") has been created as output type.

The program
`RVNSWE01` with the form routine
`CREATE_EVENT` is the standard
**processing program** for sending the message.

The event ID and object type that describe the event created are assigned to a message application in the table
`NAST`.
