# Connecting the Converter
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/2be6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

There are several ways to connect a converter to the SAP System. You must consider the conversion results when selecting one. For example if you want to convert original application files from documents you must set up the conversion server differently than when you want to convert assemblies.

There are three ways to connect a converter to the SAP System.

| Method | Objects you want to convert | Transfer of parameters |
| --- | --- | --- |
| 1 | Individual original application files from documents | Parameters are transferred between the SAP System and the converter using files |
| 2 | Individual original application files of documents and assemblies |
| 3 | Individual original application files of documents and assemblies | Parameters are transferred between the SAP System and the converter using an RFC interface |

## 1. Method

You can convert individual original application files of documents using the converter connected with this method. You can use the compiled example server **ConvServSamp**. No previous programming knowledge is required. However, you need to modify the shell script or the batch files.

You can find examples on the SAP server **SapservX** in the directory ~ftp/general/misc/converter/.

The graphic shows how example converter **All2txt**, which creates a text file from each file, is connected to the SAP system using the first method. **ConvServSamp** is started by a shell-script file (such as ConvServ). This method uses the following conversion steps:

Information about the conversion is transferred from the SAP system to the **ConvServSamp** program using the RFC destination.

**ConvServSamp** stores the information as files on the conversion server and starts a shell-script file (in this case: StartConv) with various parameters.

The shell-script file (in this case: StartConv) calls the actual converter (here: **All2txt**) using the converter’s syntax. When you install your own converter you must modify the **StartConv** file in such a way that it is called with its special syntax instead of **All2txt**.

![diagram](images/153-connecting-the-converter-img1.png)

Below are tips and notes for the individual steps:

| Step | Note |
| --- | --- |
| Call **ConvServSamp** | You must enter the following parameters when calling **ConvServSamp**:  RFC parameter  Path name of the shell-script file that **ConvServSamp** this is to be started for conversion (using parameter-s<shell-script filename>)  If you also specify the parameter -ReadDocumentDetails, information about the document you are converting can be imported and saved as files.  Examples:  ConvServSamp -s c:\bat\StartConv.bat <RFC Parameter>  ConvServSamp -s $HOME/bin/StartConv <RFC Parameter> |
| **ConvServSamp** creates <WorkingDirectory>/Parameters.txt | The file <WorkingDirectory>/Parameters.txt is created before calling **StartConv** and contains the parameters that were maintained in Customizing of the conversion specification. In Customizing for Conversion you make the settings **Logistics****General** → **Conversion** → **Determine Conversion**.  Additional Files  The following files are also created when **ConvServSamp** is called using the parameter **-ReadDocumentDetails**:  **<WorkingDirectory>/Documentdata.txt**  **<WorkingDirectory>/Ecmdata.txt**  **<WorkingDirectory>/Documentdescriptions.txt**  **<WorkingDirectory>/Longtexts.txt**  **<WorkingDirectory>/ClassData.txt**  **<WorkingDirectory>/Objectlinks.txt**  **<WorkingDirectory>/Statuslog.txt**  **<WorkingDirectory>/ExportData.txt**  **<WorkingDirectory>/UserData.txt**  The files contain the data determined by the function module CAD\_GET\_TITLE\_BLOCK\_DATA. You can find information about the contents of the files in the documentation about the function module (export parameters DOCUMENTDATA and ECMDATA and the tables DOCUMENTDESCRIPTIONS, LONGTEXTS, CLASS\_DATA, OBJECTLINKS, STATUSLOG, EXPORT\_DATA, and USER\_DATA).    The files **Documentdata.txt** and **Ecmdata.txt** contain a line with the name and value of each element of the structures DOCUMENTDATA or ECMDATA. **<Name>** = **<Value>** (Example: DOCUMENTTYPE = DRW)  All other files contain a line for each line of the structure. Each line contains a value for each element of the structure from the table. The number of the columns is based on the width set in the SAP System. No limits are used. |
| **ConvServSamp** sets parameter values for **StartConv** | The example server **ConvServSamp** calls the **StartConv** file:  **StartConv <Version> <WorkingDirectory> <FileToConvert> <language> <ConverterTimeOut> <conversionName> <DocumentKey> <current\_user\_name> <sy\_language>**  ConvServSamp sets the special character” at the beginning and end of each of the parameter values <WorkingDirectory> <FileToConvert>, <DocumentKey>, <current\_user\_name>, and <sy\_language>" This keeps the Shell from interpreting the special character.  Each conversion has its own directory (<WorkingDirectory>) to which the converted files are written.  Parameter meanings:  < **Version>** (such as: 5): Which functions are supported by the current SAP System  **<WorkingDirectory>:** Working directory used for converted files  **<FileToConvert>:** Files you want to convert  **<language>:** Language for possible dialog boxes ('X' means no language selected)  **<ConverterTimeOut>:** Cancel conversion after this many minutes.  **<conversionName>:** Name for conversion  **<DocumentKey>:** Document keys in the following order 3 characters documenttype 25 characters: documentnumber 3 characters: documentpart 2 characters: documentversion  **<current\_user\_name>:** Name of user who started the conversion (implicit or explicit)  **<sy\_language>:** Language used by <current\_user\_name> |
| Modifying the **StartConv** file | Change the example file **StartConv** so that  This file starts your converter and  The file <WorkingDirectory>/Error.txt or <WorkingDirectory>/ConvPath.txt is created  After **StartConv** is completed **ConvServSamp** performs the following steps:  The first line of the file <WorkingDirectory>/Error.txt is transferred to the SAP System as an error message when  The file <WorkingDirectory>/Error.txt exists and  The first line of this file is not empty  If exit code of the shell-scripts (for example, StartConv) does not equal 0 (zero) the value is returned to the SAP system as an error.  If none of the above is true, the path name of the converted file from the file <WorkingDirectory>/ConvPath.txt is read. This file is automatically transferred to the SAP System and stored as a new original application file. |

## 2. Method

You can convert individual original application files of documents and assemblies using the converter connected with this method.

You can use the compiled example server **ConvServSamp**. No previous programming knowledge is required. However, you need to modify the shell script or the batch files.

Many of the steps are very similar to those in the previous method.

The following overview shows information about files and parameters that are processed for converting assemblies only.

| Activity | Note |
| --- | --- |
| **ConvServSamp** creates <WorkingDirectory>/ ConvStructFilename.txt | Before calling **StartConv** the <WorkingDirectory>/ConvStructFilename.txt is created by **ConvServSamp**.  Each line of this file contains the following parameters:  parent\_guid[38] ID of the father of this part  guid[38] ID of this part  file\_changed[1] If the part was changed (currently not supported)  filename[255] Path name of the part  The format is fixed. There is no separator between the entries. |
| Converter creates <WorkingDirectory>/ConvPathAndMatrix.txt | The converter creates <WorkingDirectory>/ConvPathAndMatrix.txt instead of the file <WorkingDirectory>/ConvPath.txt. This file is not read when the file <WorkingDirectory>/ConvPath.txt exists.  Each line of this file contains the following parameters:  parent\_guid[38] ID of the father of this part (as entered)  guid[38] ID of this part (as entered)  Filename[255] Path name of the part path name: Must not contain any empty spaces, end with empty or end of line  The format for these three parameters. There is no separator between the entries.  If the path name is not yet at its end, it must contain 13 real numbers. There has to be an empty space between these: locox, locoy, locoz, axis1x, axis2x, axis3x, axis1y, axis2y, axis3y, axis1z, axis2z, axis3z, scale  The transformation matrix is used to describe the relative position of the part to the father.  If there is more than one instance, then each instance must have its own line. These lines must be identical except for the transformation matrix. |

## 3. Method

You can change the example server **ConvServSamp** when you do not want to transfer your conversion parameters as files or when the first two methods do not meet your needs. You need to have programming knowledge (of C source code) to make this change.

You will find the C source code for the RFC Server ConvServSamp on the SAP Server **SapservX** in the following directory: ~ftp/general/misc/converter/source.SAR

The converter is called from the SAP System as follows:

CALL FUNCTION 'ASSEMBLIE\_CONVERTER'

DESTINATION wa\_converter\_dests-conv\_dest

EXPORTING interface\_version = interface\_version

output\_directory = output\_directory

language = isola

sy\_language = sy\_isola

timeout\_minutes = timeout\_minutes

conversion\_name = wa\_conv\_requested-handle

document\_key = document\_key

current\_user\_name = sy-uname

IMPORTING error\_message = error\_message

return = bapireturn

TABLES ti\_conv\_struct\_filename = t\_conv\_struct\_filename

ti\_parameters = te\_parameters

te\_conv\_path\_and\_matrix = ti\_conv\_path\_and\_matrix

You can find information about the type and structure of the fields in the **ConvServ.h** file.

See below for more information about the use of individual fields.

**Entries for the Converter**

| Input | Use |
| --- | --- |
| interface\_version(int, for example 3) | Indicates which functions are supported by the current SAP version |
| output\_directory(char \*255) | Working directory to which the converted files are sent |
| Language (char \*2, such as DE or EN) | Language for the error messages in the SAP System |
| sy\_language (char \*2, such as DE or EN) | Language with which the user who started the conversion logged onto the SAP system. |
| Timeout\_minutes (int, such as 30) | Time in minutes after which the conversion is cancelled as not successful |
| conversion\_name (char \*32) | Name for uniquely identifying the conversion |
| Document\_key (struct DOCUMENT\_KEY) | Key of the document that you want to convert |
| Current\_user\_name (char 12\*) | User who started the conversion |
| ti\_conv\_struct\_filename (table) | Structure and path name See: **Converting Assemblies**, <WorkingDirectory>/ConvStructFilename.txt |
| ti\_parameters (table) | See: **Converting Original Application Files of a Document**, <WorkingDirectory>/Parameters.txt |

**Output of the Converter**

| Output | Use |
| --- | --- |
| te\_conv\_path\_and\_matrix (table) | Here you can transfer the converted file and the transformation matrix and/or an error message (in 2 table lines) for the file you entered.  msg\_type = ' ' (Blank) The table lines (struct CONV\_PATH\_AND\_MATRIX) contain a converted files and possibly transformation matrix transformation\_matrix\_valid = 'X' See: **Converting Assemblies**, <WorkingDirectory>/ConvPath.txt)  msg\_type <> ' ' (Blank) The table line (struct CONV\_PATH\_AND\_MATRIX\_ERR) contains an error message. |
| error\_message (struct MESSAGES) | Error Messages:  msg\_type = ' ' (Blank) No error  msg\_type = ‘W’ Warning: The file was converted, however there is still a problem that the user should know about  msg\_type = ‘E’ Error: File or assembly could not be converted  msg\_type = 'F' There are error messages in te\_conv\_path\_and\_matrix; parts of the assembly or the entire assembly could not be converted.  msg\_type = 'L' Not all licenses required for conversion are available. The converter will be available later, but without input from an administrator.  msg\_type = 'C' System error that requires input form the administrator (for example hard drive is full)  If all other fields (except msg\_type and msg\_txt) are released, a long message that has up to 200 characters can be entered in the msg\_txt. |
| return (struct BAPIRET2) | Error messages can also be added to this structure (optional) |

The RFC server must also contain the function CONV\_SERV\_ABOUT. You can use it straight from the example **ConvServSamp.c**.without making any changes.
