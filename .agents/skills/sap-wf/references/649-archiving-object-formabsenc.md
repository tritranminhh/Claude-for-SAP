# Archiving Object FORMABSENC
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/1614943f42dc4da6b7a0d1c5b46274f4.html?locale=en-US&version=202510.001

You can use archiving object `FORMABSENC` to archive FORMABSENC.

**Tables**

`FORMABSENC` archives data from several tables. To check which tables these are, call up
transaction `SARA`, enter the
archiving object, and choose **Database Tables**.
You can display the relevant tables in the lower part of the
screen.

**Archiving
Classes**

`FORMABSENC` may trigger further archiving classes to write additional data, for example change documents,
into the archive. To check which
classes these are, call up transaction
`AOBJ`, select your
archiving object and choose **Archiving Classes
Used**.

**Programs**

To find out which programs this archiving object
offers, call up transaction `SARA`
enter the archiving object and press ENTER.

## Prerequisites

The following prerequisites must be fulfilled before a `FORMABSENC` can be archived:

- The archiving object instance must be in its final status.

## ILM-Related Information for the Archiving Object

You can use this archiving object with the `FORMABSENC` ILM object as part of SAP Information Lifecycle
Management. In
transaction `IRMPOL`, you can
create policies for residence or retention rules, depending on the
available policy category. Here you can also see the available time
references and which condition fields exist, and decide which of
them shall be used in which order to define your rule
structure.

The following
condition fields are available:

- Type of absence (holiday type)

The following
time references are available:

- Last day of absence

For more information, see sap-ot O2O class="- topic/xref " href="7fe188e04fdd462e8ec330bb80efc389.xml" text="" desc="" xtrc="xref:2" xtrf="file:/home/builder/src/dita-all/hdw1757405544037/loioa602ff71a47c441bb3000504ec938fea\_en-US/src/content/localization/en-us/bb3a77b9456c4484a50b534ca03e079a.xml" output-class="xref" outputTopicFile="file:/home/builder/tp.net.sf.dita-ot/2.3/plugins/org.dita4publishers.html5/xsl/map2html5Content.xsl".

## Defining Write Variants

When you schedule the archiving run, you must
enter an existing variant or create a new one. You can do so in transaction
`SARA`.

A write variant contains the parameters for the FORMABSENC that you want to archive.

SAP delivers the following parameters:

- Notification of absence (ID)
- Approval date
- Applicant

## Dependencies of FORMABSENC

When archiving the business object instance, the referenced work items are also archived.

## Displaying FORMABSENC Archived with FORMABSENC

Field catalog name: SAP\_FORMABSENC

Infostructure name: SAP\_FORMABSENC
