# Key Figures Used
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30f8dd846c18cae10000000a42189e.html?locale=en-US&version=202510.001

## Use

**Key Figures Used in the Standard**

Number

Number of work items for each selected characteristic.

Wait time

Cumulative wait time of the work items for the corresponding characteristic, in hours.

The wait time is the difference between the start of processing (= first switch to status
**in process**) and the creation time of the work item.

Working Time

Cumulative process time of the work items for the corresponding characteristic, in hours.

The process time is the difference between the end of processing (= switch to status
**completed**) and the start of processing (= first switch to status
**in process**) of the work item.

Total Time

The cumulative total time is the sum of wait time and process time (in hours).

Medium

The average total time in hours is the ratio of cumulative total time to the number of work items.

Dispersion

Dispersion (mean squared deviation) of the average total time.

**Optional Key Figures**

Average wait time: Tar\_Mittel

The average wait time in hours is the ratio of cumulative wait time to the number of work items.

Average process time: Net\_Mittel

The average process time in hours is the ratio of cumulative process time to the number of work items.

Dispersion: Wait time: Tar\_Sigma

Dispersion: Process time: Net\_Sigma

Wait time: Squared total: Tar^2\_Sum

Squared total of the wait times.

Process time: Squared total: Net^2\_Sum

Squared total of the process times.
