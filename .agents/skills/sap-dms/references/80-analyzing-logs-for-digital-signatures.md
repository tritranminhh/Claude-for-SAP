# Analyzing Logs for Digital Signatures
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/75d7b65334e6b54ce10000000a174cb4.html?locale=en-US&version=2025.001

## Use

You can use this procedure to get an overview of the course that the signature processes took, and evaluate all activities performed in the
course of the signature process.

> **Note**
>
> If you only want to analyze the security-relevant events that occurred both in the context of digital
> signatures and during other activities in the SAP system, use the CCMS alert monitor to analyze the Security Audit Log instead (see [Alert Monitor](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4907442b4cab209ce10000000a42189d.html?locale=en-US&version=2025.001)).

## Procedure

1. Call up the log for the digital signature, for example, in the SAP Easy Access menu under **Production Process** → **Process Management** → **Evaluations** → **Log for Digital Signature** (transaction `DSAL`).
2. Enter the criteria for log selection and choose **Execute**.

   The overview of the logs that the system selected appears. The following data is
   displayed:
   - In the upper screen area, the logs' header data, that is, the date and time, the signatory name, the number of log messages, and
     the reason for the signature

     There is exactly one log for each signature attempt.
   - In the lower screen area, the messages of the logs selected, that is, the result of the signature steps and all relevant signature
     dataMessages are marked according to their type, and logs are marked according to the most serious message type they contain:

   Icons of Message Types

   |  |  |
   | --- | --- |
   | **Icon** | **Message Type** |
   |  | Information |
   |  | Warning |
   |  | Error |
   |  | Termination |

   In addition, the following log classes are highlighted in different colors:

   Text Colors of Specific Log Entries

   |  |  |
   | --- | --- |
   | **Log or Error Class** | **Text Color** |
   | Signature process canceled | Log red, message highlighted in yellow |
   | Wrong password, name not maintained, missing `SSF` info | Log and message highlighted in yellow |
3. Use the following functions to analyze the logs:

   - If you only want to display messages of a particular type, choose the corresponding
     icon in the symbol bar at the bottom of the screen.
   - If you only want to display messages of a particular log, double-click the log in the upper screen area. When you double-click the
     higher-level node, the system again displays all logs of the corresponding object type.
   - To display the long text for a message, choose in the corresponding line in the lower area of the screen.

> **Note**
>
> The described procedure is also applicable if you have activated the class-based signature tool framework for approving your batch records
> as described in SAP Note [2868627](https://me.sap.com/notes/2868627).
> The log files written for the signature processes that use the new signature object of the batch
> record are also displayed in transaction `DSAL`. These new log files
> can also be displayed and evaluated using transaction `DSLOG`. This
> transaction is designed for monitoring and analyzing signature processes that are using the class-based signature tool framework. For more
> information, see:
> - [Monitoring and Logging of Signature Processes](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/2a8d77def0524f97baec853d8efc1897.html?locale=en-US&version=2025.001)
> - [Display of the Signature Log (Transaction DSLOG)](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/29707f852d194d24b4718f4284d5d5b2.html?locale=en-US&version=2025.001)
> - [Evaluating the Digital Signature Log](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/1cd91f64521d45658aa0227fdc578f60.html?locale=en-US&version=2025.001)
