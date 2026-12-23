# Unit 1: Creating an Organizational Plan
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f302dc083e61616e10000000a42189b.html?locale=en-US&version=202510.001

## Use

An organizational plan consists of the organizational units that exist in the company. The organizational units are linked together in a hierarchical reporting structure. However, they can also be created independently of each other.

To create a new organizational plan, you create a root organizational unit. This is the highest unit within the organizational plan (for example, the Executive Board). You then construct the organizational plan, starting at the root organizational unit and working downwards.

## Procedure

**Creating Root Organizational Units**

1. Choose **Tools** → **Business Workflow** → **Development** → **Definition Tools** → **Organizational Management** → **Organizational Plan** → **Create**.
2. Confirm the validity period proposed in the **Creating a Root Organizational Unit** dialog box.

   This takes you to the **Create Organization and Staffing (Workflow)** screen. This user interface is divided into four screen areas:

![diagram](images/10-unit-1-creating-an-organizational-plan-img1.png)

1. On the **Basic Data** tab in the details area, enter an **abbreviation** and a **name** in the **Organizational unit** input fields for your root organizational unit.

   - **Abbreviation:****<ini>**`_org`
   - **Name:** <`Organizational plan (`**ini**`)`>
2. Choose.

The root organizational unit you have just created is then selected in the overview area.

**Creating Further Organizational Units**

**Starting from the root organizational unit, you create subordinate organizational units.** In this unit, you will create two further organizational units.

1. Choose -> **Organizational Structure**, and select your root organizational unit.
2. Choose.

   A new organizational unit is now created below the root organizational unit.
3. In the details area, enter an abbreviation and a description for the **Organizational unit** in the input fields:

   - **Abbreviation:** < **ini**`_org_vk`>
   - **Name:**< `Sales (`**ini**`)`>

   > **Note**
   >
   > When determining the validity period of objects and relationships, the system takes the validity period of the superordinate object as the default.
   > If you want to change the validity period for the organizational units to be created and their relationships, change the values in the corresponding input fields in the details area.
4. Select your root organizational unit.
5. Choose.

   A new organizational unit is now created below the root organizational unit.
6. In the details area, enter an abbreviation and a description for the **Organizational unit** in the input fields:

   - **Abbreviation:** < **ini**`_org_fe`>
   - **Name:** <`Research and development(`**ini**`)`>
7. Choose.

   > **Note**
   >
   > You can also include existing organizational units in your organizational plan. To do so, drag them from the selection area to your organizational plan.

**Moving Organizational Units**

If changes are made to the organizational plan of your company, you can reassign the organizational units involved.

> **Note**
>
> If you reassign organizational units, note the following:
> - If you change the assignment of an organizational unit, you also change the associated relationship records.
> - If the validity period of the new relationship overlaps with the validity period of the original relationship, the system delimits the validity period of the original relationship accordingly.
> - Root objects cannot be reassigned. In your example, the root object has the abbreviation **ini**`_org`.

1. Select the organizational unit that you want to reassign in the selection area.
2. Drag it to the organizational unit that you want to reassign it to in the hierarchy.

**Delimiting Organizational Units**

You delimit organizational units if you want to change their validity period, that is, bring forward the validity end date.

> **Caution**
>
> When you delimit objects (in this case, organizational units), all of the associated links are automatically delimited at the same time.

1. Double-click the organizational unit to open the details view.
2. Switch to the display with periods. Choose.
3. Change the entry in the **Valid to** field.

   > **Note**
   >
   > You can only change a period if you change another entry of the organizational unit at the same time. For example, change the description.
