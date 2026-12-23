# Installing the Converter
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/f0acbe532789b44ce10000000a174cb4.html?locale=en-US&version=2025.001

## Purpose

Converting original application files is not done with SAP tools, but by means of one or more converters from different vendors on the market.

A converter interface is part of the standard SAP system. This interface controls the conversion as well as the data exchange between the converter and the SAP system. Specify in Customizing of the SAP system how the conversion is run. For example, you can determine at what processing status the conversion is started automatically.

We strongly recommend that you read all instructions and notes from the converter’s manufacturer as well as from SAP before installing a converter to ensure that conversion fits optimally into your business processes.

## Requirements

The converter that you chose for conversion must be suitable for coupling with the SAP System. It is important that the converter runs in batch mode, this means without user entries.

## Installing the Converter and Communication Programs

Choose the computer where you want to install the converter.

This computer is the conversion server.

Note the following:

Some converters require additional hardware and software that must also be installed on the conversion server.

SAP recommends that you always leave the conversion server running, so that you can also make conversions at night and at the weekend.
You can set the conversion time for a converter in Customizing for **Conversion** under **Define Conversion**.

If other users also use the conversion server during the day, you may want to schedule the conversions to run at night. This ensures the availability of software licenses, and that users are not slowed down.

This is also true when you use an SAP application server as the conversion server. Otherwise the SAP system performance may be significantly reduced.

To ensure the reliable and efficient operation of the SAP system, SAP recommends that you do not use the application server as the conversion server.

You can set up as many conversion servers as required. The definition is done in Customizing for **Conversion**, under **Maintain Converter**.

Install the converter.

Please follow the manufacturer’s installation guidelines.

The SAP GUI can display the 3D format \*.jt.
If you want to convert CAD original application files into the.jt format, you can use the converter from Engineering Animation, Inc. (EAI). There is a SAP interface (CATIA) for this converter.

Install the following programs for communication between the SAP System and the converter.

| Program | Use |
| --- | --- |
| **sapftp** and **saphttp**  (Available on the SAP Client Installation CD) | Transports files between the SAP system and the conversion server |
| **ConvUtil** | Creates temporary directories  Deletes files from the conversion server |
| Program for communicating with converter (such as **ConvServSamp, ConvRfc2Corba** ) | Communicates between the SAP system and the converter |

You can find further information under: [Connecting the Converter](153-connecting-the-converter.md)

You will find the programs **ConvUtil, ConvServSamp** and **ConvRfc2Corba** on SAP server SapservX under the following path:~ftp/general/misc/converter.
It is highly recommended that you read [Hints on Communication Programs](152-hints-on-the-communication-programs.md) as well as the **readme.txt** file that is on the server under the archive **docu.SAR**. This file contains the most up-to-date information.

Set up an RFC destination for the program RunConvUtil.bat (for Windows NT) or **StartConvUtil** (for UNIX).

See also: [Setting up an RFC Destination for an RFC Server](161-setting-up-an-rfc-destination-for-a-rfc-server.md)

You can also create an RFC destination for the other three programs that you need.

If you do not set up RFC destinations for these three programs, and you leave the corresponding entries in Customizing blank (under **Maintain Converter** ), then they will be started automatically by program **ConvUtil,** with the name **ConvServ** or **ConvServ.bat, Sapftp** and **saphttp**. The start is done with the parameters that are necessary for communication with the SAP system.

## Notes

**Converting CATIA Files to Direct Model Files (\*.jt)**

If you specify the conversion of CATIA files into Direct Model files, note the following entries:

Follow the installation guidelines from EAI. Choose the settings in the configuration file in such a way that each CATIA file is converted into exactly
one Direct Model file.

Enter the configuration file in Customizing of **Conversion** for the conversion specification. Enter the configuration file in the activity **Enter Parameters for Conversion** according to the following convention:-z <Filename>)

The temporary path from where the files are checked out can be a maximum of 8 characters long.
