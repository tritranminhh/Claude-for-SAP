# Add a Tile to SAP Task Center
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/0ea3d52d95174f8fa16472d636faa7d3.html?locale=en-US&version=202510.001

You can enable users to add a tile to navigate to SAP Task Center in the SAP Fiori
Launchpad.

## Prerequisites

You created a communication arrangement. For more information, see sap-ot O2O class="- topic/xref " href="913ff1a47a6447e3b7bee17fa6f275ff.xml" text="" desc="" xtrc="xref:1" xtrf="file:/home/builder/src/dita-all/hdw1757405544037/loioa602ff71a47c441bb3000504ec938fea\_en-US/src/content/localization/en-us/0ea3d52d95174f8fa16472d636faa7d3.xml" output-class="xref" outputTopicFile="file:/home/builder/tp.net.sf.dita-ot/2.3/plugins/org.dita4publishers.html5/xsl/map2html5Content.xsl"  or sap-ot O2O class="- topic/xref " href="107ee140b88f4c7ea04e741dc172bb22.xml" text="" desc="" xtrc="xref:2" xtrf="file:/home/builder/src/dita-all/hdw1757405544037/loioa602ff71a47c441bb3000504ec938fea\_en-US/src/content/localization/en-us/0ea3d52d95174f8fa16472d636faa7d3.xml" output-class="xref" outputTopicFile="file:/home/builder/tp.net.sf.dita-ot/2.3/plugins/org.dita4publishers.html5/xsl/map2html5Content.xsl".

## Procedure

1. Create an RFC destination of type `G` using transaction
   `SM59` pointing to the UI host of SAP Build Work
   Zone with the path prefix of a work zone site, where the **Task Center
   Web** app is configured with intent
   `taskcenter-display`.
2. Create the mapping for the system alias `EXT_TC` to the new RFC
   destination in maintenance view `/UI2/V_ALIASMAP` with
   transaction `SM30`.
3. Create a Fiori catalog with transaction `/UI2/FLPCM_CONF resp.
   /UI2/FLPCM_CUST` with tile and target mapping for intent
   `WorkflowTask-displayExternalInbox` (Fiori ID
   F4488) from technical catalog
   `SAP_BASIS_TCR_T`.
4. Create a PFCG role, assign the Fiori catalog to the role menu, generate the
   authorization profile and assign the role to the business users.

## Results

Business users can create a tile for Task Center on their
homepage using the **App Finder**.
