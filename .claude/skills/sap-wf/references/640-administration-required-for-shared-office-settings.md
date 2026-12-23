# Administration Required for Shared Office Settings
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f4109b0dd89535ce10000000a421937.html?locale=en-US&version=202510.001

## Use

After an approval a mail is sent to a recipient specified by the container element
`_WF_Initiator`. This container element contains the agent in the HR-specific form with the prefix
`US`.

## Procedure

So that a mail can be sent correctly to the various recipient types, the relevant recipient types must be declared in
**shared office settings**:

1. Choose
   **Tools** → **Business Communication** → **Office** → **Shared Office Settings**.
2. Set the indicator
   **Organizational Units** on the tab page
   **Addressing**.
