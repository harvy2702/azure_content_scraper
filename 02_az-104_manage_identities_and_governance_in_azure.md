# Learning Path: AZ-104: Manage identities and governance in Azure

Source: https://learn.microsoft.com/en-us/training/paths/az-104-manage-identities-governance/

## Table of Contents

- [Module (1/6): Understand Microsoft Entra ID](#module-16-understand-microsoft-entra-id)
  - [Unit (1/8): Introduction](#unit-18-introduction)
  - [Unit (2/8): Examine Microsoft Entra ID](#unit-28-examine-microsoft-entra-id)
  - [Unit (3/8): Compare Microsoft Entra ID and Active Directory Domain Services](#unit-38-compare-microsoft-entra-id-and-active-directory-domain-services)
  - [Unit (4/8): Examine Microsoft Entra ID as a directory service for cloud apps](#unit-48-examine-microsoft-entra-id-as-a-directory-service-for-cloud-apps)
  - [Unit (5/8): Compare Microsoft Entra ID P1 and P2 plans](#unit-58-compare-microsoft-entra-id-p1-and-p2-plans)
  - [Unit (6/8): Examine Microsoft Entra Domain Services](#unit-68-examine-microsoft-entra-domain-services)
  - [Unit (7/8): Module assessment](#unit-78-module-assessment)
  - [Unit (8/8): Summary](#unit-88-summary)
- [Module (2/6): Create, configure, and manage identities](#module-26-create-configure-and-manage-identities)
  - [Unit (1/14): Introduction](#unit-114-introduction)
  - [Unit (2/14): Create, configure, and manage users](#unit-214-create-configure-and-manage-users)
  - [Unit (3/14): Exercise - assign licenses to users](#unit-314-exercise---assign-licenses-to-users)
  - [Unit (4/14): Exercise - restore or remove deleted users](#unit-414-exercise---restore-or-remove-deleted-users)
  - [Unit (5/14): Create, configure, and manage groups](#unit-514-create-configure-and-manage-groups)
  - [Unit (6/14): Exercise - add groups in Microsoft Entra ID](#unit-614-exercise---add-groups-in-microsoft-entra-id)
  - [Unit (7/14): Configure and manage device registration](#unit-714-configure-and-manage-device-registration)
  - [Unit (8/14): Manage licenses](#unit-814-manage-licenses)
  - [Unit (9/14): Exercise - change group license assignments](#unit-914-exercise---change-group-license-assignments)
  - [Unit (10/14): Exercise - change user license assignments](#unit-1014-exercise---change-user-license-assignments)
  - [Unit (11/14): Create custom security attributes](#unit-1114-create-custom-security-attributes)
  - [Unit (12/14): Explore automatic user creation](#unit-1214-explore-automatic-user-creation)
  - [Unit (13/14): Module assessment](#unit-1314-module-assessment)
  - [Unit (14/14): Summary and resources](#unit-1414-summary-and-resources)
- [Module (3/6): Describe the core architectural components of Azure](#module-36-describe-the-core-architectural-components-of-azure)
  - [Unit (1/9): Introduction](#unit-19-introduction)
  - [Unit (2/9): What is Microsoft Azure](#unit-29-what-is-microsoft-azure)
  - [Unit (3/9): Get started with Azure accounts](#unit-39-get-started-with-azure-accounts)
  - [Unit (4/9): Exercise - Explore interacting with Azure](#unit-49-exercise---explore-interacting-with-azure)
  - [Unit (5/9): Describe Azure physical infrastructure](#unit-59-describe-azure-physical-infrastructure)
  - [Unit (6/9): Describe Azure management infrastructure](#unit-69-describe-azure-management-infrastructure)
  - [Unit (7/9): Exercise - Create an Azure resource](#unit-79-exercise---create-an-azure-resource)
  - [Unit (8/9): Module assessment](#unit-89-module-assessment)
  - [Unit (9/9): Summary](#unit-99-summary)
- [Module (4/6): Azure Policy initiatives](#module-46-azure-policy-initiatives)
  - [Unit (1/8): Introduction](#unit-18-introduction)
  - [Unit (2/8): Cloud Adoption Framework for Azure](#unit-28-cloud-adoption-framework-for-azure)
  - [Unit (3/8): Azure Policy design principles](#unit-38-azure-policy-design-principles)
  - [Unit (4/8): Azure Policy resources](#unit-48-azure-policy-resources)
  - [Unit (5/8): Azure Policy definitions](#unit-58-azure-policy-definitions)
  - [Unit (6/8): Evaluation of resources through Azure Policy](#unit-68-evaluation-of-resources-through-azure-policy)
  - [Unit (7/8): Check your knowledge](#unit-78-check-your-knowledge)
  - [Unit (8/8): Summary](#unit-88-summary)
- [Module (5/6): Secure your Azure resources with Azure role-based access control (Azure RBAC)](#module-56-secure-your-azure-resources-with-azure-role-based-access-control-azure-rbac)
  - [Unit (1/8): Introduction](#unit-18-introduction)
  - [Unit (2/8): What is Azure RBAC?](#unit-28-what-is-azure-rbac)
  - [Unit (3/8): Knowledge check - What is Azure RBAC?](#unit-38-knowledge-check---what-is-azure-rbac)
  - [Unit (4/8): Exercise - List access using Azure RBAC and the Azure portal](#unit-48-exercise---list-access-using-azure-rbac-and-the-azure-portal)
  - [Unit (5/8): Exercise - Grant access using Azure RBAC and the Azure portal](#unit-58-exercise---grant-access-using-azure-rbac-and-the-azure-portal)
  - [Unit (6/8): Exercise - View activity logs for Azure RBAC changes](#unit-68-exercise---view-activity-logs-for-azure-rbac-changes)
  - [Unit (7/8): Module assessment](#unit-78-module-assessment)
  - [Unit (8/8): Summary](#unit-88-summary)
- [Module (6/6): Allow users to reset their password with Microsoft Entra self-service password reset](#module-66-allow-users-to-reset-their-password-with-microsoft-entra-self-service-password-reset)
  - [Unit (1/6): Introduction](#unit-16-introduction)
  - [Unit (2/6): What is self-service password reset in Microsoft Entra ID?](#unit-26-what-is-self-service-password-reset-in-microsoft-entra-id)
  - [Unit (3/6): Implement Microsoft Entra self-service password reset](#unit-36-implement-microsoft-entra-self-service-password-reset)
  - [Unit (4/6): Exercise - Set up self-service password reset](#unit-46-exercise---set-up-self-service-password-reset)
  - [Unit (5/6): Exercise - Customize directory branding](#unit-56-exercise---customize-directory-branding)
  - [Unit (6/6): Summary](#unit-66-summary)

---


## Module (1/6): Understand Microsoft Entra ID

> **Context**: Module (1/6): Understand Microsoft Entra ID

### Unit (1/8): Introduction

[Read in English](#)

# Introduction

Welcome to the Microsoft Entra ID learning module! Microsoft Entra ID is a cloud-based identity and access management service provided by Microsoft. Microsoft Entra ID is a comprehensive solution for managing identities, enforcing access policies, and securing your applications and data in the cloud and on-premises.

This module aims to equip you with a comprehensive understanding of the following:

* Describe Microsoft Entra ID.
* Compare Microsoft Entra ID to Active Directory Domain Services (AD DS).
* Describe how Microsoft Entra ID is used as a directory for cloud apps.
* Describe Microsoft Entra ID P1 and P2.
* Describe Microsoft Entra Domain Services.

Whether you're a beginner or an experienced IT professional, this module provides you with the knowledge and skills necessary to understand Microsoft Entra ID effectively. So, let's explore the exciting world of Microsoft Entra ID!

---

> **Context**: Module (1/6): Understand Microsoft Entra ID

### Unit (2/8): Examine Microsoft Entra ID

[Read in English](#)

# Examine Microsoft Entra ID

Students should be familiar with Active Directory Domain Services (AD DS or traditionally called just "Active Directory"). AD DS is a directory service that provides the methods for storing directory data, such as user accounts and passwords, and makes this data available to network users, administrators, and other devices and services. It runs as a service on Windows Server, referred to as a domain controller.

Microsoft Entra ID is part of the platform as a service (PaaS) offering and operates as a Microsoft-managed directory service in the cloud. Itâs not a part of the core infrastructure that customers own and manage, nor is it an Infrastructure as a service offering. While this implies that you have less control over its implementation, it also means that you donât have to dedicate resources to its deployment or maintenance.

With Microsoft Entra ID, you also have access to a set of features that arenât natively available in AD DS, such as support for multi-factor authentication, identity protection, and self-service password reset.

You can use Microsoft Entra ID to provide more secure access to cloud-based resources for organizations and individuals by:

* Configuring access to applications
* Configuring single sign-on (SSO) to cloud-based SaaS applications
* Managing users and groups
* Provisioning users
* Enabling federation between organizations
* Providing an identity management solution
* Identifying irregular sign-in activity
* Configuring multi-factor authentication
* Extending existing on-premises Active Directory implementations to Microsoft Entra ID
* Configuring Application Proxy for cloud and local applications
* Configuring Conditional Access for users and devices

![Diagram that shows the Microsoft Entra Connect Stack.](https://learn.microsoft.com/en-us/training/wwl-azure/understand-azure-active-directory/media/azure-active-directory-connect-stack-f1aae359.png)

Microsoft Entra constitutes a separate Azure service. Its most elementary form, which any new Azure subscription includes automatically, doesn't incur any extra cost and is referred to as the Free tier. If you subscribe to any Microsoft Online business services (for example, Microsoft 365 or Microsoft Intune), you automatically get Microsoft Entra ID with access to all the Free features.

Note

By default, when you create a new Azure subscription by using a Microsoft account, the subscription automatically includes a new Microsoft Entra tenant named Default Directory.

Some of the more advanced identity management features require paid versions of Microsoft Entra ID, offered in the form of Basic and Premium tiers. Some of these features are also automatically included in Microsoft Entra instances generated as part of Microsoft 365 subscriptions. Differences between Microsoft Entra versions are discussed later in this module.

Implementing Microsoft Entra ID isn't the same as deploying virtual machines in Azure, adding AD DS, and then deploying some domain controllers for a new forest and domain. Microsoft Entra ID is a different service, much more focused on providing identity management services to web-based apps, unlike AD DS, which is more focused on on-premises apps.

### Microsoft Entra tenants

Unlike AD DS, Microsoft Entra ID is multi-tenant by design and is implemented specifically to ensure isolation between its individual directory instances. Itâs the worldâs largest multi-tenant directory, hosting over a million directory services instances, with billions of authentication requests per week. The term tenant in this context typically represents a company or organization that signed up for a subscription to a Microsoft cloud-based service such as Microsoft 365, Intune, or Azure, each of which uses Microsoft Entra ID. However, from a technical standpoint, the term tenant represents an individual Microsoft Entra instance. Within an Azure subscription, you can create multiple Microsoft Entra tenants. Having multiple Microsoft Entra tenants might be convenient if you want to test Microsoft Entra functionality in one tenant without affecting the others.

At any given time, an Azure subscription must be associated with one, and only one, Microsoft Entra tenant. This association allows you to grant permissions to resources in the Azure subscription (via RBAC) to users, groups, and applications that exist in that particular Microsoft Entra tenant.

Note

You can associate the same Microsoft Entra tenant with multiple Azure subscriptions. This allows you to use the same users, groups, and applications to manage resources across multiple Azure subscriptions.

Each Microsoft Entra tenant is assigned the default Domain Name System (DNS) domain name, consisting of a unique prefix. The prefix, derived from the name of the Microsoft account you use to create an Azure subscription or provided explicitly when creating a Microsoft Entra tenant, is followed by the **onmicrosoft.com** suffix. Adding at least one custom domain name to the same Microsoft Entra tenant is possible and common. This name utilizes the DNS domain namespace that the corresponding company or organization owns. The Microsoft Entra tenant serves as the security boundary and a container for Microsoft Entra objects such as users, groups, and applications. A single Microsoft Entra tenant can support multiple Azure subscriptions.

### Microsoft Entra schema

The Microsoft Entra schema contains fewer object types than that of AD DS. Most notably, it doesn't include a definition of the computer class, although it does include the device class. The process of joining devices to Microsoft Entra differs considerably from the process of joining computers to AD DS. The Microsoft Entra schema is also easily extensible, and its extensions are fully reversible.

The lack of support for the traditional computer domain membership means that you can't use Microsoft Entra ID to manage computers or user settings by using traditional management techniques, such as Group Policy Objects (GPOs). Instead, Microsoft Entra ID and its services define a concept of modern management. Microsoft Entra IDâs primary strength lies in providing directory services; storing and publishing user, device, and application data; and handling the authentication and authorization of the users, devices, and applications. The effectiveness and efficiency of these features are apparent based on existing deployments of cloud services such as Microsoft 365, which rely on Microsoft Entra ID as their identity provider and support millions of users.

Microsoft Entra ID doesn't include the organizational unit (OU) class, which means that you can't arrange its objects into a hierarchy of custom containers, which is frequently used in on-premises AD DS deployments. However, this isn't a significant shortcoming, because OUs in AD DS are used primarily for Group Policy scoping and delegation. You can accomplish equivalent arrangements by organizing objects based on their group membership.

Objects of the Application and servicePrincipal classes represent applications in Microsoft Entra ID. An object in the Application class contains an application definition and an object in the servicePrincipal class constitutes its instance in the current Microsoft Entra tenant. Separating these two sets of characteristics allows you to define an application in one tenant and use it across multiple tenants by creating a service principal object for this application in each tenant. Microsoft Entra ID creates the service principal object when you register the corresponding application in that Microsoft Entra tenant.

---

> **Context**: Module (1/6): Understand Microsoft Entra ID

### Unit (3/8): Compare Microsoft Entra ID and Active Directory Domain Services

[Read in English](#)

# Compare Microsoft Entra ID and Active Directory Domain Services

You could view Microsoft Entra ID simply as the cloud-based counterpart of AD DS; however, while Microsoft Entra ID and AD DS share some common characteristics, there are several significant differences between them.

### Characteristics of AD DS

AD DS is the traditional deployment of Windows Server-based Active Directory on a physical or virtual server. Although AD DS is commonly considered being primarily a directory service, itâs only one component of the Windows Active Directory suite of technologies, which also includes Active Directory Certificate Services (AD CS), Active Directory Lightweight Directory Services (AD LDS), Active Directory Federation Services (AD FS), and Active Directory Rights Management Services (AD RMS).

When comparing AD DS with Microsoft Entra ID, itâs important to note the following characteristics of AD DS:

* AD DS is a true directory service, with a hierarchical X.500-based structure.
* AD DS uses Domain Name System (DNS) for locating resources such as domain controllers.
* You can query and manage AD DS by using Lightweight Directory Access Protocol (LDAP) calls.
* AD DS primarily uses the Kerberos protocol for authentication.
* AD DS uses OUs and GPOs for management.
* AD DS includes computer objects, representing computers that join an Active Directory domain.
* AD DS uses trusts between domains for delegated management.

You can deploy AD DS on an Azure virtual machine to enable scalability and availability for an on-premises AD DS. However, deploying AD DS on an Azure virtual machine doesn't make any use of Microsoft Entra ID.

Note

Deploying AD DS on an Azure virtual machine requires one or more extra Azure data disks because you shouldn't use drive C for AD DS storage. These disks are needed to store the AD DS database, logs, and the sysvol folder. The Host Cache Preference setting for these disks must be set to None.

### Characteristics of Microsoft Entra ID

Although Microsoft Entra ID has many similarities to AD DS, there are also many differences. Itâs important to realize that using Microsoft Entra isnât the same as deploying an Active Directory domain controller on an Azure virtual machine and adding it to your on-premises domain.

When comparing Microsoft Entra ID with AD DS, itâs important to note the following characteristics of Microsoft Entra ID:

* Microsoft Entra ID is primarily an identity solution, and itâs designed for internet-based applications by using HTTP (port 80) and HTTPS (port 443) communications.
* Microsoft Entra ID is a multi-tenant directory service.
* Microsoft Entra users and groups are created in a flat structure, and there are no OUs or GPOs.
* You can't query Microsoft Entra ID by using LDAP; instead, Microsoft Entra ID uses the REST API over HTTP and HTTPS.
* Microsoft Entra ID doesn't use Kerberos authentication; instead, it uses HTTP and HTTPS protocols such as SAML, WS-Federation, and OpenID Connect for authentication, and uses OAuth for authorization.
* Microsoft Entra ID includes federation services, and many third-party services such as Facebook are federated with and trust Microsoft Entra ID.

---

> **Context**: Module (1/6): Understand Microsoft Entra ID

### Unit (4/8): Examine Microsoft Entra ID as a directory service for cloud apps

[Read in English](#)

# Examine Microsoft Entra ID as a directory service for cloud apps

When you deploy cloud services such as Microsoft 365 or Intune, you also need to have directory services in the cloud to provide authentication and authorization for these services. Because of this, each cloud service that needs authentication will create its own Microsoft Entra tenant. When a single organization uses more than one cloud service, itâs much more convenient for these cloud services to use a single cloud directory instead of having separate directories for each service.

Itâs now possible to have one identity service that covers all Microsoft cloud-based services, such as Microsoft 365, Azure, Microsoft Dynamics 365, and Intune. Microsoft Entra ID provides developers with centralized authentication and authorization for applications in Azure by using other identity providers or on-premises AD DS. Microsoft Entra ID can provide users with an SSO experience when using applications such as Facebook, Google services, Yahoo, or Microsoft cloud services.

The process of implementing Microsoft Entra ID support for custom applications is rather complex and beyond the scope of this course. However, the Azure portal and Microsoft Visual Studio 2013 and later make the process of configuring such support more straightforward.

In particular, you can enable Microsoft Entra authentication for the Web Apps feature of Azure App Service directly from the Authentication/Authorization blade in the Azure portal. By designating the Microsoft Entra tenant, you can ensure that only users with accounts in that directory can access the website. Itâs possible to apply different authentication settings to individual deployment slots.

For more information, see [Configure your App Service app to use Microsoft Entra login](/en-us/azure/app-service/configure-authentication-provider-aad).

---

> **Context**: Module (1/6): Understand Microsoft Entra ID

### Unit (5/8): Compare Microsoft Entra ID P1 and P2 plans

[Read in English](#)

# Compare Microsoft Entra ID P1 and P2 plans

The Microsoft Entra ID P1 or P2 tier provides extra functionality as compared to the Free and Office 365 editions. However, premium versions require additional cost per user provisioning. Microsoft Entra ID P1 or P2 comes in two versions P1 and P2. You can procure it as an extra license or as a part of the Microsoft Enterprise Mobility + Security, which also includes the license for Azure Information Protection and Intune.

Microsoft provides a free trial period that can be used to experience the full functionality of the Microsoft Entra ID P2 edition. The following features are available with the Microsoft Entra ID P1 edition:

* **Self-service group management**. It simplifies the administration of groups where users are given the rights to create and manage the groups. End users can create requests to join other groups, and group owners can approve requests and maintain their groupsâ memberships.
* **Advanced security reports and alerts**. You can monitor and protect access to your cloud applications by viewing detailed logs that show advanced anomalies and inconsistent access pattern reports. Advanced reports are machine learning based and can help you gain new insights to improve access security and respond to potential threats.
* **Multi-factor authentication**. Full multi-factor authentication (MFA) works with on-premises applications (using virtual private network [VPN], RADIUS, and others), Azure, Microsoft 365, Dynamics 365, and third-party Microsoft Entra gallery applications. It doesn't work with non-browser off-the-shelf apps, such as Microsoft Outlook. Full multi-factor authentication is covered in more detail in the following units in this lesson.
* **Microsoft Identity Manager (MIM) licensing**. MIM integrates with Microsoft Entra ID P1 or P2 to provide hybrid identity solutions. MIM can bridge multiple on-premises authentication stores such as AD DS, LDAP, Oracle, and other applications with Microsoft Entra ID. This provides consistent experiences to on-premises line-of-business (LOB) applications and SaaS solutions.
* **Enterprise SLA of 99.9%**. You're guaranteed at least 99.9% availability of the Microsoft Entra ID P1 or P2 service. The same SLA applies to Microsoft Entra Basic.
* **Password reset with writeback**. Self-service password reset follows the Active Directory on-premises password policy.
* **Cloud App Discovery feature of Microsoft Entra ID**. This feature discovers the most frequently used cloud-based applications.
* **Conditional Access based on device, group, or location**. This lets you configure conditional access for critical resources, based on several criteria.
* **Microsoft Entra Connect Health**. You can use this tool to gain operational insight into Microsoft Entra ID. It works with alerts, performance counters, usage patterns, and configuration settings, and presents the collected information in the Microsoft Entra Connect Health portal.

In addition to these features, the Microsoft Entra ID P2 license provides extra functionalities:

* **Microsoft Entra ID Protection**. This feature provides enhanced functionalities for monitoring and protecting user accounts. You can define user risk policies and sign-in policies. In addition, you can review usersâ behavior and flag users for risk.
* **Microsoft Entra Privileged Identity Management**. This functionality lets you configure additional security levels for privileged users such as administrators. With Privileged Identity Management, you define permanent and temporary administrators. You also define a policy workflow that activates whenever someone wants to use administrative privileges to perform some task.

Note

Plans change frequently. Check Microsoft's website for the current plans and capabilities.

---

> **Context**: Module (1/6): Understand Microsoft Entra ID

### Unit (6/8): Examine Microsoft Entra Domain Services

[Read in English](#)

# Examine Microsoft Entra Domain Services

In most organizations today, line-of-business (LOB) applications are deployed on computers and devices that are domain members. These organizations use AD DSâbased credentials for authentication, and Group Policy manages them. When you consider moving these apps to run in Azure, one key issue is how to provide authentication services to these apps. To satisfy this need, you can choose to implement a site-to-site virtual private network (VPN) between your local infrastructure and the Azure IaaS, or you can deploy replica domain controllers from your local AD DS as virtual machines (VMs) in Azure. These approaches can entail additional costs and administrative effort. Additionally, the difference between these two approaches is that with the first option, authentication traffic will cross the VPN, while in the second option, replication traffic will cross the VPN and authentication traffic stays in the cloud.

Microsoft provides Microsoft Entra Domain Services as an alternative to these approaches. This service, which runs as part of the Microsoft Entra ID P1 or P2 tier, provides domain services such as Group Policy management, domain joining, and Kerberos authentication to your Microsoft Entra tenant. These services are fully compatible with locally deployed AD DS, so you can use them without deploying and managing additional domain controllers in the cloud.

![Diagram that shows the Microsoft Entra Domain Services Overview.](https://learn.microsoft.com/en-us/training/wwl-azure/understand-azure-active-directory/media/azure-active-directory-virtual-network-340081c4.png)

Because Microsoft Entra ID can integrate with your local AD DS, when you implement Microsoft Entra Connect, users can utilize organizational credentials in both on-premises AD DS and in Microsoft Entra Domain Services. Even if you donât have AD DS deployed locally, you can choose to use Microsoft Entra Domain Services as a cloud-only service. This enables you to have similar functionality of locally deployed AD DS without having to deploy a single domain controller on-premises or in the cloud. For example, an organization can choose to create a Microsoft Entra tenant and enable Microsoft Entra Domain Services, and then deploy a virtual network between its on-premises resources and the Microsoft Entra tenant. You can enable Microsoft Entra Domain Services for this virtual network so that all on-premises users and services can use domain services from Microsoft Entra ID.

Microsoft Entra Domain Services provides several benefits for organizations, such as:

* Administrators don't need to manage, update, and monitor domain controllers.
* Administrators don't need to deploy and manage Active Directory replication.
* Thereâs no need to have Domain Admins or Enterprise Admins groups for domains that Microsoft Entra ID manages.

If you choose to implement Microsoft Entra Domain Services, you need to be aware of the service's current limitations. These include:

* Only the base computer Active Directory object is supported.
* Itâs not possible to extend the schema for the Microsoft Entra Domain Services domain.
* The organizational unit (OU) structure is flat and nested OUs aren't currently supported.
* Thereâs a built-in Group Policy Object (GPO), and it exists for computer and user accounts.
* Itâs not possible to target OUs with built-in GPOs. Additionally, you can't use Windows Management Instrumentation filters or security-group filtering.

By using Microsoft Entra Domain Services, you can freely migrate applications that use LDAP, NTLM, or the Kerberos protocols from your on-premises infrastructure to the cloud. You can also use applications such as Microsoft SQL Server or Microsoft SharePoint Server on VMs or deploy them in the Azure IaaS, without needing domain controllers in the cloud or a VPN to local infrastructure.

You can enable Microsoft Entra Domain Services by using the Azure portal. This service charges per hour based on the size of your directory.

---

> **Context**: Module (1/6): Understand Microsoft Entra ID

### Unit (7/8): Module assessment

[Read in English](#)

# Module assessment

Choose the best response for each of the questions below.

## Check your knowledge

1.

What is a benefit of using Microsoft Entra ID versus Active Directory (AD)?

Microsoft Entra ID uses Kerberos authentication for access across applications

Microsoft Entra ID is a cloud-based identity solution

Microsoft Entra ID can query using Lightweight Directory Access Protocol (LDAP)

2.

In addition to the free features of Microsoft Entra ID, what is the minimum Premium version licensing needed to implement risk-based sign-ins?

Office 365

Microsoft Entra ID P2

Microsoft Entra ID P1

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (1/6): Understand Microsoft Entra ID

### Unit (8/8): Summary

[Read in English](#)

# Summary

Active Directory provides the core service of identity management. AD DS is the traditional on-premises solution, whereas Microsoft Entra ID is the cloud-based solution. Microsoft Entra ID is frequently adopted at first to facilitate authentication for cloud-based apps, but is capable of providing authentication services for the entire infrastructure. While they provide similar solutions, each offer different capability and are often used together to provide a best-of-breed solution. Microsoft Entra ID is offered as a free service, with paid tiers for additional capabilities, depending on an organization's needs.

### Learn more

* [What is Microsoft Entra ID?](/en-us/azure/active-directory/fundamentals/active-directory-whatis)
* [Compare Active Directory to Microsoft Entra ID](/en-us/azure/active-directory/fundamentals/active-directory-compare-azure-ad-to-ad)

---


## Module (2/6): Create, configure, and manage identities

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (1/14): Introduction

[Read in English](#)

# Introduction

Transitioning workloads to the cloud involves more than just moving servers, websites, and data. Companies need to think about how to secure those resources, by defining authorized users. Next, companies need to ensure that users only have access to data that they need, that user authorization is limited only create services available to them, and that users only perform operations authorized for them to perform. Access to cloud-based workloads is controlled centrally in two ways. First by providing a definitive identity for each user that they use for every service. Then second by ensuring employees and vendors have enough access to do their jobs.

Azure helps to make these sorts of challenges easier to solve with Microsoft Entra ID, the Microsoft cloud-based identity, and access management service. Microsoft Entra ID provides end-to-end identity management; including single sign-on and multifactor authentication to help protect your users and your data. In this module, you learn the basics of creating, configuring, and managing users and groups of users. You also learn to manage licenses.

## Learning objectives

In this module, you'll:

* Create, configure, and manage users
* Create, configure, and manage groups
* Manage licenses
* Explore custom security attributes and automatic provisioning

## Prerequisites

* Basic understand of identity management
* Some experience with Active Directory a plus
* Experience with Zero Trust helpful

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (2/14): Create, configure, and manage users

[Read in English](#)

# Create, configure, and manage users

Every user who needs access to Azure resources needs an Azure user account. A user account contains all the information needed to authenticate the user during the sign-on process. Once authenticated Microsoft Entra ID builds an access token to authorize the user and determine what resources they can access and what they can do with those resources.

You use the **Microsoft Entra ID** dashboard in the Azure portal to work with user objects. Keep in mind that you can only work with a single directory at a time. You can use the **Directory + Subscription** panel to switch directories. The dashboard also has a **Switch directory** button in the toolbar which makes it easy to switch to another available directory.

## View users

To view the Microsoft Entra users, select the **Users** entry under **Identity** - then open the **All Users** view. Take a minute to access the portal and view your users. Notice the **User Type** column to see members and guests, as the following figure depicts.

![Screenshot of the All Users page of Microsoft Entra ID.  See users and information about them.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/all-users-dialog.png)

Typically, Microsoft Entra ID defines users in three ways:

* **Cloud identities** - These users exist only in Microsoft Entra ID. Examples are administrator accounts and users that you manage yourself. Their source is **Microsoft Entra ID** or **External Microsoft Entra directory** if the user is defined in another Microsoft Entra instance but needs access to subscription resources controlled by this directory. When these accounts are removed from the primary directory, they're deleted.
* **Directory-synchronized identities** - These users exist in an on-premises Active Directory. A synchronization activity that occurs via **Microsoft Entra Connect** brings these users in to Azure. Their source is **Windows Server AD**.
* **Guest users** - These users exist outside Azure. Examples are accounts from other cloud providers and Microsoft accounts such as an Xbox LIVE account. Their source is **Invited user**. This type of account is useful when external vendors or contractors need access to your Azure resources. Once their help is no longer necessary, you can remove the account and all of their access.

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (3/14): Exercise - assign licenses to users

[Read in English](#)

# Exercise - assign licenses to users

**Exercise environment needs** - this lab assumes you have a basic Microsoft Entra tenant with at least User Administrator rights to complete it. You can get a free trial subscription for at [Try Azure for Free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).

## Create a new user in Microsoft Entra ID

You can skip creating this user if you created the same user in the earlier module.

1. Browse to the Identity menu in the [Microsoft Entra admin center](https://entra.microsoft.com/).
2. In the left navigation, under select **Users**, then **All Users.**
3. Within the Users page, on the menu, select + **New user** and **Create new user**.
4. Create a user using the following information:

   | **Setting** | **Value** |
   | --- | --- |
   | User principal name | ChrisG |
   | Name | Chris Green |
   | First name | Chris |
   | Last name | Green |
   | Password | make up a unique password |
   |  |  |
5. When complete, verify the account for Chris Green is shown in the **All users** list.

## Create a security group in Microsoft Entra ID

1. Browse to the Microsoft Entra admin center screen.
2. In the left navigation, under **Identity**, select **Groups** and then **All groups**.
3. In the Groups screen, on the menu, select **New group**.
4. Create a group using the following information:

   | **Setting** | **Value** |
   | --- | --- |
   | Group type | Security |
   | Group name | Marketing |
   | Membership type | Assigned |
   | Owners | Assign your own administrator account as the group owner |
   | Members | Chris Green |

   ![Screenshot of the new group creation page in Microsoft Entra ID. Create new groups and add members.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/create-group.png)
5. When complete, verify the group named **Marketing** is shown in the **All groups** list.

## Assign a license to a group

1. In the **All groups** list, select **Marketing**.
2. In the Marketing window, under **Manage**, select **Licenses**.
3. Notices that no licenses are currently assigned to this group.
4. Open a new tab in your browser.
5. Go to the Microsoft 365 admin center at [http://admin.microsoft.com](https://admin.microsoft.com).
6. Select **Billing** from the menu on the left.
7. Select **Licenses**.
8. From the list of licenses you have available, select one.
9. Next you select **Groups** from the list near the top of the screen.
10. On the Groups page, select + **Assign license**.
11. Search for and select the **Marketing** group we created earlier.
12. Select the **Assign** button at the bottom of the dialog.
13. You should get a message that licenses were successfully assigned.

## Restore or remove a recently deleted user with Microsoft Entra ID

After you delete a user, the account remains in a suspended state for 30 days. During that 30-day window, the user account can be restored, along with all its properties. After that 30-day window passes, the permanent deletion process is automatically started.

You can view your restorable users, restore a deleted user, or permanently delete a user using Microsoft Entra ID user interface.

Important

You can't restore a permanently deleted user.

## Required permissions

You must have one of the following roles to restore or permanently delete users.

* Global administrator
* Partner Tier-1 Support
* Partner Tier-2 Support
* User administrator

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (4/14): Exercise - restore or remove deleted users

[Read in English](#)

# Exercise - restore or remove deleted users

**Exercise environment needs** - this lab assumes you have a basic Microsoft Entra tenant with at least User Administrator rights to complete it. You can get a free trial subscription for at [Try Azure for Free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).

## Remove a user from Microsoft Entra ID

1. Browse to the [Microsoft Entra admin center](https://entra.microsoft.com/).
2. In the left navigation, under **Identity**, select **Users**.
3. In the **Users** list, select the check box for a user to delete. For example, select **Chris Green**.

   Tip

   Selecting users from the list allows you to manage multiple users at the same time. If you select the user, to open that userâs page, you'll only be managing that individual user.

   ![Screenshot of Microsoft Entra ID all users' list with one user check box selected.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/remove-user.png)
4. With the user account selected, on the menu, select **Delete user**.
5. Review the dialog box and then select **OK**.

## Restore a deleted user

You can see all the users that were deleted less than 30 days ago. These users can be restored.

1. In the Users page, in the left navigation, select **Deleted users**.
2. Review the list of deleted users and select the user you deleted.

   Important

   By default, deleted user accounts are permanently removed from Microsoft Entra ID automatically after 30 days.
3. On the menu, select **Restore user**.
4. Review the dialog box and then select **OK**.
5. In the left navigation, select **All users**.
6. Verify the user was restored.

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (5/14): Create, configure, and manage groups

[Read in English](#)

# Create, configure, and manage groups

A Microsoft Entra group helps organize users, which makes it easier to manage permissions. Using groups lets the resource owner (or Microsoft Entra directory owner), assign a set of access permissions to all the members of the group, instead of having to provide the rights one-by-one. Groups allow us to define a security boundary and then add and remove specific users to grant or deny access with a minimum amount of effort. Even better, Microsoft Entra ID supports the ability to define membership based on rules - such as what department a user works in, or the job title they have.

Microsoft Entra ID allows you to define two different types of groups.

* **Security groups** - the most common type of groups and are used to manage member and computer access to shared resources for a group of users. For example, you can create a security group for a specific security policy. By doing it this way, you can give a set of permissions to all the members at once, instead of having to add permissions to each member individually. This option requires a Microsoft Entra administrator.
* **Microsoft 365 groups** - provide collaboration opportunities by giving members access to a shared mailbox, calendar, files, SharePoint site, and more. This option also lets you give people outside of your organization access to the group. This option is available to users as well as admins.

## View available groups

You can view all groups through the **Groups** item under **Identity** in the Microsoft Entra admin center. A new Microsoft Entra ID deployment won't have any groups defined.

![Screenshot of the Microsoft Entra ID view all groups page. Shows a list of several groups.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/groups-1.png)

The second characteristic of a group that you need to be aware of is the **Membership Type**. This specifies how individuals members are added to the group. The two types are:

* Assigned - members are added and maintained manually.
* Dynamic - members are added based on rules, creating a Dynamic Group. These groups are still either a security group or Microsoft 365 group, just their members are controlled by rule.

## Dynamic groups

The final type of group is a dynamic group, which the name implies, the membership is generated by a formula each time the group is used. A dynamic group includes any recipient in Active Directory with attribute values that match its filter. If a recipient's properties are modified to match the filter, the recipient could inadvertently become a group member and start receiving messages that are sent to the group. Well-defined, consistent account provisioning processes will reduce the chances of this issue occurring.

![Screenshot of the Dynamic Group membership rule generator. Set up a rule that includes members from a specific place.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/sc300-dynamic-groups.png)

This dynamic group would consist of all valid members of the Microsoft Entra ID.

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (6/14): Exercise - add groups in Microsoft Entra ID

[Read in English](#)

# Exercise - add groups in Microsoft Entra ID

**Exercise environment needs** - this lab assumes you have a basic Microsoft Entra tenant with at least User Administrator rights to complete it. You can get a free trial subscription for at [Try Azure for Free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).

## Create a Microsoft 365 group in Microsoft Entra ID

1. Browse to the Microsoft Entra admin center - Identity page in the [Microsoft Entra admin center](https://entra.microsoft.com).
2. In the left navigation, under select **Groups**.
3. In the Groups blade, on the menu, select **New group**.
4. Create a group using the following information:

   | **Setting** | **Value** |
   | --- | --- |
   | Group type | Microsoft 365 |
   | Group name | Northwest Sales |
   | Membership type | Assigned |
   | Owners | Assign your own administrator account as the group owner |
   | Members | Assign a member of this group |

   ![Screenshot of the New Group page with Group type, Group name, Owners, and Members highlighted.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/create-office-365-group.png)
5. When complete, verify the group named **Northwest sales** is shown in the **All groups** list.
6. You have to refresh the **All groups** a couple of times for the new group to show up.

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (7/14): Configure and manage device registration

[Read in English](#)

# Configure and manage device registration

With the proliferation of devices of all shapes and sizes and the proliferation of bring-your-own-device (BYOD), IT professionals are faced with two somewhat opposing goals:

* Allow end users to be productive wherever and whenever and on any device
* Protect the organization's assets

To protect these assets, IT-staff needs to first manage the device identities. IT-staff can build on the device identity with tools like Microsoft Intune to ensure standards for security and compliance are met. Microsoft Entra ID enables single sign-on to devices, apps, and services from anywhere through these devices.

* Your users get access to your organization's assets they need.
* Your IT-staff gets the controls they need to secure your organization.

## Microsoft Entra registered devices

The goal of Microsoft Entra registered devices is to provide your users with support for the BYOD or mobile device scenarios. In these scenarios, a user can access your organizationâs Microsoft Entra ID controlled resources using a personal device.

| **Microsoft Entra registered** | **Description** |
| --- | --- |
| Definition | Registered to Microsoft Entra ID without requiring organizational account to sign in to the device |
| Primary audience | Applicable to Bring your own device (BYOD), and Mobile devices |
| Device ownership | User or Organization |
| Operating systems | Windows 10, Windows 11, iOS, Android, and macOS |
| Device sign in options | End-user local credentials, Password, Windows Hello, PIN Biometrics |
| Device management | Mobile Device Management (example: Microsoft Intune) |
| Key capabilities | SSO to cloud resources, Conditional Access |

![Diagram of Microsoft Entra registered devices. Shows a laptop and cell registered.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/azure-active-directory-registered-device.png)

Microsoft Entra registered devices are signed in to using a local account like a Microsoft account on a Windows 10 device, but additionally have a Microsoft Entra account attached for access to organizational resources. Access to resources in the organization can be further limited based on that Microsoft Entra account and Conditional Access policies applied to the device identity.

Administrators can secure and further control these Microsoft Entra registered devices using Mobile Device Management (MDM) tools like Microsoft Intune. MDM provides a means to enforce organization-required configurations like requiring storage to be encrypted, password complexity, and security software kept updated.

Microsoft Entra ID registration can be accomplished when accessing a work application for the first time or manually using the Windows 10 Settings menu.

### Scenarios for registered devices

A user in your organization wants to access tools for email, reporting time-off, and benefits enrollment from their home PC. Your organization has these tools behind a Conditional Access policy that requires access from an Intune compliant device. The user adds their organization account and registers their home PC with Microsoft Entra ID and the required Intune policies are enforced giving the user access to their resources.

Another user wants to access their organizational email on their personal Android phone that has been rooted. Your company requires a compliant device and has created an Intune compliance policy to block any rooted devices. The employee is stopped from accessing organizational resources on this device.

## Microsoft Entra joined devices

Microsoft Entra joined is intended for organizations that want to be cloud-first or cloud-only. Any organization can deploy Microsoft Entra joined devices no matter the size or industry. Microsoft Entra joined enables access to both cloud and on-premises apps and resources.

| **Microsoft Entra joined** | **Description** |
| --- | --- |
| Definition | Joined only to Microsoft Entra ID requiring organizational account to sign in to the device |
| Primary audience | Suitable for both cloud-only and hybrid organizations |
| Device ownership | Organization |
| Operating systems | All Windows 10 & 11 devices except Windows 10/11 Home |
| Device management | Mobile Device Management (example: Microsoft Intune) |
| Key capabilities | SSO to both cloud and on-premises resources, Conditional Access, Self-service Password Reset and Windows Hello PIN reset |

Microsoft Entra joined devices are signed in to using an organizational Microsoft Entra account. Access to resources in the organization can be further limited based on that Microsoft Entra account and Conditional Access policies applied to the device identity.

Administrators can secure and further control Microsoft Entra joined devices using Mobile Device Management (MDM) tools like Microsoft Intune or in co-management scenarios using Microsoft Endpoint Configuration Manager. These tools provide a means to enforce organization-required configurations like requiring storage to be encrypted, password complexity, software installations, and software updates. Administrators can make organization applications available to Microsoft Entra joined devices using Configuration Manager.

Microsoft Entra joined can be accomplished using self-service options like the Out of Box Experience (OOBE), bulk enrollment, or Windows Autopilot.

Microsoft Entra joined devices can still maintain single sign-on access to on-premises resources when they are on the organization's network. Microsoft Entra joined devices authenticate to on-premises servers like for file, print, and other applications.

### Scenarios for joined devices

Although Microsoft Entra joined is primarily intended for organizations that do not have an on-premises Windows Server Active Directory infrastructure, you can certainly use it in scenarios where:

* You want to transition to cloud-based infrastructure using Microsoft Entra ID and MDM like Intune.
* You canât use an on-premises domain join, for example, if you need to get mobile devices such as tablets and phones under control.
* Your users primarily need to access Microsoft 365 or other SaaS apps integrated with Microsoft Entra ID.
* You want to manage a group of users in Microsoft Entra ID instead of in Active Directory. This scenario can apply, for example, to seasonal workers, contractors, or students.
* You want to provide joining capabilities to workers in remote branch offices with limited on-premises infrastructure.

You can configure Microsoft Entra joined devices for all Windows 10 devices with the exception of Windows 10 Home.

The goal of Microsoft Entra joined devices is to simplify:

* Windows deployments of work-owned devices
* Access to organizational apps and resources from any Windows device
* Cloud-based management of work-owned devices
* Users to sign in to their devices with their Microsoft Entra ID or synced Active Directory work or school accounts.

![Diagram of Microsoft Entra joined devices connected to the cloud. A laptop registered to your cloud directory.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/azure-active-directory-joined-device.png)

Microsoft Entra Joined can be deployed by using a number of different methods.

## Hybrid Microsoft Entra joined devices

For more than a decade, many organizations have used the domain join to their on-premises Active Directory to enable:

* IT departments to manage work-owned devices from a central location.
* Users to sign in to their devices with their Active Directory work or school accounts.

Typically, organizations with an on-premises footprint rely on imaging methods to configure devices, and they often use **Configuration Manager** or **group policy (GP)** to manage them.

If your environment has an on-premises AD footprint and you also want benefit from the capabilities provided by Microsoft Entra ID, you can implement hybrid Microsoft Entra joined devices. These devices are devices that are joined to your on-premises Active Directory and registered with your Microsoft Entra directory.

| **Hybrid Microsoft Entra joined** | **Description** |
| --- | --- |
| Definition | Joined to on-premises AD and Microsoft Entra ID requiring organizational account to sign in to the device |
| Primary audience | Suitable for hybrid organizations with existing on-premises AD infrastructure |
| Device ownership | Organization |
| Operating systems | Windows 11, 10, 8.1 and 7, along with Windows Server 2008/R2, 2012/R2, 2016 and 2019 |
| Device sign in options | Password or Windows Hello for Business |
| Device management | Group Policy, Configuration Manager standalone or co-management with Microsoft Intune |
| Key capabilities | SSO to both cloud and on-premises resources, Conditional Access, Self-service Password Reset and Windows Hello PIN reset |

![Diagram of the process flow of Hybrid Microsoft Entra joined devices.  A laptop is registered to an on-premises active directory.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/azure-active-directory-hybrid-joined-device.png)

### Scenarios for hybrid joined

Use Microsoft Entra hybrid joined devices if:

* You have Win32 apps deployed to these devices that rely on Active Directory machine authentication.
* You want to continue to use Group Policy to manage device configuration.
* You want to continue to use existing imaging solutions to deploy and configure devices.
* You must support down-level Windows 7 and 8.1 devices in addition to Windows 10.

## Device Writeback

In a cloud-based Microsoft Entra ID configuration, devices are only registered in Microsoft Entra ID. Your on-premises AD has no visibility of the devices. This means that conditional access in the cloud is easy to set up and maintain. However, in this section we are discussing hybrid setups with Microsoft Entra Connect. How can you do on-premises conditional access using devices, if they only exist in Microsoft Entra ID? Device writeback helps you to keep a track of devices registered with Microsoft Entra ID in AD. You will have a copy of the device objects in the container "Registered Devices"

Scenario: You have an application that you want to give access to users only if they are coming from registered devices.

Cloud: You can write Conditional Access policies for any Microsoft Entra integrated applications to authorize based on whether the device is joined to Microsoft Entra ID or not.

On-premises: This is not possible without device writeback. If the application is integrated with ADFS (2012 or higher) then you can write claim rules to check for the device status and then provide access only if the "is managed " claim is present. In order to issue this claim, ADFS will check for the device object in the "Registered Devices" container and then issue the claim accordingly.

Windows Hello For Business (WHFB) requires device writeback to function in Hybrid and Federated scenarios.

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (8/14): Manage licenses

[Read in English](#)

# Manage licenses

Microsoft paid cloud services, such as Microsoft 365, Enterprise Mobility + Security, Dynamics 365, and other similar products, require licenses. These licenses are assigned to each user who needs access to these services. To manage licenses, administrators use one of the management portals (Office or Azure) and PowerShell cmdlets. Microsoft Entra ID is the underlying infrastructure that supports identity management for all Microsoft cloud services. Microsoft Entra ID stores information about license assignment states for users.

Until now, licenses could only be assigned at the individual user level, which can make large-scale management difficult. For example, to add or remove user licenses based on organizational changes, such as users joining or leaving the organization or a department, an administrator often must write a complex PowerShell script. This script makes individual calls to the cloud service.

To address those challenges, Microsoft Entra ID now includes group-based licensing. You can assign one or more product licenses to a group. Microsoft Entra ID ensures that the licenses are assigned to all members of the group. Any new members who join the group are assigned the appropriate licenses. When they leave the group, those licenses are removed. This licensing management eliminates the need for automating license management via PowerShell to reflect changes in the organization and departmental structure on a per-user basis.

## License requirements

You must have one of the following licenses to use group-based licensing:

* Paid or trial subscription for Microsoft Entra ID Premium P1 and greater
* Paid or trial edition Office 365 Enterprise E3 or greater

### Required number of licenses

For any groups assigned a license, you must also have a license for each unique member. While you don't have to assign each member of the group a license, you must have at least enough licenses to include all of the members. For example, if you have 1,000 unique members who are part of licensed groups in your tenant, you must have at least 1,000 licenses to meet the licensing agreement.

## Features

Here are the main features of group-based licensing:

* Licenses can be assigned to any security group in Microsoft Entra ID. Security groups can be synced from on-premises, by using Microsoft Entra Connect. You can also create security groups directly in Microsoft Entra ID (also called cloud-only groups), or automatically via the Microsoft Entra dynamic group feature.
* When a product license is assigned to a group, the administrator can disable one or more service plans in the product. Typically, this assignment is done when the organization isn't yet ready to start using a service included in a product. For example, the administrator might assign Microsoft 365 to a department, but temporarily disable the Yammer service.
* All Microsoft cloud services that require user-level licensing are supported. This support includes all Microsoft 365 products, Enterprise Mobility + Security, and Dynamics 365.
* Group-based licensing is currently available only through the [Microsoft 365 admin center](https://admin.microsoft.com/).
* Microsoft Entra ID automatically manages license modifications that result from group membership changes. Typically, license modifications are effective within minutes of a membership change.
* A user can be a member of multiple groups with license policies specified. A user can also have some licenses that were directly assigned, outside of any groups. The resulting user state is a combination of all assigned product and service licenses. If a user is assigned same license from multiple sources, the license is consumed only once.
* In some cases, licenses can't be assigned to a user. For example, there might not be enough available licenses in the tenant, or conflicting services are assigned at the same time. Administrators have access to information about users for whom Microsoft Entra ID couldn't fully process group licenses. They can then take corrective action based on that information.

Some Microsoft services aren't available in all locations. The administrator, before assigning a license to a user, should specify usage location in the User Profile.

For group license assignment, any users without a usage location specified inherit the location of the directory. If you have users in multiple locations, we recommend that you always set usage location as part of your user creation. Usage location helps ensure the result of license assignment is always correct and users don't receive services in locations that aren't allowed.

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (9/14): Exercise - change group license assignments

[Read in English](#)

# Exercise - change group license assignments

**Exercise environment needs** - this lab assumes you have a basic Microsoft Entra tenant with at least User Administrator rights to complete it. You can get a free trial subscription for at [Try Azure for Free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).

## Change group license assignment

1. Open <https://entra.microsoft.com> to get to the Microsoft Entra admin center.
2. In the left navigation, open **Groups**.
3. Select **All groups**, then select one of the available groups.
4. In the left navigation, under **Manage**, select **Licenses**.

You will see a list of any license assignments that are currently made. And you will find that you have to use the Microsoft 365 Admin Center to make any updates.

5. Review the current assignments and then, on the menu, select **+ Assignments**.
6. Open <https://admin.microsoft.com> to open the Microsoft 365 admin center.
7. Select **Billing**. Then select **Licenses**."
8. Select an available license from the list.
9. Select **Groups** from the menu near the top of the page.
10. Select the **+ Assign licenses** option.
11. Pick the group you were looking at earlier in Microsoft Entra. Then select the **Assign** button at the bottom of the page.
12. On the groupâs Licenses page, review the change. You should be able to see the change in both the Microsoft Entra admin center and the Microsoft 365 admin center.

## Identify and resolve license assignment problems for a group in Microsoft Entra ID

Group-based licensing in Microsoft Entra ID introduces the concept of users in a licensing error state. In this section, we explain the reasons why users might end up in this state.

When you assign licenses directly to individual users, without using group-based licensing, the assignment operation might fail. For example, when you execute the PowerShell cmdlet `Set-MgUserLicense` on a user object, the cmdlet can fail for many reasons that are related to business logic. For example, there might be an insufficient number of licenses or a conflict between two service plans that can't be assigned at the same time. The problem is immediately reported back to you.

When you're using group-based licensing the same errors can occur, but they happen in the background while the Microsoft Entra service is assigning licenses. For this reason, the errors can't be communicated to you immediately. Instead, they're recorded on the user object and then reported via the administrative portal. The original intent to license the user is never lost, but it's recorded in an error state for future investigation and resolution.

## Not enough licenses

**Problem**: There aren't enough available licenses for one of the products that's specified in the group. You need to either purchase more licenses for the product or free up unused licenses from other users or groups.

To see how many licenses are available, go to **Microsoft Entra - Identity - Billing** , then **Licenses**, then **All products**.

To see which users and groups are consuming licenses, select a product. Under **Licensed users**, you see a list of all users who have had licenses assigned directly or via one or more groups. Under **Licensed groups**, you see all groups with product licenses assigned.

**PowerShell**: PowerShell cmdlets report this error as *CountViolation*.

## Service plans that conflict

**Problem**: One of the products that's specified in the group contains a service plan that conflicts with another service plan that's already assigned to the user via a different product. Some service plans are configured in a way that they can't be assigned to the same user as another, related service plan.

Consider the following example. A user has a license for Office 365 Enterprise *E1* assigned directly, with all the plans enabled. The user has been added to a group that has the Office 365 Enterprise *E3* product assigned to it. The E3 product contains service plans that can't overlap with the plans that are included in E1, so the group license assignment fails with the **Conflicting service plans** error. In this example, the conflicting service plans are:

* SharePoint Online (Plan 2) conflicts with SharePoint Online (Plan 1).
* Exchange Online (Plan 2) conflicts with Exchange Online (Plan 1).

To solve this conflict, you need to disable two of the plans. You can disable the E1 license that's directly assigned to the user. Or, you need to modify the entire group license assignment and disable the plans in the E3 license. Alternatively, you might decide to remove the E1 license from the user if it's redundant in the context of the E3 license.

The decision about how to resolve conflicting product licenses always belongs to the administrator. Microsoft Entra ID doesn't automatically resolve license conflicts.

**PowerShell**: PowerShell cmdlets report this error as *MutuallyExclusiveViolation*.

## Other products depend on this license

**Problem**: One of the products that's specified in the group contains a service plan that must be enabled for another service plan, in another product, to function. This error occurs when Microsoft Entra ID attempts to remove the underlying service plan. For example, this can happen when you remove the user from the group.

To solve this problem, you need to make sure that the required plan is still assigned to users through some other method or that the dependent services are disabled for those users. After doing that, you can properly remove the group license from those users.

**PowerShell**: PowerShell cmdlets report this error as *DependencyViolation*.

## Usage location isn't allowed

**Problem**: Some Microsoft services aren't available in all locations because of local laws and regulations. Before you can assign a license to a user, you must specify the **Usage location** property for the user. You can specify the location under the **User**, then **Profile**, then **Edit** the section in the Azure portal.

When Microsoft Entra ID attempts to assign a group license to a user whose usage location isn't supported, it fails and records an error on the user.

To solve this problem, remove users from unsupported locations from the licensed group. Alternatively, if the current usage location values don't represent the actual user location, you can modify them so that the licenses are correctly assigned next time (if the new location is supported).

**PowerShell**: PowerShell cmdlets report this error as *ProhibitedInUsageLocationViolation*.

Note

When Microsoft Entra ID assigns group licenses, any users without a specified usage location inherit the location of the directory. We recommend that administrators set the correct usage location values on users before using group-based licensing to comply with local laws and regulations.

## Duplicate proxy addresses

If you use Exchange Online, some users in your organization might be incorrectly configured with the same proxy address value. When group-based licensing tries to assign a license to such a user, it fails and shows âProxy address is already being used.â

After you resolve any proxy address problems for the affected users, make sure to force license processing on the group to ensure that the licenses can now be applied.

## Microsoft Entra Mail and ProxyAddresses attribute change

**Problem**: While updating license assignment on a user or a group, you might see that the Microsoft Entra Mail and ProxyAddresses attribute of some users are changed.

Updating license assignment on a user causes the proxy address calculation to be triggered, which can change user attributes.

## LicenseAssignmentAttributeConcurrencyException in audit logs

**Problem**: User has LicenseAssignmentAttributeConcurrencyException for license assignment in audit logs. When group-based licensing tries to process concurrent license assignment of the same license to a user, this exception is recorded on the user. This typically happens when a user is a member of more than one group with same assigned license. Microsoft Entra ID will retry processing the user license and will resolve the issue. There is no action required from the customer to fix this issue.

## More than one product license assigned to a group

You can assign more than one product license to a group. For example, you can assign Office 365 Enterprise E3 and Enterprise Mobility + Security to a group to easily enable all included services for users.

Microsoft Entra ID attempts to assign all licenses that are specified in the group to each user. If Microsoft Entra ID can't assign one of the products because of business logic problems, it won't assign the other licenses in the group either. An example is if there aren't enough licenses for all, or if there are conflicts with other services that are enabled on the user.

You can see the users who failed to get assigned and check which products are affected by this problem.

## When a licensed group is deleted

You must remove all licenses assigned to a group before you can delete the group. However, removing licenses from all the users in the group may take time. There can be failures if user has a dependent license assigned. If a user has a license that is dependent on a license which is being removed due to group deletion, the license assignment to the user is converted from inherited to direct.

For example, consider a group that has Office 365 E3/E5 assigned with a Skype for Business service plan enabled. Also imagine that a few members of the group have Audio Conferencing licenses assigned directly. When the group is deleted, group-based licensing will try to remove Office 365 E3/E5 from all users. Because Audio Conferencing is dependent on Skype for Business, for any users with Audio Conferencing assigned, group-based licensing converts the Office 365 E3/E5 licenses to direct license assignment.

## Manage licenses for products with prerequisites

Some Microsoft Online products you might own are *add-ons*. Add-ons require a prerequisite service plan to be enabled for a user or a group before they can be assigned a license. With group-based licensing, the system requires that both the prerequisite and add-on service plans be present in the same group to ensure that any users who are added to the group can receive the fully working product. Let's consider the following example:

Microsoft Workplace Analytics is an add-on product. It contains a single service plan with the same name. We can only assign this service plan to a user, or group, when one of the following prerequisites is also assigned:

* Exchange Online (Plan 1)
* Exchange Online (Plan 2)

If we try to assign this product on its own to a group, the portal returns a notification message. If we select the item details, it shows the following error message:

License operation failed. Make sure that the group has necessary services before adding or removing a dependent service. **The service Microsoft Workplace Analytics requires Exchange Online (Plan 2) to be enabled as well**.

To assign this add-on license to a group, we must ensure that the group also contains the prerequisite service plan. For example, we might update an existing group that already contains the full Office 365 E3 product, and then add the add-on product to it.

It is also possible to create a standalone group that contains only the minimum required products to make the add-on work. It can then be used to license only selected users for the add-on product. Based on the previous example, you would assign the following products to the same group:

* Office 365 Enterprise E3 with only the Exchange Online (Plan 2) service plan enabled
* Microsoft Workplace Analytics

From now on, any users added to this group consume one license of the E3 product and one license of the Workplace Analytics product. At the same time, those users can be members of another group that gives them the full E3 product, and they still consume only one license for that product.

Tip

You can create multiple groups for each prerequisite service plan. For example, if you use both Office 365 Enterprise E1 and Office 365 Enterprise E3 for your users, you can create two groups to license Microsoft Workplace Analytics: one that uses E1 as a prerequisite and the other that uses E3. This lets you distribute the add-on to E1 and E3 users without consuming additional licenses.

## Force the group license process to resolve errors

Depending on what steps you've taken to resolve the errors, it might be necessary to manually trigger the processing of a group to update the user state.

For example, if you free up some licenses by removing direct license assignments from users, you need to trigger the processing of groups that previously failed to fully license all user members. To reprocess a group, go to the group pane, open **Licenses**, and then select the **Reprocess** button on the toolbar.

## Force the user license process to resolve errors

Depending on what steps you've taken to resolve the errors, it might be necessary to manually trigger the processing of a user to update the user's state.

For example, after you resolve duplicate proxy address problem for an affected user, you need to trigger the processing of the user. To reprocess a user, go to the user pane, open **Licenses**, and then select the **Reprocess** button on the toolbar.

## How to migrate users with individual licenses to group licenses

You may have existing licenses deployed to users in the organizations via direct assignment; that is, using PowerShell scripts or other tools to assign individual user licenses. Before you begin using group-based licensing to manage licenses in your organization, you can use this migration plan to seamlessly replace existing solutions with group-based licensing.

Keep in mind that you should avoid a situation in which migrating to group-based licensing will result in users temporarily losing their currently assigned licenses. Any process that may result in removal of licenses should be avoided to remove the risk of users losing access to services and their data.

### Recommended migration process

1. You have existing automation (for example, PowerShell) managing license assignment and removal for users. Leave it running as is.
2. Create a new licensing group (or decide which existing groups to use) and make sure that all required users are added as members.
3. Assign the required licenses to those groups; your goal should be to reflect the same licensing state your existing automation (for example, PowerShell) is applying to those users.
4. Verify that licenses have been applied to all users in those groups. This application can be done by checking the processing state on each group and by checking Audit Logs.

   * You can perform a random check of a few individual users by looking at their license details. You will see that they have the same licenses assigned âdirectlyâ and âinheritedâ from groups.
   * You can run a PowerShell script to [verify how licenses are assigned to users](/en-us/azure/active-directory/enterprise-users/licensing-group-advanced).
   * When the same product license is assigned to the user both directly and through a group, only one license is consumed by the user. Hence no additional licenses are required to perform migration.
5. Verify that no license assignments failed by checking each group for users in error state.

Consider removing the original direct assignments. We recommend that you do it gradually, and monitor the outcome on a subset of users first. If you leave the original direct assignments on users, when the users leave their licensed groups they retain the directly assigned licenses, which might not be what you want.

### An example

An organization has 1,000 users. All users require Office 365 Enterprise E3 licenses. Currently the organization has a PowerShell script running on premises, adding and removing licenses from users as they come and go. However, the organization wants to replace the script with group-based licensing so licenses can be managed automatically by Microsoft Entra ID.

Here is what the migration process could look like:

1. Using the Azure portal, assign the Office 365 E3 license to the **All users** group in Microsoft Entra ID.
2. Confirm that license assignment has completed for all users. Go to the overview page for the group, select **Licenses**, and check the processing status at the top of the **Licenses** page.

   * Look for âLatest license changes have been applied to all users" to confirm processing has completed.
   * Look for a notification on top about any users for whom licenses may have not been successfully assigned. Did we run out of licenses for some users? Do some users have conflicting license plans that prevent them from inheriting group licenses?
3. You need to check a few users to verify that they have both the direct and group licenses applied. Go to the profile page for a user, select Licenses, and examine the state of licenses.

* This is the expected user state during migration:

![Screenshot of the Licenses page. See the license has direct assignments to some users, and that it has inherited users from a group.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/expected-user-state.png)

4. After confirming that both direct and group licenses are equivalent, you can start removing direct licenses from users. You can test this by removing them for individual users in the portal and then run automation scripts to have them removed in bulk. Here is an example of the same user with the direct licenses removed through the portal. Notice that the license state remains unchanged, but we no longer see direct assignments.

![Screenshot of the Licenses page in Microsoft Entra ID after the migration is completed.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/direct-licenses-removed.png)

## Change license assignments for a user or group in Microsoft Entra ID

This section describes how to move users and groups between service license plans in Microsoft Entra ID. The goal is to ensure that there's no loss of service or data during the license change. Users should switch between services seamlessly. The license plan assignment steps in this section describe changing a user or group on Office 365 E1 to Office 365 E3, but the steps apply to all license plans. When you update license assignments for a user or group, the license assignment removals and new assignments are made simultaneously so that users do not lose access to their services during license changes or see license conflicts between plans.

Before you update the license assignments, verify certain assumptions are true for all of the users or groups to be updated. If the assumptions aren't true for all of the users in a group, the migration might fail for some. As a result, some of the users might lose access to services or data. Ensure that:

* Users have the current license plan that's assigned to a group and inherited by the user and not assigned directly.
* You have enough available licenses for the license plan you're assigning. If you don't have enough licenses, some users might not be assigned the new license plan. You can check the number of available licenses.
* Always confirm users don't have assigned service licenses that can conflict with the desired license or prevent removal of the current license. For example, a license from a service such as Workplace Analytics or Project Online that has a dependency on other services.
* If you manage groups on-premises and sync them into Microsoft Entra ID via Microsoft Entra Connect, then you add or remove users by using your on-premises system. It can take some time for the changes to sync with Microsoft Entra ID to be picked up by group licensing.
* If you're using Microsoft Entra dynamic group memberships, you add or remove users by changing their attributes, but the update process for license assignments remains the same.

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (10/14): Exercise - change user license assignments

[Read in English](#)

# Exercise - change user license assignments

**Exercise environment needs** - this lab assumes you have a basic Microsoft Entra tenant with at least User Administrator rights to complete it. You can get a free trial subscription for at [Try Azure for Free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).

## Create a new user in Microsoft Entra ID

1. Browse to the Identity - Users page of the Microsoft Entra admin center.
2. In the left navigation, under select **Users**.
3. In the Users blade, on the menu, select **New user**.
4. Create a user using the following information:

   | **Setting** | **Value** |
   | --- | --- |
   | User name | DominiqueK |
   | Name | Dominique Koch |
   | First name | Dominique |
   | Last name | Koch |
   | Password | Make a unique password for the user |
   | Usage location | Select your preferred usage location |
5. When complete, open Microsoft Entra ID and click on Users to verify the account for Dominique Koch is shown in the list of all users.

## Update user license assignments

1. Browse to the Microsoft Entra admin center.
2. In the left navigation, under **Identity**, select **Users**.
3. In the Users screen, select **Dominique Koch**.
4. In the left navigation, select **Licenses.**
5. On the Update license assignments blade, select the check box for a single or multiple licenses.

   ![Screenshot of the Update license assignments page and the available licenses highlighted.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/assign-user-license-options.png)
6. When complete, select **Save**.

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (11/14): Create custom security attributes

[Read in English](#)

# Create custom security attributes

![Screenshot of the Custom Security Attributes dialog. Create new security attributes of type String, Integer, or Boolean.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/custom-security-attributes.png)

## What is a custom security attribute?

Custom security attributes in Microsoft Entra ID are business-specific attributes (key-value pairs) that you can define and assign to Microsoft Entra objects. These attributes can be used to store information, categorize objects, or enforce fine-grained access control over specific Azure resources.

### Why use custom security attributes?

* Extend user profiles, such as add Employee Hire Date and Hourly Salary to all my employees.
* Ensure only administrators can see the Hourly Salary attribute in my employees' profiles.
* Categorize hundreds or thousands of applications to easily create a filterable inventory for auditing.
* Grant users access to the Azure Storage blobs belonging to a project.

### What can I do with custom security attributes?

* Define business-specific information (attributes) for your tenant.
* Add a set of custom security attributes on users, applications, Microsoft Entra resources, or Azure resources.
* Manage Microsoft Entra objects using custom security attributes with queries and filters.
* Provide attribute governance so attributes determine who can get access.

### Features of custom security attributes

* Available tenant-wide
* Include a description
* Support different data types: Boolean, integer, string
* Support single value or multiple values
* Support user-defined free-form values or predefined values
* Assign custom security attributes to directory synced users from an on-premises Active Directory

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (12/14): Explore automatic user creation

[Read in English](#)

# Explore automatic user creation

![Diagram of the process flow for auto user provisioning in Microsoft Entra ID.  Auto provision users and groups.](https://learn.microsoft.com/en-us/training/wwl-sci/create-configure-manage-identities/media/automatic-user-provisioning.png)

### Components of SCIM (System for Cross-Domain Identity Management)

* **HCM system** - Applications and technologies that enable Human Capital Management process and practices that support and automate HR processes throughout the employee lifecycle.
* **Microsoft Entra Provisioning Service** - Uses the SCIM 2.0 protocol for automatic provisioning. The service connects to the SCIM endpoint for the application, and uses the SCIM user object schema and REST APIs to automate provisioning and de-provisioning of users and groups.
* **Microsoft Entra ID** - User repository used to manage the lifecycle of identities and their entitlements.
* **Target system** - Application or system that has SCIM endpoint and works with the Microsoft Entra provisioning to enable automatic provisioning of users and groups.

### Why use SCIM?

System for Cross-Domain Identity Management (SCIM) is an open standard protocol for automating the exchange of user identity information between identity domains and IT systems. SCIM ensures that employees added to the Human Capital Management (HCM) system automatically have accounts created in Microsoft Entra ID or Windows Server Active Directory. User attributes and profiles are synchronized between the two systems, updating removing users based on the user status or role change.

The key is keeping your identity systems up to date. If a user can be automatically deprovisioned from Microsoft Entra ID, as soon as the're removed from your HR-systems; you have less worry on a possible breach.

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (13/14): Module assessment

[Read in English](#)

# Module assessment

Choose the best response for each of the questions below.

## Check your knowledge

1.

Typically, Microsoft Entra ID defines users in three ways. Cloud identities and guest users are two of the ways. What is the third way Microsoft Entra ID defines users?

As non-connected users.

As transitional users.

As directory-synchronized identities.

2.

Microsoft Entra group-based licensing makes large-scale management easier. Typically, how soon are license modifications effective after group membership changes are made?

Within the timeframe of local domain controllers being refreshed.

Within minutes of a membership change.

Within 24 hours of a membership change.

3.

Microsoft Entra ID allows for the definition of two different types of groups; one type is Security groups, which are used to manage member and computer access to shared resources. What is the other type of group?

Distribution groups, which are used for communications purposes via applications such as Teams and Exchange.

Licensing groups, which are used to make it easier to administer software licenses.

Microsoft 365 groups, which provide access to shared mailboxes, calendars, SharePoint sites, and so on.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (2/6): Create, configure, and manage identities

### Unit (14/14): Summary and resources

[Read in English](#)

# Summary and resources

Now that you have reviewed this module, you should be able to:

* Create, configure, and manage users
* Create, configure, and manage groups
* Manage licenses
* Explore custom security attributes and automatic account provisioning

## Resources

Use these resources to discover more:

* [Quickstart: Create and assign a user account](/en-us/azure/active-directory/manage-apps/add-application-portal-assign-users)
* [Bulk create users in Microsoft Entra ID](/en-us/azure/active-directory/enterprise-users/users-bulk-add)
* [Create a basic group and add members using Microsoft Entra ID](/en-us/azure/active-directory/fundamentals/active-directory-groups-create-azure-portal)
* [Create or update a dynamic group in Microsoft Entra ID](/en-us/azure/active-directory/enterprise-users/groups-create-rule)
* [Manage license requests](/en-us/microsoft-365/commerce/licenses/manage-license-requests)
* [Assign licenses to users - Microsoft 365 Admin Center](/en-us/microsoft-365/admin/manage/assign-licenses-to-users)

---


## Module (3/6): Describe the core architectural components of Azure

> **Context**: Module (3/6): Describe the core architectural components of Azure

### Unit (1/9): Introduction

[Read in English](#)

# Introduction

In this module, youâll be introduced to the core architectural components of Azure. Youâll learn about the physical organization of Azure: datacenters, availability zones, and regions; and youâll learn about the organizational structure of Azure: resources and resource groups, subscriptions, and management groups.

## Learning objectives

After completing this module, youâll be able to:

* Describe Azure regions, region pairs, and sovereign regions.
* Describe Availability Zones.
* Describe Azure datacenters.
* Describe Azure resources and Resource Groups.
* Describe subscriptions.
* Describe management groups.
* Describe the hierarchy of resource groups, subscriptions, and management groups.

---

> **Context**: Module (3/6): Describe the core architectural components of Azure

### Unit (2/9): What is Microsoft Azure

[Read in English](#)

# What is Microsoft Azure

Azure is a continually expanding set of cloud services that help you meet current and future business challenges. Azure gives you the freedom to build, manage, and deploy applications on a massive global network using your favorite tools and frameworks.

## What does Azure offer?

**Limitless innovation.** Build intelligent apps and solutions with advanced technology, tools, and services to take your business to the next level. Seamlessly unify your technology to simplify platform management and to deliver innovations efficiently and securely on a trusted cloud.

* **Bring ideas to life:** Build on a trusted platform to advance your organization with industry-leading AI and cloud services.
* **Seamlessly unify:** Efficiently manage all your infrastructure, data, analytics, and AI solutions across an integrated platform.
* **Innovate on trust:** Rely on trusted technology from a partner who's dedicated to security and responsibility.

## What can I do with Azure?

Azure provides more than 100 services that enable you to do everything from running your existing applications on virtual machines to exploring new software paradigms, such as intelligent bots and mixed reality.

Many teams start exploring the cloud by moving their existing applications to virtual machines (VMs) that run in Azure. Migrating your existing apps to VMs is a good start, but the cloud is much more than a different place to run your VMs.

For example, Azure provides artificial intelligence (AI) and machine-learning (ML) services that can naturally communicate with your users through vision, hearing, and speech. It also provides storage solutions that dynamically grow to accommodate massive amounts of data. Azure services enable solutions that aren't feasible without the power of the cloud.

---

> **Context**: Module (3/6): Describe the core architectural components of Azure

### Unit (3/9): Get started with Azure accounts

[Read in English](#)

# Get started with Azure accounts

To create and use Azure services, you need an Azure subscription. When you're working with your own applications and business needs, you need to create an Azure account, and a subscription will be created for you. After you've created an Azure account, you're free to create additional subscriptions. For example, your company might use a single Azure account for your business and separate subscriptions for development, marketing, and sales departments. After you've created an Azure subscription, you can start creating Azure resources within each subscription.

![Diagram showing the different levels of account scope.](https://learn.microsoft.com/en-us/training/wwl-azure/describe-core-architectural-components-of-azure/media/account-scope-levels-9ceb3abd-a2d45a13.png)

If you're new to Azure, you can sign up for a free account on the Azure website to start exploring at no cost to you. When you're ready, you can choose to upgrade your free account. You can also create a new subscription that enables you to start paying for Azure services you need beyond the limits of a free account.

## Create an Azure account

You can purchase Azure access directly from Microsoft by signing up on the Azure website or through a Microsoft representative. You can also purchase Azure access through a Microsoft partner. Cloud Solution Provider partners offer a range of complete managed-cloud solutions for Azure.

### What is the Azure free account?

The Azure free account includes:

* Free access to popular Azure products for 12 months.
* A credit to use for the first 30 days.
* Access to more than 25 products that are always free.

The [Azure free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) is an excellent way for new users to get started and explore. To sign up, you need a phone number, a credit card, and a Microsoft or GitHub account. The credit card information is used for identity verification only. You won't be charged for any services until you upgrade to a paid subscription.

### What is the Azure free student account?

The Azure free student account offer includes:

* Free access to certain Azure services for 12 months.
* A credit to use in the first 12 months.
* Free access to certain software developer tools.

The [Azure free student account](https://azure.microsoft.com/free/students/?cid=msft_learn) is an offer for students that gives $100 credit and free developer tools. Also, you can sign up without a credit card.

Most of the exercises in the Introduction to Azure learning paths and modules are bring your own subscription (BYOS). BYOS requires you to have a subscription to complete the exercise.

Each exercise has a **clean up** step at the end. It's important to complete the clean up step in order to avoid unanticipated Azure costs.

---

> **Context**: Module (3/6): Describe the core architectural components of Azure

### Unit (4/9): Exercise - Explore interacting with Azure

[Read in English](#)

# Exercise - Explore interacting with Azure

In this exercise, you explore ways to interact with Microsoft Azure. You can interact with Azure in different ways, including through the web portal or using the Azure command line interface (CLI) with PowerShell or Bash commands.

## Access the Azure Portal

The Azure portal provides a graphic user interface (GUI) to interact with Azure services. You can navigate to different service areas, manage subscriptions and accounts, search for specific services or settings, and so on.

The Azure portal is accessed at [https://portal.azure.com](https://portal.azure.com/?azure-portal=true)

Once you're logged into the portal, you can navigate around Azure using the interface, or you can use the command line interface with PowerShell and BASH commands.

## Use the command line interface

You can use the CLI from within the Azure portal. Once logged into Azure, access the CLI by selecting the Cloud Shell icon. Launching Cloud Shell brings up a CLI window in PowerShell or BASH mode. If youâre familiar with PowerShell, you can manage your Azure environment using PowerShell commands.

To access CloudShell from the Azure portal, select the CloudShell icon.
![Screenshot of the Azure Portal action area with the CloudShell icon pointed out.](https://learn.microsoft.com/en-us/training/wwl-azure/describe-core-architectural-components-of-azure/media/open-cloudshell.png)

You can quickly change between PowerShell and BASH in the CLI by selecting the **Switch to ...** button or entering `BASH` or `PWSH`.

![Screenshot of the Switch to button in the Azure command line interface.](https://learn.microsoft.com/en-us/training/wwl-azure/describe-core-architectural-components-of-azure/media/switch-button.png)

Tip

When in PowerShell mode, the command line starts with PS. When in BASH mode, the command line starts with your user name@azure.

![Screenshot of the Azure PowerShell CLI at initial launch.](https://learn.microsoft.com/en-us/training/wwl-azure/describe-core-architectural-components-of-azure/media/sandbox-powershell-11569b2c-7a9a0db5.png)

### Use PowerShell in the CLI

Use the PowerShell `Get-date` command to get the current date and time.

The Get-date command is a PowerShell specific command. Most Azure specific commands start with the letters **az**. Let's try an Azure command to check what version of the CLI you're using right now.

```
az version
```

### Use BASH in the CLI

If youâre more familiar with BASH, you can use BASH commands instead by shifting to the BASH CLI.

Enter `bash` to switch to the BASH CLI.

![Screenshot of the Azure BASH CLI at initial launch.](https://learn.microsoft.com/en-us/training/wwl-azure/describe-core-architectural-components-of-azure/media/sandbox-bash-363cf104-9c91b89d.png)

Tip

You can tell you're in BASH mode by the username displayed on the command line, your username@azure.

Again, use the `Get-date` command to get the current date and time.

You received an error because Get-date is a PowerShell specific command.

![Screenshot of BASH error message get-date command not found.](https://learn.microsoft.com/en-us/training/wwl-azure/describe-core-architectural-components-of-azure/media/sandbox-bash-date-8b20e391-afa1b510.png)

Use the `date` command to get the current date and time.

Just like in the PowerShell mode of the CLI, use the letters az to start an Azure command in the BASH mode. Try to run an update to the CLI with `az upgrade`.

You can change back to PowerShell mode by entering pwsh on the BASH command line.

## Use Azure CLI interactive mode

Another way to interact is using the Azure CLI interactive mode. This changes CLI behavior to more closely resemble an integrated development environment (IDE). Interactive mode provides autocompletion, command descriptions, and even examples. If youâre unfamiliar with BASH and PowerShell, but want to use the command line, interactive mode may help you.

Enter `az interactive` to enter interactive mode.

Decide whether you wish to send telemetry data and enter `YES` or `NO`.

You may have to wait a minute or two to allow the interactive mode to fully initialize. Then, enter the letter âaâ and auto-completion should start to work. If auto-completion isnât working, wait a bit longer and try again.

![Screenshot of interactive mode with autocompletion providing commands that start with A.](https://learn.microsoft.com/en-us/training/wwl-azure/describe-core-architectural-components-of-azure/media/azure-interactive-mode-c8421a2d-3c3d662b.png)

Once initialized, you can use the arrow keys or tab to help complete your commands. Interactive mode is set up specifically for Azure, so you don't need to enter az to start a command. Try the `upgrade` or `version` commands again, but this time without az in front.

The commands should have worked the same as before, and given you the same results. Use the `exit` command to leave interactive mode.

## Continue

You're all set. Continue on with the training.

---

> **Context**: Module (3/6): Describe the core architectural components of Azure

### Unit (5/9): Describe Azure physical infrastructure

[Read in English](#)

# Describe Azure physical infrastructure

Throughout your journey with Microsoft Azure, youâll hear and use terms like Regions, Availability Zones, Resources, Subscriptions, and more. This module focuses on the core architectural components of Azure. The core architectural components of Azure may be broken down into two main groupings: the physical infrastructure, and the management infrastructure.

## Physical infrastructure

The physical infrastructure for Azure starts with datacenters. Conceptually, the datacenters are the same as large corporate datacenters. Theyâre facilities with resources arranged in racks, with dedicated power, cooling, and networking infrastructure.

As a global cloud provider, Azure has datacenters around the world. However, these individual datacenters arenât directly accessible. Datacenters are grouped into Azure Regions or Azure Availability Zones that are designed to help you achieve resiliency and reliability for your business-critical workloads.

The [Global infrastructure](https://infrastructuremap.microsoft.com/) site gives you a chance to interactively explore the underlying Azure infrastructure.

### Regions

A region is a geographical area on the planet that contains at least one, but potentially multiple datacenters that are nearby and networked together with a low-latency network. Azure intelligently assigns and controls the resources within each region to ensure workloads are appropriately balanced.

When you deploy a resource in Azure, you'll often need to choose the region where you want your resource deployed.

Note

Some services or virtual machine (VM) features are only available in certain regions, such as specific VM sizes or storage types. There are also some global Azure services that don't require you to select a particular region, such as Microsoft Entra ID, Azure Traffic Manager, and Azure DNS.

### Availability Zones

Availability zones are physically separate datacenters within an Azure region. Each availability zone is made up of one or more datacenters equipped with independent power, cooling, and networking. An availability zone is set up to be an isolation boundary. If one zone goes down, the other continues working. Availability zones are connected through high-speed, private fiber-optic networks.

![Diagram showing three datacenters connected in a single Azure region representing an availability zone.](https://learn.microsoft.com/en-us/training/wwl-azure/describe-core-architectural-components-of-azure/media/availability-zones-c22f95a3-14cd8677.png)

Important

To ensure resiliency, a minimum of three separate availability zones are present in all availability zone-enabled regions. However, not all Azure Regions currently support availability zones.

#### Use availability zones in your apps

You want to ensure your services and data are redundant so you can protect your information in case of failure. When you host your infrastructure, setting up your own redundancy requires that you create duplicate hardware environments. Azure can help make your app highly available through availability zones.

You can use availability zones to run mission-critical applications and build high-availability into your application architecture by co-locating your compute, storage, networking, and data resources within an availability zone and replicating in other availability zones. Keep in mind that there could be a cost to duplicating your services and transferring data between availability zones.

Availability zones are primarily for VMs, managed disks, load balancers, and SQL databases. Azure services that support availability zones fall into three categories:

* Zonal services: You pin the resource to a specific zone (for example, VMs, managed disks, IP addresses).
* Zone-redundant services: The platform replicates automatically across zones (for example, zone-redundant storage, SQL Database).
* Non-regional services: Services are always available from Azure geographies and are resilient to zone-wide outages as well as region-wide outages.

Even with the additional resiliency that availability zones provide, itâs possible that an event could be so large that it impacts multiple availability zones in a single region. To provide even further resilience, Azure has Region Pairs.

### Region pairs

Most Azure regions are paired with another region within the same geography (such as US, Europe, or Asia) at least 300 miles away. This approach allows for the replication of resources across a geography that helps reduce the likelihood of interruptions because of events such as natural disasters, civil unrest, power outages, or physical network outages that affect an entire region. For example, if a region in a pair was affected by a natural disaster, services would automatically fail over to the other region in its region pair.

Important

Not all Azure services automatically replicate data or automatically fall back from a failed region to cross-replicate to another enabled region. In these scenarios, recovery and replication must be configured by the customer.

Examples of region pairs in Azure are West US paired with East US and South-East Asia paired with East Asia. Because the pair of regions are directly connected and far enough apart to be isolated from regional disasters, you can use them to provide reliable services and data redundancy.

![Diagram showing the relationship between geography, region pair, region, and availability zone.](https://learn.microsoft.com/en-us/training/wwl-azure/describe-core-architectural-components-of-azure/media/region-pairs-7c495a33-85c0fa20.png)

#### Additional advantages of region pairs:

* If an extensive Azure outage occurs, one region out of every pair is prioritized to make sure at least one is restored as quickly as possible for applications hosted in that region pair.
* Planned Azure updates are rolled out to paired regions one region at a time to minimize downtime and risk of application outage.
* Data continues to reside within the same geography as its pair (except for Brazil South) for tax- and law-enforcement jurisdiction purposes.

Important

Most regions are paired in two directions, meaning they are the backup for the region that provides a backup for them (West US and East US back each other up). However, some regions, such as West India and Brazil South, are paired in only one direction. In a one-direction pairing, the Primary region does not provide backup for its secondary region. So, even though West Indiaâs secondary region is South India, South India does not rely on West India. West India's secondary region is South India, but South India's secondary region is Central India. Brazil South is unique because it's paired with a region outside of its geography. Brazil South's secondary region is South Central US. The secondary region of South Central US isn't Brazil South.

### Sovereign Regions

In addition to regular regions, Azure also has sovereign regions. Sovereign regions are instances of Azure that are isolated from the main instance of Azure. You may need to use a sovereign region for compliance or legal purposes.

Azure sovereign regions include:

* US DoD Central, US Gov Virginia, US Gov Iowa and more: These regions are physical and logical network-isolated instances of Azure for U.S. government agencies and partners. These datacenters are operated by screened U.S. personnel and include additional compliance certifications.
* China East, China North, and more: These regions are available through a unique partnership between Microsoft and 21Vianet, whereby Microsoft doesn't directly maintain the datacenters.

---

> **Context**: Module (3/6): Describe the core architectural components of Azure

### Unit (6/9): Describe Azure management infrastructure

[Read in English](#)

# Describe Azure management infrastructure

The management infrastructure includes Azure resources and resource groups, subscriptions, and accounts. Understanding the hierarchical organization will help you plan your projects and products within Azure.

## Azure resources and resource groups

A resource is the basic building block of Azure. Anything you create, provision, deploy, etc. is a resource. Virtual Machines (VMs), virtual networks, databases, cognitive services, etc. are all considered resources within Azure.

![Diagram showing a resource group box with a function, VM, database, and app included.](https://learn.microsoft.com/en-us/training/wwl-azure/describe-core-architectural-components-of-azure/media/resource-group-eb2d7177-ff67d816.png)

Resource groups are simply groupings of resources. When you create a resource, youâre required to place it into a resource group. While a resource group can contain many resources, a single resource can only be in one resource group at a time. Some resources may be moved between resource groups, but when you move a resource to a new group, it will no longer be associated with the former group. Additionally, resource groups can't be nested, meaning you canât put resource group B inside of resource group A.

Resource groups provide a convenient way to group resources together. When you apply an action to a resource group, that action will apply to all the resources within the resource group. If you delete a resource group, all the resources will be deleted. If you grant or deny access to a resource group, youâve granted or denied access to all the resources within the resource group.

When youâre provisioning resources, itâs good to think about the resource group structure that best suits your needs.

For example, if youâre setting up a temporary dev environment, grouping all the resources together means you can deprovision all of the associated resources at once by deleting the resource group. If youâre provisioning compute resources that will need three different access schemas, it may be best to group resources based on the access schema, and then assign access at the resource group level.

There arenât hard rules about how you use resource groups, so consider how to set up your resource groups to maximize their usefulness for you.

## Azure subscriptions

In Azure, subscriptions are a unit of management, billing, and scale. Similar to how resource groups are a way to logically organize resources, subscriptions allow you to logically organize your resource groups and facilitate billing.

![Diagram showing Azure subscriptions using authentication and authorization to access Azure accounts.](https://learn.microsoft.com/en-us/training/wwl-azure/describe-core-architectural-components-of-azure/media/subscriptions-d415577b-04961c4b.png)

Using Azure requires an Azure subscription. A subscription provides you with authenticated and authorized access to Azure products and services. It also allows you to provision resources. An Azure subscription links to an Azure account, which is an identity in Microsoft Entra ID or in a directory that Microsoft Entra ID trusts.

An account can have multiple subscriptions, but itâs only required to have one. In a multi-subscription account, you can use the subscriptions to configure different billing models and apply different access-management policies. You can use Azure subscriptions to define boundaries around Azure products, services, and resources. There are two types of subscription boundaries that you can use:

* **Billing boundary**: This subscription type determines how an Azure account is billed for using Azure. You can create multiple subscriptions for different types of billing requirements. Azure generates separate billing reports and invoices for each subscription so that you can organize and manage costs.
* **Access control boundary**: Azure applies access-management policies at the subscription level, and you can create separate subscriptions to reflect different organizational structures. An example is that within a business, you have different departments to which you apply distinct Azure subscription policies. This billing model allows you to manage and control access to the resources that users provision with specific subscriptions.

### Create additional Azure subscriptions

Similar to using resource groups to separate resources by function or access, you might want to create additional subscriptions for resource or billing management purposes. For example, you might choose to create additional subscriptions to separate:

* **Environments**: You can choose to create subscriptions to set up separate environments for development and testing, security, or to isolate data for compliance reasons. This design is particularly useful because resource access control occurs at the subscription level.
* **Organizational structures**: You can create subscriptions to reflect different organizational structures. For example, you could limit one team to lower-cost resources, while allowing the IT department a full range. This design allows you to manage and control access to the resources that users provision within each subscription.
* **Billing**: You can create additional subscriptions for billing purposes. Because costs are first aggregated at the subscription level, you might want to create subscriptions to manage and track costs based on your needs. For instance, you might want to create one subscription for your production workloads and another subscription for your development and testing workloads.

## Azure management groups

The final piece is the management group. Resources are gathered into resource groups, and resource groups are gathered into subscriptions. If youâre just starting in Azure that might seem like enough hierarchy to keep things organized. But imagine if youâre dealing with multiple applications, multiple development teams, in multiple geographies.

If you have many subscriptions, you might need a way to efficiently manage access, policies, and compliance for those subscriptions. Azure management groups provide a level of scope above subscriptions. You organize subscriptions into containers called management groups and apply governance conditions to the management groups. All subscriptions within a management group automatically inherit the conditions applied to the management group, the same way that resource groups inherit settings from subscriptions and resources inherit from resource groups. Management groups give you enterprise-grade management at a large scale, no matter what type of subscriptions you might have. Management groups can be nested.

## Management group, subscriptions, and resource group hierarchy

You can build a flexible structure of management groups and subscriptions to organize your resources into a hierarchy for unified policy and access management. The following diagram shows an example of creating a hierarchy for governance by using management groups.

![Diagram showing an example of a management group hierarchy tree.](https://learn.microsoft.com/en-us/training/wwl-azure/describe-core-architectural-components-of-azure/media/management-groups-subscriptions-dfd5a108-60f31f5a.png)

Some examples of how you could use management groups might be:

* **Create a hierarchy that applies a policy**. You could limit VM locations to the US West Region in a group called Production. This policy will inherit onto all the subscriptions that are descendants of that management group and will apply to all VMs under those subscriptions. This security policy can't be altered by the resource or subscription owner, which allows for improved governance.
* **Provide user access to multiple subscriptions**. By moving multiple subscriptions under a management group, you can create one Azure role-based access control (Azure RBAC) assignment on the management group. Assigning Azure RBAC at the management group level means that all sub-management groups, subscriptions, resource groups, and resources underneath that management group would also inherit those permissions. One assignment on the management group can enable users to have access to everything they need instead of scripting Azure RBAC over different subscriptions.

Important facts about management groups:

* 10,000 management groups can be supported in a single directory.
* A management group tree can support up to six levels of depth. This limit doesn't include the root level or the subscription level.
* Each management group and subscription can support only one parent.

---

> **Context**: Module (3/6): Describe the core architectural components of Azure

### Unit (7/9): Exercise - Create an Azure resource

[Read in English](#)

# Exercise - Create an Azure resource

In this exercise, youâll use the Azure portal to create a resource. The focus of the exercise is observing how Azure resource groups populate with created resources.

Important

You have the opportunity to create a resource group when you create the virtual machine. If you name the resource group the same as the recommended name, it makes clean-up easier at the end of the exercise.

## Task 1: Create a virtual machine

In this task, youâll create a virtual machine using the Azure portal.

1. Sign in to the [Azure portal](https://portal.azure.com?azure-portal=true).
2. Select Create a resource > Compute > Virtual Machine > Create.
3. The Create a virtual machine pane opens to the basics tab.
4. Verify or enter the following values for each setting. If a setting isnât specified, leave the default value.

   **Basics tab**

   | **Setting** | **Value** |
   | --- | --- |
   | Subscription | Select the subscription you want to use for the exercise. |
   | Resource group | Select Create new and enter `IntroAzureRG` and select OK |
   | Virtual machine name | `my-VM` |
   | Region | Leave default |
   | Availability options | Leave default |
   | Zone Options | Self-selected zone |
   | Availability zone | Leave default |
   | Security type | Leave default |
   | Image | Leave default |
   | VM architecture | Leave default |
   | Run with Azure Spot discount | Unchecked |
   | Size | Leave default |
   | Authentication type | Password |
   | Username | `azureuser` |
   | Password | Enter a custom password |
   | Confirm password | Reenter the custom password |
   | Public inbound ports | None |
5. Select Review and Create.

Important

Product details will include a cost associated with creating the virtual machine. This is a system function. If youâre creating the VM in the Learn sandbox, you wonât actually incur any costs.

6. Select Create

Wait while the VM is provisioned. Deployment is in progress will change to Deployment is complete when the VM is ready.

## Task 2: Verify resources created

Once the deployment is created, you can verify that Azure created not only a VM, but all of the associated resources the VM needs.

1. Select Home.
2. Under Azure services, select Resource groups.
3. Select the **IntroAzureRG** resource group.

You should see a list of resources in the resource group. The resources were created when you created the virtual machine. By default, Azure gave them all a similar name to help with association and grouped them in the same resource group.

Congratulations! You've created a resource in Azure and had a chance to see how resources get grouped on creation.

## Clean up

To clean up the assets created in this exercise and avoid unnecessary costs, delete the resource group (and all associated resources).

1. From the Azure home page, under Azure servces, select **Resource groups**.
2. Select the **IntroAzureRG** resource group.
3. Select **Delete resource group**.
4. Enter `IntroAzureRG` to confirm deletion of the resource group and select delete.

---

> **Context**: Module (3/6): Describe the core architectural components of Azure

### Unit (8/9): Module assessment

[Read in English](#)

# Module assessment

Choose the best response for each question.

## Check your knowledge

1.

How many resource groups can a resource be in at the same time?

One

Two

Three

2.

What happens to the resources within a resource group when an action or setting at the Resource Group level is applied?

Current resources inherit the setting, but future resources don't.

Future resources inherit the setting, but current ones don't.

The setting is applied to current and future resources.

3.

What Azure feature replicates resources across regions that are at least 300 miles away from each other?

Region pairs

Availability Zones

Sovereign regions

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (3/6): Describe the core architectural components of Azure

### Unit (9/9): Summary

[Read in English](#)

# Summary

In this module, you learned about the physical and management structure of Microsoft Azure. You were introduced to the relationship between datacenters, availability zones, and regions. You explored how the infrastructure supports the benefits of the cloud, such as high availability and reliability. You also learned about the management infrastructure of Azure. You explored how resources and resource groups are related, and how subscriptions and management groups can help manage resources.

## Learning objectives

You should now be able to:

* Describe Azure regions, region pairs, and sovereign regions.
* Describe Availability Zones.
* Describe Azure datacenters.
* Describe Azure resources and Resource Groups.
* Describe subscriptions.
* Describe management groups.
* Describe the hierarchy of resource groups, subscriptions, and management groups.

---


## Module (4/6): Azure Policy initiatives

> **Context**: Module (4/6): Azure Policy initiatives

### Unit (1/8): Introduction

[Read in English](#)

# Introduction

Azure Policy is a service that allows you to create, assign, and manage governance policies that enforce rules and effects over Azure resources to ensure that they stay compliant with your IT governance standards. These policies enforce various rules and effects on resources, ensuring that they adhere to corporate standards and service-level agreements. These policies are described in JSON format and are known as policy definitions. Azure Policy is crucial for enforcing organizational standards and assessing compliance on a large scale.

Azure Policy initiatives are a collection of Azure Policy definitions that are grouped together toward a specific goal or purpose. By consolidating multiple Azure policies into a single item, Azure Policy initiatives allow centralized control and enforcement of configurations across Azure resources.

Industry-specific organizations in sectors like government, public sector, finance, and others accelerate digital transformation and achieve better business outcomes. They can achieve this objective by adopting specific, sovereignty-focused Azure Policy initiatives to address the complexity of compliance with national and regional regulatory requirements.

Customers can create Azure Policy initiatives that aid in customizing deployments to reduce the time needed to audit environments and help meet established regulatory compliance frameworks and government requirements. The initiatives help public sector partners and customers create cloud guardrails and enforce specific regulations effectively. They can layer policy initiatives to help form a complete solution for their specific needs, and they can use deployment automation to ensure consistency, best practices, and save time.

In this module, you learn how Azure Policy can help do the common tasks related to creating, assigning, and managing policies across your organization, such as:

* Assign a policy to enforce a condition for resources you create in the future
* Create and assign an initiative definition to track compliance for multiple resources
* Resolve a noncompliant or denied resource
* Implement a new policy across an organization

Important

Organizations are wholly responsible for ensuring their own compliance with all applicable laws and regulations. The information provided in this document does not constitute legal advice, and organizations should consult their legal advisors for any questions regarding regulatory compliance.

---

> **Context**: Module (4/6): Azure Policy initiatives

### Unit (2/8): Cloud Adoption Framework for Azure

[Read in English](#)

# Cloud Adoption Framework for Azure

The Microsoft Cloud Adoption Framework for Azure offers comprehensive technical guidance for Microsoft Azure. This end-to-end framework helps cloud architects, IT experts, and business leaders reach their cloud adoption objectives. Cloud Adoption Framework includes best practices, documentation, and tools that Microsoft employees, partners, and customers contribute to formulate and implement effective business and technology strategies for the cloud. For more information, see [Microsoft Cloud Adoption Framework for Azure documentation - Cloud Adoption Framework | Microsoft Learn](/en-us/azure/cloud-adoption-framework/overview).

The following diagram provides high-level information about different methodologies that are included in Microsoft Cloud Adoption Framework for Azure for each phase of your cloud adoption life cycle. Within the framework, Microsoft Azure Policy plays a significant role in the governance framework to help govern your cloud environment and workloads.

[![Screenshot of the high-level information about different methodologies that are included in Microsoft Cloud Adoption Framework for Azure for each phase of your cloud adoption life cycle.](https://learn.microsoft.com/en-us/training/modules/sovereignty-policy-initiatives/media/microsoft-caf-for-azure.png)](media/microsoft-caf-for-azure.png#lightbox)

Cloud governance refers to the management of cloud usage in your organization. The Cloud Adoption Framework - Govern methodology offers a systematic framework for setting up and improving cloud governance in Azure. This guidance applies to organizations across various industries and it addresses crucial areas, such as regulatory compliance, security, operations, cost management, data, resource management, and AI. It's essential for defining and maintaining efficient cloud use.

Comprehensive cloud governance oversees all aspects of cloud use, minimizes various risks (such as compliance, security, resource management, and data-related concerns), and optimizes cloud operations throughout the organization. It ensures that cloud activities are consistent with the overall cloud strategy, facilitating the achievement of business objectives with reduced obstacles.

## Steps for cloud governance

Cloud governance is a continuous process. It requires ongoing monitoring, evaluation, and adjustments to adapt to evolving technologies, risks, and compliance requirements. The Cloud Adoption Framework - Govern methodology divides cloud governance into five steps.

[![Screenshot of a continuous process of Cloud governance.](https://learn.microsoft.com/en-us/training/modules/sovereignty-policy-initiatives/media/steps-for-cloud-governance.svg)](media/steps-for-cloud-governance.svg#lightbox)

1. **Build a governance team** - Establish a dedicated cloud governance team that's responsible for defining, maintaining, and reporting on the progress of cloud governance policies.
2. **Assess cloud risks** - Conduct a thorough risk assessment that's unique to your organization, addressing all risk categories, including regulatory compliance, security, operations, costs, data management, resource management, and AI-related risks.
3. **Document cloud governance policies** - Clearly document cloud governance policies that dictate acceptable cloud usage and outline the rules and guidelines that mitigate identified risks.
4. **Enforce cloud governance policies** - Implement a systematic approach to ensure compliance with cloud governance policies. Use automated tools alongside manual oversight to enforce compliance. These tools help set guardrails, monitor configurations, and ensure adherence to policies.
5. **Monitor cloud governance** - Regularly monitor cloud usage and the governance teams to ensure ongoing compliance with the established cloud governance policies.

You should complete all five steps to establish cloud governance and regularly iterate on steps 2-5 to maintain cloud governance over time.

## Considerations for defining a cloud governance policy

The key considerations when defining a corporate cloud governance policy are as follows:

* **Business risk** â You must document the evolving business risks and the business's tolerance for risk based on data classification and application criticality.
* **Policy and compliance** â You must convert risk decisions into policy statements to establish cloud adoption boundaries efficiently.
* **Process** â You must establish processes to monitor violations and adherence to corporate policies.

[![Screenshot of the key considerations when defining a corporate cloud governance policy.](https://learn.microsoft.com/en-us/training/modules/sovereignty-policy-initiatives/media/cloud-governance.png)](media/cloud-governance.png#lightbox)

The five core disciplines of cloud governance are as follows:

* **Cost management** â Evaluates and monitors costs, including controlling IT expenditures to establish well-defined cost management. It also includes adjusting resources according to demand. It's crucial to exercise control over cloud expenditure to derive greater value from your investments.
* **Security baseline** â Ensures compliance with IT security requirements by applying a security baseline to all adoption efforts.
* **Resource consistency** â Ensures consistency in resource configuration and enforcing practices for onboarding, recovery, and discoverability.
* **Identity baseline** â Ensures that the baseline for identity and access is enforced by consistently applying role definitions and assignments.
* **Deployment acceleration** â Accelerates the deployment of policies through centralization, consistency, and standardization across deployment templates.

Adopting these measures simplifies the compliance process and also enhances the security and efficiency of your cloud environment.

## Cloud governance with Azure Policy

Azure's primary governance tool is [Azure Policy](/en-us/azure/governance/policy/overview). Azure Policy facilitates the governance of all resources, including current and forthcoming resources. It helps to enforce organizational standards and to assess compliance at scale by establishing guardrails across various resources.

Azure Policy allows for centralized management, allowing you to track compliance status and investigate changes leading to noncompliance. You can consolidate all compliance data into a singular repository, which simplifies auditing processes for effective cloud compliance and resource governance. The compliance dashboard offered by Azure Policy presents an aggregated view of the environment's overall state, with the ability to examine details at each resource and each policy level.

Azure Policy ensures consistent adherence to compliance standards and prevents misconfigurations. It also helps bring your resources to compliance through bulk remediation for existing resources and automatic remediation for new resources. Additionally, embedding Azure Policy directly into the Azure platform can significantly reduce the need for external approval processes, thus boosting developer productivity.

Some useful governance actions that you can enforce with Azure Policy include:

* Ensure that your team deploys Azure resources only to allowed regions.
* Enforce geo-replication rules to comply with your data residency requirements.
* Allow only certain virtual machine sizes for your cloud environment.
* Enforce the consistent application of taxonomic tags across resources.
* Recommend system updates on your servers.
* Allow multifactor authentication for all subscription accounts.
* Require resources to send diagnostic logs to an Azure Monitor Logs workspace.

Azure Policy evaluates your resources and highlights resources that aren't compliant with the policies that you create. Azure Policy can also prevent noncompliant resources from being created. Azure Policy comes with built-in policy and initiative definitions for Storage, Networking, Compute, Security Center, and Monitoring. For example, if you define a policy that only allows a certain size for the virtual machines (VMs) to be used in your environment, that policy is invoked when you create a new VM and whenever you resize existing VMs. Azure Policy also evaluates and monitors all current VMs in your environment, including VMs that were created before the policy was created.

In some cases, Azure Policy can automatically remediate noncompliant resources and configurations to ensure the integrity of the state of the resources. For example, if all resources in a specific resource group need to have the *AppName* tag with a value of *SpecialOrders*, Azure Policy can automatically apply that tag if it's missing. However, you maintain full control over your environment. If there's a particular resource that you don't want Azure Policy to automatically update, you can mark that resource as an exception, and the policy won't automatically update it.

Azure Policy also integrates with Azure DevOps by applying any continuous integration and delivery pipeline policies that pertain to the predeployment and post-deployment phases of your applications.

The objective when designing an Azure Policy should be to strike a balance between control and stability in one area with speed and results in the other. The main reason to maintain balance is to ensure that the environment remains highly manageable so that you can implement necessary levels of control to ensure governance without hindering operational efficiency or productivity. In establishing and enforcing these controls, you must take care that your speed to achieve efficiency isn't affected. Hence, achieving this balance between control and stability with speed and results, often requires thoughtful compromise, and it's necessary to carefully evaluate the potential impact before introducing new policies.

For more information, see [Microsoft Cloud Adoption Framework for Azure - Cloud Adoption Framework | Microsoft Learn](/en-us/azure/cloud-adoption-framework/).

---

> **Context**: Module (4/6): Azure Policy initiatives

### Unit (3/8): Azure Policy design principles

[Read in English](#)

# Azure Policy design principles

Governance provides mechanisms and processes to maintain control over your applications and resources in Azure. It involves planning your policy in Azure Policy and setting strategic priorities. While designing your policy, you must organize your cloud-based resources to secure, manage, and track costs that are related to your workloads.

## Hierarchy for governance

Azure provides four levels of management to establish proper governance: Management groups, Subscriptions, Resource groups, and Resources. You can build a flexible structure of management groups and subscriptions to organize your resources into a hierarchy for unified policy and access management. The following diagram shows an example of creating a hierarchy for governance by using management groups.

[![Screenshot showing an example of creating a hierarchy for governance by using management groups.](https://learn.microsoft.com/en-us/training/modules/sovereignty-policy-initiatives/media/azure-governance-hierarchy.png)](media/azure-governance-hierarchy.png#lightbox)

The Azure structure starts with the tenant root group at the top, followed by a hierarchy of management groups, which can extend to six levels beneath the root. The definition of each level in the management hierarchy and relationship between these levels is as follows:

| Concept | Description |
| --- | --- |
| **Resource** | A resource is the basic building block of Azure, and it includes instances of services that you create, provision, deploy, and so on. Virtual machines (VMs), virtual networks, databases, AI services, and so on, are considered resources in Azure. |
| **Resource groups** | Resource groups are groupings of resources. When you create a resource, you must place it into a resource group. While a resource group can contain many resources, a single resource can only be in one resource group at a time.     When you apply an action to a resource group, that action applies to all resources in the resource group. If you delete a resource group, all resources are deleted. If you grant or deny access to a resource group, all resources in the resource group are also granted or denied access. |
| **Subscriptions** | In Azure, subscriptions are a unit of management, billing, and scale. Similar to how resource groups are a way of logically organizing resources, subscriptions allow you to logically organize your resource groups and facilitate billing. Each subscription has limits or quotas on the number of resources that you can create and use. Organizations can use subscriptions to manage costs and the resources that users, teams, and projects create.     Using Azure requires an Azure subscription. An Azure subscription provides you with authenticated and authorized access to Azure products and services. It also allows you to provision resources. An Azure subscription links to an Azure account, which is an identity in Microsoft Entra ID or in a directory that Microsoft Entra ID trusts. |
| **Management groups** | Azure management groups provide a level of scope above subscriptions. If you have many subscriptions, you might need a way to efficiently manage access, policies, and compliance for those subscriptions. You organize subscriptions into containers called management groups and then apply governance conditions to the management groups.     Management groups give you enterprise-grade management at a large scale, no matter what type of subscriptions you might have. Management groups can be nested. |

You can apply management settings at any of these levels of scope. The level that you select determines how widely the setting is applied. Lower levels inherit settings from higher levels. For example, when you apply a policy to the subscription, the policy is applied to all resource groups and resources in that subscription. When you apply a policy on the resource group, that policy is applied to that resource group and all its resources. However, another resource group won't have that policy assignment. All subscriptions within a management group automatically inherit the conditions that are applied to the management group.

## Introduction to Azure Resource Manager

Azure Resource Manager is the deployment and management service for Azure. It provides a management layer that allows you to create, update, and delete resources in your Azure account.

Azure operations are classified into two main types: control plane and data plane. The control plane helps you manage resources in your subscription, while the data plane allows you to access the capabilities provided by instances of specific resource types.

### Control plane

Azure Policy operates in the control plane to enforce rules and compliance on your resources. Azure Resource Manager manages all control plane operations in Azure and includes the different components that are centralized between the different services. Azure Policy is integrated with Azure Resource Manager.

[![Screenshot of the control plane operations, components, and essential functions that Azure Resource Manager manages.](https://learn.microsoft.com/en-us/training/modules/sovereignty-policy-initiatives/media/azure-policy-and-resource-manager.png)](media/azure-policy-and-resource-manager.png#lightbox)

Azure Resource Manager manages essential functions, such as template-based deployments, role-based access control (RBAC), auditing, monitoring, and tagging, which provides a unified management experience for Azure resources after deployment. For example, consider a scenario where you have a storage account. With Azure Resource Manager, you can create the storage account and enforce a policy that mandates encryption for all storage accounts.

When you send a control plane request through any of the Azure APIs, tools, or SDKs, Azure Resource Manager receives the request. All capabilities that are available in the portal are also available through PowerShell, Azure CLI, REST APIs, and client SDKs. These tools use the same API to process requests, ensuring uniform results and capabilities. The Resource Manager authenticates and authorizes the request before forwarding it to the appropriate Azure resource provider that completes the operation.

### Data plane

The data plane is where the actual data operations occur, and Azure Policy ensures that the resources you interact with in the data plane are compliant with your policies. Data plane operations involve direct interaction with the data stored in a resource. Continuing with the previous example, you engage with the storage account to upload or download files. This interaction is handled directly by the data plane of the storage account rather than being managed by Azure Resource Manager.

Data plane operations aren't limited to REST API. Requests are made directly to the data endpoints of services (for example, accessing data in Microsoft Azure Storage, querying an SQL database, or reading secrets from Microsoft Azure Key Vault). Each Azure service handles these requests internally, bypassing Azure Resource Manager, and directly managing the data through its resource provider. Service-specific access controls, such as RBAC or access control lists (ACLs), often manage data plane permissions. The service responds with the data or result of the data operation, ensuring that the requester has the correct permissions.

Azure Policy allows individual Azure services to implement an Azure Policy extension, enhancing policy behavior and integration with specific resource providers. Azure Policy currently supports data plane operations through the following resource provider modes:

* **Microsoft.Kubernetes.Data** - Used for managing Kubernetes clusters and components such as pods, containers, and ingresses.
* **Microsoft.KeyVault.Data** - Used for managing vaults and certificates in Azure Key Vault.
* **Microsoft.Network.Data** - Used for managing Microsoft Azure Virtual Network Manager custom membership policies by using Azure Policy.
* **Microsoft.ManagedHSM.Data** - Used for managing Azure Key Vault Managed HSM keys by using Azure Policy.
* **Microsoft.DataFactory.Data** - Used for using Azure Policy to deny Microsoft Azure Data Factory outbound traffic domain names.
* **Microsoft.MachineLearningServices.v2.Data** - Used for managing Microsoft Azure Machine Learning model deployments. This Resource Provider mode reports compliance for newly created and updated components.

For more information, see [Resource Provider Modes](/en-us/azure/governance/policy/concepts/definition-structure-basics#resource-provider-modes).

## Operation flows of Azure Resource Manager

Azure Resource Manager includes two scenarios for handling Azure requests: **Greenfield** and **Brownfield**. As you deploy resources, Azure Resource Manager understands when to create new resources and when to update existing resources.

[![Screenshot of two scenarios for handling Azure requests, Greenfield and Brownfield.](https://learn.microsoft.com/en-us/training/modules/sovereignty-policy-initiatives/media/operation-flows.png)](media/operation-flows.png#lightbox)

**Greenfield** refers to a scenario where an Azure Policy (policy-first) exists, and when you're creating or updating an Azure resource.

For example, you're creating a new resource by calling an HTTPS REST API into Azure Resource Manager, that is, targeting a specific resource provider. In Azure Resource Manager, the request goes through different layers, including role-based access control (RBAC) and Azure Policy. These layers are only two of the many other layers, but it's important to understand that Azure Policy comes after RBAC. If you don't have permissions to run a given operation, then Azure Policy isn't considered or called because it would fail on the RBAC stage. If you have permissions, the request goes through Azure Policy and is evaluated against any policy. For resource updates, you send only the changes (delta) in the request payload in the existing resource. Azure Policy requires full visibility of the current state of the resource. Azure Policy merges the delta that you're sending by reading the current state. Then, the target state is obtained as a result of the merger, and that's what gets evaluated against your policies.

**Brownfield** is the scenario where the resources exist already (resource-first), and you're assigning a new Azure Policy to those resources.

In this case, policy evaluation happens through a compliance scan, which runs automatically every 24 hours, or it can be manually triggered. The duration of the scan is unpredictable, but after it's completed, the compliance state of existing resources is updated. To perform this evaluation, Azure Policy reads all existing resources in the scope. You can create an Azure policy that prohibits resources from being created outside of a certain region, such as West Europe. Existing resources outside this region aren't deleted but are flagged as noncompliant after the policy is applied, and future attempts to create resources outside West Europe fail.

---

> **Context**: Module (4/6): Azure Policy initiatives

### Unit (4/8): Azure Policy resources

[Read in English](#)

# Azure Policy resources

Azure Policy enforces organizational standards and assesses compliance at scale. It evaluates Azure resources and actions by comparing their properties to business rules, providing an aggregated view of the environment's overall state. This policy allows for detailed analysis down to each resource and policy level with granularity. Six policy resources are available in Azure, and multiple different concepts apply to these Azure policy resources.

[![Screenshot of six policy resources that are available in Azure and multiple concepts apply to these Azure policy resources.](https://learn.microsoft.com/en-us/training/modules/sovereignty-policy-initiatives/media/policy-resources.png)](media/policy-resources.png#lightbox)

## Definitions

Azure Policy definitions describe resource compliance conditions and the effect to take if a condition is met. Several settings determine which resources are evaluated by any Azure Policy. You explore these settings in the next unit, **Azure Policy definitions**. The primary concept to which these settings can be applied is scope.

Scope in Azure Policy is the same as the levels of hierarchy for governance in Azure. Four levels of management scope are under the root tenant: the management groups, subscriptions, resource groups, and resources. The definition might be saved in a management group or a subscription. The definition location determines the scope to which the initiative or policy can be assigned. An assignment also has several properties that set a scope. The use of these properties determines which resource for Azure Policy to evaluate and which resources count toward compliance

You can apply management settings at any of these levels of scope. The level that you select determines how widely the setting is applied. Lower levels inherit settings from higher levels. For more information, see [Scope in Azure Policy](/en-us/azure/governance/policy/concepts/scope).

## Initiatives

Azure Policy initiatives, also known as a policy set, allow you to group several policy definitions to simplify assignments and management because you work with the initiatives as a single item. Initiatives offer a streamlined and automated approach to governance, allowing organizations to manage and monitor compliance at scale. The initiative definition contains all policy definitions to help track your compliance state for a larger goal, such as organizational compliance goals or compliance with regulatory frameworks. For example, multiple tagging policy definitions can be grouped into a single initiative, and rather than assigning each policy individually, you can apply the initiative to Azure resources. A JSON can be used to create a policy initiative definition. For more information, see [Azure Policy initiative definition structure](/en-us/azure/governance/policy/concepts/initiative-definition-structure).

For more information about Azure Policy built-ins and patterns, see [Azure Policy samples](/en-us/azure/governance/policy/samples/).

**Built-in policy** is a type of policy definition that's generated by Azure Resource Providers and is available by default. A group of such policy definitions is known as a **built-in initiative**. Azure built-in policy initiatives are a powerful tool set that enables centralized control across Azure resources and enforcement of specific configurations. These initiatives comprise a collection of policy definitions and support compliance with various regulatory frameworks, industry standards, and security best practices.

For a list of built-in policies and initiatives, see [Policies](/en-us/azure/governance/policy/samples/built-in-policies) and [Initiatives](/en-us/azure/governance/policy/samples/built-in-initiatives).

**Custom policy** is a type of policy definition that's written by a policy user when no built-in policy maps to your requirements. A group of such policy definitions is known as a **custom initiative**. Azure Policy custom initiatives help you to tailor a set of policies specifically to your organization's unique requirements, giving you control to enforce the standards and rules that best fit your environment. Microsoft for Sovereignty makes several custom policy initiatives and compliance mappings accessible through the [industry-policy-portfolio](https://github.com/Azure/industry-policy-portfolio) repository on GitHub.

Microsoft for Sovereignty initiatives and compliance mappings, which expand on the Azure built-in initiatives, help you automate policy enforcement and foster a robust governance framework that reduces the risk of noncompliance. Further, the initiatives also strengthen data protection measures. Organizations can use the large suite of available regulatory compliance built-in initiatives while we continue to expand on other frameworks. These initiatives are available as Azure built-in and custom policy initiatives.

For more information, see [Microsoft for Sovereignty policy portfolio](/en-us/industry/sovereignty/policy-portfolio-baseline).

## Assignments

Policy assignments define which resources are evaluated by a policy definition or initiative. Policy assignments can be done in the portal, an API call, or through the command line interface.

Policy and initiative definitions are deployed to a definition location (management group or subscription). This location determines the scope to which the initiative or policy can be assigned. The location should be the resource container shared by all resources that you want to use the policy definition on. For more information, see [Definition location](/en-us/azure/governance/policy/concepts/scope#definition-location).

Policies and initiatives are assigned to a specific scope (management group, subscription, or resource group). While doing so, you can define several optional aspects, including the resource scope and policy definition.

* Optional *resource selectors* to allow gradual rollout based on resource location or type.
* Optional *overrides* to change the effect of a policy definition without modifying the underlying definition.
* *enforcementMode* can be disabled to support "what-if" scenarios without changing the definition, which is equivalent to changing the definition to an audit effect mode, but a way to do it at assignment level. For example, if the policy has *Deny* effects, that denial isn't effective, but you can still view the result of the compliance evaluation of that policy.
* Optional *excluded scopes* to exclude inner containers or resources from the assignment scope.
* *Noncompliance messages* can be defined.
* *Parameters* can be assigned values.
* If you have a policy with the *deployIfNotExists* effect type, a *managed identity* can be assigned (system-assigned or user-assigned) to turn on remediation actions. An assignment has several properties that set a scope. The use of these properties determines which resource for Azure Policy to evaluate and which resources count toward compliance. These properties map to the following concepts:
  + **Inclusion** - For more information, see [Azure Policy assignment structure](/en-us/azure/governance/policy/concepts/assignment-structure).
  + **Exclusion** - For more information, see [Azure Policy assignment structure excluded scopes](/en-us/azure/governance/policy/concepts/assignment-structure#excluded-scopes).

## Exemptions

Use the Policy exemptions feature to *exempt* a resource hierarchy or an individual resource from evaluation of initiatives or definitions. Resources that are *exempt* count toward overall compliance but can't be evaluated or have a temporary waiver. They're created as a child object on the resource hierarchy, or the individual resource granted the exemption.

Policy exemptions aren't created during assignment time, but after, and the effect is still the same as an excluded scope. Two exemption categories exist and are used to group exemptions:

* **Mitigated** - The exemption is granted because the policy intent is met through another method.
* **Waiver** - The exemption is granted because the noncompliance state of the resource is temporarily accepted.

For more information about policy exemption, see [Azure Policy exemption structure](/en-us/azure/governance/policy/concepts/exemption-structure).

## Attestations

Policy attestations are used by Azure Policy to set compliance states of resources or scopes targeted by [manual policies](/en-us/azure/governance/policy/concepts/effect-manual). Each applicable resource requires one attestation for each manual policy assignment. For ease of management, manual policies should be designed to target the scope that defines the boundary of resources whose compliance state needs to be attested.

For more information, see [Azure Policy attestation structure](/en-us/azure/governance/policy/concepts/attestation-structure).

## Remediations

The policy remediation task feature is used to bring resources into compliance based on a definition and assignment. Resources that are noncompliant to a *modify* or *deployIfNotExists* definition assignment can be brought into compliance by using a remediation task. Resources that are newly created or updated that are applicable to a *deployIfNotExists* or *modify* definition assignment are automatically remediated.

For more information, see [Azure Policy remediation task structure](/en-us/azure/governance/policy/concepts/remediation-structure).

---

> **Context**: Module (4/6): Azure Policy initiatives

### Unit (5/8): Azure Policy definitions

[Read in English](#)

# Azure Policy definitions

**Azure Policy definition** describes resource compliance conditions and the action or effects that take place if those conditions are met. The policy consists of two parts:

* A **condition** that compares a resource property field or a value, accessed by using aliases, to a required value.
* The **effect** determines what happens when the policy rule is evaluated to match the condition. For each new resource, an updated resource, or an existing resource, the effects behave differently.

## Anatomy of a policy definition

You use JSON to create a policy definition that contains the elements shown in the following table.

| Element | Description | Properties or values |
| --- | --- | --- |
| *displayName (string, max 128 characters)* | Used to identify the policy definition. |  |
| *description (string, max 512 characters)* | Provides context for when the definition is used. |  |
| *policyType (read-only string)* | Indicates the origin of the policy definition. This property can't be set, but SDK returns three values which are visible in the portal. | â Built in: Provided and maintained by Microsoft. â Custom: Custom definitions created by the customer. â Static: Regulatory Compliance policy with Microsoft ownership. |
| *mode (string)* | Configured depending on the target of the policy: an Azure Resource Manager property or a Resource Provider property. | â Resource Manager Modes:     o On All: Evaluates resource groups, subscriptions, and all resource types.     o Indexed: Evaluates resource groups, subscriptions, and all resource types. â Resource Provider Modes (limited to Built in policies and fully supported):     o Microsoft.Kubernetes.Data     o Microsoft.KeyVault.Data     o Microsoft.Network.Data â Resource Provider Modes (limited to Built in policies and in preview mode):     o Microsoft.ManagedHSM.Data     o Microsoft.DataFactory.Data |
| *version (string, optional)* | Built-in policy definitions can host multiple versions with the same definitionID. If no version number is specified, all experiences show the latest version of the definition. |  |
| *metadata (object, optional, max 1,024 characters)* | Stores information about the policy definition. | Common properties (for Built-in policies): â *version (string)*: Tracks details about the version of the contents of a policy definition. â *category (string)*: Determines under which category in the Azure portal the policy definition is displayed. â *preview (Boolean)*: True or false flag that indicates if the policy definition is in preview. â *deprecated (Boolean)*: True or false flag that indicates if the policy definition is deprecated. â *portalReview (string)*: Determines if parameters require review in the portal. |
| *parameters (object, optional)* | Help simplify your policy management by reducing the number of policy definitions. By including parameters in a policy definition, you can reuse that policy for different scenarios by using different values. | Properties: â name â type (String, Array, Object, Boolean, Integer, Float, DateTime) â metadata (description, displayName, strongType, assignPermissions) â defaultValue â allowedValues â schema |
| *policyRule (object)* | The effect of a policy is defined in the *policyRule*. The policy rule consists of the *if and then* blocks. â In the *if* block, you define one or more conditions that specify when the policy applies. â In the *then* block, you define the effect that happens when the *if* conditions result true. |  |

```
{
  "displayName": "Allowed locations",
  "description": "This policy enables you to restrict the locations your organization can specify when deploying resources. Use to enforce your geo-compliance requirements. Excludes resource groups, Microsoft.AzureActiveDirectory/b2cDirectories, and resources that use the 'global' region.",
  "policyType": "BuiltIn",
  "mode": "Indexed",
  "metadata": {
    "version": "1.0.0",
    "category": "General"
  },
  "parameters": {
    "listOfAllowedLocations": {
      "type": "Array",
      "metadata": {
        "description": "The list of locations that can be specified when deploying resources.",
        "strongType": "location",
        "displayName": "Allowed locations"
      }
    }
  },
    "policyRule": {
      "if": {
        "allOf": [
          {
            "field": "location",
            "notIn": "[parameters('listOfAllowedLocations')]"
          },
          {
            "field": "location",
            "notEquals": "global"
          },
          {
            "field": "type",
            "notEquals": "Microsoft.AzureActiveDirectory/b2cDirectories"
          }
        ]
      },
      "then": {
        "effect": "deny"
      }
    }
  }
```

In the given example, *b2cDirectories* is excluded from the policy logic because its location field isn't a region (it can be "United States," "Europe," "Asia Pacific," or "Australia"). This logic can be enforced with a separate policy.

## Logical operators and conditions (*if* blocks)

The first part of the *policyRule* in an Azure Policy definition is the *if* block. This block defines the conditions for which the policy evaluates the resources. A policy definition can contain several conditional statements. Depending on your evaluation requirements, you might or might not need each statement to be true, and you might only need some of them to be true.

### Logical operators supported in the *if* block

In the *if* condition, you can put different logical operators.

| Operator | Type | Description |
| --- | --- | --- |
| *not* | {condition or operator} | The *not* syntax inverts the result of the condition. |
| *allOf* | [{condition or operator}, {condition or operator}] | The *allOf* syntax (like the logical *and* operation) requires all conditions to be true. |
| *anyOf* | [{condition or operator}, {condition or operator}] | The *anyOf* syntax (like the logical *or* operation) requires one or more conditions to be true. |

The following example shows use of the *allOf* logical operator:

```
{
  "if": {
    "allOf": [
      {
        "field": "location",
        "notIn": "[parameters('listOfAllowedLocations')]"
      },
      {
        "field": "location",
        "notEquals": "global"
      },
      {
        "field": "type",
        "notEquals": "Microsoft.AzureActiveDirectory/b2cDirectories"
      }
    ]
  },
  "then": {
    "effect": "deny"
  }
}
```

### Nested logical operations

Logical operations are optional and can be nested to create complex scenarios.

The following example shows a *not* operation nested in an *allOf* operation:

```
"if": {
    "allOf": [
      {
        "not": {
          "field": "tags",
          "containsKey": "application"
        }
      },
      {
        "field": "type",
        "equals": "Microsoft.Storage/storageAccounts"
      }
    ]
  },
```

### Conditions

Properties like fields, values, or counts can be evaluated within a condition.

|  |  |  |
| --- | --- | --- |
| **Fields** | Conditions that evaluate whether the values of properties in the resource request payload meet certain criteria can be formed by using a field expression. | Name, fullName, kind, type, location, ID, identity.type, tags, tags['tagName'], property aliases |
| **Value** | Conditions that evaluate whether a value meets certain criteria can be formed by using a value expression. |  |
| **Count** | Conditions that count how many members of an array meet certain criteria can be formed by using a count expression. | â Field count, value count â The current () function returns the value of the array member that's being evaluated |

The condition in an Azure Policy assesses whether the evaluated values for the properties, such as Fields, Value, or Count, meets certain criteria. If the result of a function is an error, the policy results in a deny effect. This result can be avoided while testing by disabling *enforcementMode* in the assignment. For more information, see [Enforcement Mode](/en-us/azure/governance/policy/concepts/assignment-structure#enforcement-mode).

| Evaluation criteria | Value type |
| --- | --- |
| *equals* | stringValue |
| *notEquals* | stringValue |
| *like* | stringValue |
| *notLike* | stringValue |
| *match* | stringValue |
| *notMatch* | stringValue |
| *matchInsensitively* | stringValue |
| *notMatchInsensitively* | stringValue |
| *contains* | stringValue |
| *notContains* | stringValue |
| *In* | ["stringValue1", "stringValue2"] |
| *notIn* | ["stringValue1", "stringValue2"] |
| *containsKey* | keyName |
| *notContainsKey* | keyName |
| *less* | dateValue |
| *less* | stringValue |
| *less* | intValue |
| *lessOrEquals* | dateValue |
| *lessOrEquals* | stringValue |
| *lessOrEquals* | intValue |
| *greater* | dateValue |
| *greater* | stringValue |
| *greater* | intValue |
| *greaterOrEquals* | dateValue |
| *greaterOrEquals* | stringValue |
| *greaterOrEquals* | intValue |
| *exists* | bool |

The following JSON is an example of using conditions:

```
{
  "if": {
    "allOf": [
      {
        "value": "[resourceGroup().name]",
        "like": "*netrq"
      },
      {
        "field": "type",
        "notLike": "Network/*"
      }
    ]
  },
  "then": {
    "effect": "deny",
    "details": {
      "count": {
        "field": "Microsoft.Network/virtualNetworks/addressSpace.addressPrefixes[*]",
        "where": {
          "value": "[ipRangeContains('10.0.0.0/24', current('Microsoft.Network/virtualNetworks/addressSpace.addressPrefixes[*]'))]",
          "equals": "greater"
        }
      }
    }
  }
}
```

### Policy functions

Functions can be used to introduce extra logic into a policy rule. They're resolved in the policy rule of a policy definition and in the parameter values that are assigned to the policy definitions in an initiative.

The Resource Manager template functions are available to use in a policy rule except a [few policy functions and user-defined functions](/en-us/azure/governance/policy/concepts/definition-structure-policy-rule#policy-functions).

The *utcNow()* function is available to use in a policy rule but differs from use in an Azure Resource Manager template (ARM template). Unlike an ARM template, this function can be used outside *defaultValue*. It returns a string set to the current date and time in Universal ISO 8601 DateTime format `yyyy-MM-ddTHH:mm:ss.fffffffZ`.

The following table describes the functions that are only available in policy rules.

| Function | Description |
| --- | --- |
| `addDays(dateTime, numberOfDaysToAdd)` | â `dateTime`: [Required] string - String in the Universal ISO 8601 DateTime format 'yyyy-MM-ddTHH:mm:ss.FFFFFFFZ'. â `numberOfDaysToAdd`: [Required] integer - Number of days to add. |
| `Field(fieldName)` | â `fieldName`: [Required] string - Name of the [field](/en-us/azure/governance/policy/concepts/definition-structure-policy-rule#fields) to retrieve. â Returns the value of that field from the resource evaluated by the *If* condition. â `field` is primarily used with `auditIfNotExists` and `deployIfNotExists` to reference fields on the resource that are being evaluated. |
| `requestContext().apiVersion` | Returns the API version of the request that triggered policy evaluation. This value is the API version that was used in the PUT/PATCH request for evaluations on resource creation/update. The latest API version is always used during compliance evaluation on existing resources. |
| `policy()` | Returns the following information about the policy that's being evaluated. Properties can be accessed from the returned object. `"assignmentId": ""`, `"definitionId": ""`, `"setDefinitionId": ""`, `"definitionReferenceId": ""` |
| `ipRangeContains(range, targetRange)` | â `range`: [Required] string - String specifying a range of IP addresses to check if the *targetRange* is within range. â `targetRange`: [Required] string - String specifying a range of IP addresses to validate as included within the *range*.  Returns a *boolean* for whether the *range* IP address range contains the *targetRange* IP address range. Empty ranges or mixing between IP families isn't allowed and results in evaluation failure. |
| `current(indexName)` | Special function that can only be used inside count expressions. |

## Effect types (*then* blocks)

The second part of the *policyRule* in an Azure Policy definition is the *then* block. This block defines the effect that takes place when the policy rule is evaluated to match the condition resources. More than one effect can be valid for a given policy definition. Parameters are often used to specify allowed effect values (*allowedValues*) in such cases so that a single definition can be more versatile during assignment. Resource properties and logic in the policy rule can determine whether a certain effect is considered valid to the policy definition.

| Effect | Description | Type |
| --- | --- | --- |
| *disabled* | The *disabled* effect is a way to deactivate the policy. If a policy definition has *Disabled* as its effect, any assignments of that policy aren't active. This effect is checked first to determine if the policy rule should be evaluated. This flexibility makes it possible to deactivate a single assignment instead of deactivating all of that policy's assignments. | Synchronous evaluation |
| *append* | The *append* effect is used to add more fields to the requested resource during creation or update. It's mostly obsolete because *Modify* can also be used to add fields to the request. | Synchronous evaluation |
| *modify* | The *modify* effect is used to add, update, or remove properties or tags on a subscription or resource during creation or update. It allows Azure Policy to modify requests to Azure Resource Manager by altering fields to ensure compliance. | Synchronous evaluation |
| *deny* | The *deny* effect is used to prevent a resource request that doesn't match defined standards through a policy definition and fails the request. | Synchronous evaluation |
| *denyAction* | The *denyAction* effect is used to block requests based on intended action to resources at scale. Currently, the only supported action is DELETE. | Synchronous evaluation |
| *audit* | The *audit* effect is used to create a warning event in the activity log when you're evaluating a noncompliant resource, but it doesn't stop the request. | Asynchronous evaluation |
| *auditIfNotExists* | The *auditIfNotExists* effect allows the auditing of resources that are related to the resource that matches the *if* condition but doesn't have the properties specified in the details of the *then* condition. | Asynchronous evaluation |
| *deployIfNotExists* | The *deployIfNotExists* policy definition runs a template deployment when the condition is met. It can trigger deployment of a related resource based on the compliance state of the currently evaluated resource. | Asynchronous evaluation |
| *manual* | The *manual* effect allows you to self-attest the compliance of resources or scopes. When a policy definition with *Manual* effect is assigned, you can set the compliance states of targeted resources or scopes through custom attestations. | Manual attestation |

The following list provides general guidance around interchangeable effects:

* *audit*, *deny*, and either *modify* or *append* are often interchangeable.
* *auditIfNotExists* and *deployIfNotExists* are often interchangeable.
* *manual* isn't interchangeable.
* *disabled* is interchangeable with any effect.

Multiple policies can be assigned to a single resource at the same scope or at different scopes. Each policy mostly has a different effect defined. The condition and effect for each policy is independently evaluated. The net result of layering policy definitions is considered **cumulative most restrictive**.

---

> **Context**: Module (4/6): Azure Policy initiatives

### Unit (6/8): Evaluation of resources through Azure Policy

[Read in English](#)

# Evaluation of resources through Azure Policy

A significant benefit of Azure Policy is the insight and controls that it provides over resources in a subscription or management group of subscriptions. This control can be used to prevent resources from being created in the wrong location, enforce common and consistent tag usage, or audit existing resources for appropriate configurations and settings. Before you review compliance data and react to it, you need to understand the evaluation triggers, timings, and the resource compliance states.

## Evaluation triggers

Evaluations of assigned policies and initiatives happen as the result of various events:

* A policy or initiative is newly assigned to a scope
* A policy or initiative already assigned to a scope is updated
* A resource is deployed to or updated in a scope with an assignment through Azure Resource Manager, REST API, or a supported SDK
* A subscription (resource type Microsoft.Resources/subscriptions) is created or moved in a management group hierarchy with an assigned policy definition that targets the subscription resource type
* A policy exemption is created, updated, or deleted
* Standard compliance evaluation cycle
* The machine configuration resource provider is updated with compliance details by a managed resource
* On-demand scan

For more information, see [Evaluation triggers](/en-us/azure/governance/policy/how-to/get-compliance-data#evaluation-triggers).

## Evaluation timing

When you're working with policy assignments in Azure, you need to understand the behavior and timing of compliance scans, especially in Brownfield scenarios, where new policies are applied to existing resources. Compliance scans through Azure policies are triggered by various methods:

* **Automatic full scan** - A full compliance scan is triggered automatically every 24 hours.
* **Manual scan for Brownfield scenarios** - In cases where a new policy is applied to existing resources (Brownfield scenarios), you can manually trigger a compliance scan by running *az policy state trigger-scan*.

When you assign a new policy, a delay can occur in the policy taking effect, which can be up to 30 minutes. The Azure Resource Manager cache holds session data, and it can take time for the policy to propagate in the same session. To bypass the caching delay, you can sign out and sign back in to refresh the Azure Resource Manager cache, which ensures that the new policy is applied immediately to the defined scope.

After the scan starts, several factors influence how long it takes for a compliance scan to complete:

* **Policy definitions** - The size and complexity of the policy definitions can increase scan time.
* **Number of policies** - The more policies applied, the longer the scan might take.
* **Scope size** - The size of the resource scope assigned to the policy also plays a role.
* **System load** - Compliance scans are a low-priority operation, meaning that if the system is busy with more critical tasks, the scan might take longer. The system prioritizes interactive and high-importance operations, so scans might take several minutes, or tens of minutes, even in smaller environments.
* **Synchronous scan (Low-Priority Execution)** - Because compliance scans are synchronous and assigned a low priority in Azure's system, they're delayed if the system is busy. This scan can significantly extend the time it takes for the scan to complete, even for smaller scopes or policies.

This understanding of the compliance scan process and potential delays allows you to better manage the application and avoid unnecessary waiting, especially in environments with complex or extensive policy definitions.

## Resource compliance states

When initiative or policy definitions are assigned, Azure Policy determines which resources are applicable. Then, it evaluates those resources that aren't excluded or exempted. Evaluation provides one of the compliance states to each resource based on conditions in the policy rule and each resource's adherence to those requirements.

* **Non-compliant**
* **Compliant**
* **Error** (for template or evaluation error)
* **Conflicting** (two or more policy assignments in the same scope with contradicting rules, such as two policies appending the same tag with different values)
* **Protected** (resource covered under an assignment with a *denyAction* effect)
* **Exempted Unknown** (default state for definitions with a *manual* effect)

When multiple resources or policies have varying compliance states, the overall compliance state is assessed individually for each resource and for each policy assignment. Azure Policy ranks each compliance state so that one wins over another in this situation. The rank order of the states is as given in the previous list of compliance states.

The compliance percentage is determined by dividing **Compliant**, **Exempt**, and **Unknown** resources by total resources. Total resources include resources with **Compliant**, **Non-compliant**, **Unknown**, **Exempt**, **Conflicting**, and **Error** states.

For more information on when the policies return these states for any particular resource, see [Azure Policy compliance states](/en-us/azure/governance/policy/concepts/compliance-states).

## Enforcement Mode

*enforcementMode* is a property of a policy assignment that lets you deactivate the enforcement of certain policy effects. This mode allows you to test the policy's outcome on existing resources without initiating the policy effect or triggering entries in the [Azure Activity log](/en-us/azure/azure-monitor/essentials/platform-logs-overview). The *enforcementMode* can be changed to Enabled after the policy is thoroughly tested.

This scenario is commonly referred to as *What If* and aligns to safe deployment practices. The *enforcementMode* is different from the *disabled* effect. The *disabled* effect prevents resource evaluation from happening at all while *enforcementMode* lets the evaluation happen without the effect taking place.

The following table describes this property's values.

| Mode | JSON value | Type | Remediate manually | Activity log entry | Description |
| --- | --- | --- | --- | --- | --- |
| Enabled | Default | string | Yes | Yes | The policy effect is enforced during resource creation or update. |
| Disabled | DoNotEnforce | string | Yes | No | The policy effect isn't enforced during resource creation or update. |

If *enforcementMode* isn't specified in a policy or initiative definition, the value *Default* is used. Remediation tasks can be started for *deployIfNotExists* policies, even when *enforcementMode* is set to *DoNotEnforce*.

## Policy enforcement and safe deployment best practices

Without the appropriate knowledge of best practices and proper testing, applying a set of policy to an existing environment that's running production workloads can result in unintended behaviors of policy resources. Treating policy as code (keeping your policy definitions in source control, and whenever a change is made, testing and validating that change) allows you to automate testing and make sure that no manual error factor happens. The best practices framework focuses on minimizing the impact of policy changes while ensuring compliance, and it includes two aspects:

* **First aspect** - Start from Assignments of new policies with *enforcementMode* Disabled. When assigning policies that include deny or modify actions, beginning with *enforcementMode* Disabled allows you to view the compliance state and evaluate policy outcomes without triggering actions or denying operations. This "what-if" scenario minimizes impact and helps identify issues in the new policies or changes without disrupting the environment.
* **Second aspect** - Deploy policies in deployment rings. To control potential negative impacts, policies should be deployed gradually in smaller subsets and then in bigger sets. You can start with test and development environments and then move to production by applying the policy to a small subset first. This strategy helps in testing the policy thoroughly. Gradually expanding the scope (through deployment rings) can cover the full production environment.

The following diagram shows how to apply the safe deployment best practices framework for Azure Policy assignments.

[![Screenshot of how to apply the safe deployment best practices framework for Azure Policy assignments.](https://learn.microsoft.com/en-us/training/modules/sovereignty-policy-initiatives/media/safe-deployment.png)](media/safe-deployment.png#lightbox)

The following steps correspond with the outlined steps in the preceding screenshot:

1. **Create definition** - Begin by defining the policy definition with the scope as root (tenant).
2. **Create assignment** - Define deployment rings (1 to 5) by using resource selectors. Assign the policy to a specific scope (such as a resource group, subscription, or management group) in Ring 5. Assign with *enforcementMode* Disabled to evaluate compliance without enforcing changes.
3. a) **Compliance check** - Verify that the policy is being applied correctly and that the desired compliance state is achieved for the resources in Ring 5.

   b) **Application health check** - Assess the impact of the policy for the resources in Ring 5. Ensure that no unexpected side effects exist.
4. **Repeat for each ring (Non-production)** - Repeat step 3 for all nonproduction environment rings.
5. **Update assignment (Optional)** - If necessary, adjust the policy definition or assignment based on the evaluation of resources of the nonproduction environment and then reassign it to the resources in Ring 5 with the *enforcementMode* Enabled.
6. a) **Compliance check** - Reevaluate compliance after making changes (same as step 3a).

   b) **Application health check** - Again, verify that the policy isn't causing issues (same as step 3b).
7. **Repeat for each ring (Non-production)** - Repeat step 6 for all nonproduction environment rings.
8. **Repeat for production rings** - After the policy is validated in a nonproduction environment, gradually deploy it to production environments, starting with a smaller subset (ring) and expanding the scope over time.

For more detailed steps on the safe deployment of Azure Policy assignments with different effects, see [Safe deployment of Azure Policy assignments](/en-us/azure/governance/policy/how-to/policy-safe-deployment-practices#steps-for-safe-deployment-of-azure-policy-assignments-with-deny-or-append-effects).

## Reacting to policy state changes

Azure Policy events allow applications to react to state changes. This integration is done without the need for complicated code or expensive and inefficient polling services. Events from Azure Policy (Event Source) are pushed through Microsoft Azure Event Grid to Event Handlers.

[![Screenshot of how Azure Policy events allow applications to react to state changes.](https://learn.microsoft.com/en-us/training/modules/sovereignty-policy-initiatives/media/reacting-to-policy-changes.png)](media/reacting-to-policy-changes.png#lightbox)

Azure Event Grid provides reliable delivery services to your applications through rich retry policies and dead-letter delivery. Event Grid takes care of the proper routing, filtering, and multicasting of the events to destinations through Event Grid subscriptions. For more information, see [Azure Event Grid](/en-us/azure/event-grid/).

An Event Handler is the place where the event is sent. Several services, such as Microsoft Azure Functions, Microsoft Azure Logic Apps, or your own custom HTTP listener, can be configured to handle events. You can also use any webhook for handling events.

For more information, see [Event handlers in Azure Event Grid](/en-us/azure/event-grid/event-handlers), [Reacting to Azure Policy state change events](/en-us/azure/governance/policy/concepts/event-overview?tabs=event-grid-event-schema), and the [Route policy state change events to Event Grid with Azure CLI](/en-us/azure/governance/policy/tutorials/route-state-change-events) tutorial.

---

> **Context**: Module (4/6): Azure Policy initiatives

### Unit (7/8): Check your knowledge

[Read in English](#)

# Check your knowledge

## Answer the following questions to see what you learned

1.

What is the purpose of Azure Policy and how does it help in managing resources?

Azure Policy is used to manually configure resources on a case-by-case basis.

Azure Policy assesses compliance at scale and enforces organizational and regulatory standards across Azure environments.

Azure Policy is a networking tool that manages traffic between virtual networks.

Azure Policy is solely for encrypting data at rest in Azure.

2.

What are the two recommended steps to deploy policies safely in an existing environment?

Start from assignments with Enforcement Mode Disabled and then deploy policies in deployment rings.

Start from assignments with Enforcement Mode Enabled and then deploy policies in deployment rings.

Start from assignments with Enforcement Mode Disabled and then deploy policies in parallel.

Start from assignments with Enforcement Mode Enabled and then deploy policies in parallel.

3.

What is the purpose of the Enforcement Mode in Azure Policy?

It prevents resource evaluation from happening at all.

It triggers entries in the Azure Activity log.

It allows testing the policy's outcome on existing resources without initiating the policy effect.

4.

What is the role of Azure Resource Manager in the governance of Azure applications and resources?

It's the deployment and management service for Azure, providing a management layer that allows creation, update, and deletion of resources.

It's a unit of management, billing, and scale in Azure.

It provides a level of scope above subscriptions.

5.

At what levels can Azure Policies be assigned?

Management Group

Management Group and Subscription

Management Group, Subscription, and Resource Group

Subscription and Resource Group

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (4/6): Azure Policy initiatives

### Unit (8/8): Summary

[Read in English](#)

# Summary

Azure Policy is a crucial component of the governance model in the Cloud Adoption Framework for Azure, which is designed to balance control and stability with speed and results. It helps you enforce organizational and regulatory standards and assess compliance at scale through built-in and custom policies and policy initiatives.

The module covered the hierarchical organization of Azure resources, policy operations in Greenfield and Brownfield scenarios, and the various components of policy definitions. You also delved into the evaluation and effects of policies, safe deployment practices, and integration with Event Grid for automated actions based on policy state changes. Key points included:

* Importance of careful policy design
* Testing to ensure effective governance without disrupting operations
* Logical operators and conditions in policy evaluation
* Supported effect types such as *disabled*, *modify*, *deny*, *audit*, *deployIfNotExists*, and *manual*

Additionally, the module emphasized starting with *enforcementMode* deactivated for new policies to test their impact and then deploying policies in rings to gradually expand to production environments.

For more information, see the [Azure Policy](/en-us/azure/governance/policy/overview) documentation.

---


## Module (5/6): Secure your Azure resources with Azure role-based access control (Azure RBAC)

> **Context**: Module (5/6): Secure your Azure resources with Azure role-based access control (Azure RBAC)

### Unit (1/8): Introduction

[Read in English](#)

# Introduction

For any organization using the cloud, securing your Azure resources such as virtual machines, websites, networks, and storage is a critical function. You want to ensure that your data and assets are protected, but still grant your employees and partners the access they need to perform their jobs. Azure RBAC is an authorization system in Azure that helps you manage who has access to Azure resources, what they can do with those resources, and where they have access.

Suppose you work for First Up Consultants, which is an engineering firm that specializes in circuit and electrical design. They've moved their workloads and assets to Azure to make collaboration easier across several offices and other companies. You work in the IT department at First Up Consultants. You're responsible for keeping the company's assets secure, but still allowing users to access the resources they need. You've heard that Azure RBAC can help you manage resources in Azure.

In this module, you'll learn how to use Azure RBAC to manage access to resources in Azure.

## Learning objectives

In this module, you'll:

* Verify access to resources for yourself and others.
* Grant access to resources.
* View activity logs of Azure RBAC changes.

---

> **Context**: Module (5/6): Secure your Azure resources with Azure role-based access control (Azure RBAC)

### Unit (2/8): What is Azure RBAC?

[Read in English](#)

# What is Azure RBAC?

When it comes to identity and access, most organizations that are considering using the public cloud are concerned about two things:

1. Ensuring that when people leave the organization, they lose access to resources in the cloud.
2. Striking the right balance between autonomy and central governance. For example, giving project teams the ability to create and manage virtual machines in the cloud, while centrally controlling the networks those VMs use to communicate with other resources.

Microsoft Entra ID and Azure RBAC work together to make it simple to carry out these goals.

## Azure subscriptions

First, remember that each Azure subscription is associated with a single Microsoft Entra directory. Users, groups, and applications in that directory can manage resources in the Azure subscription. The subscriptions use Microsoft Entra ID for single sign-on (SSO) and access management. You can extend your on-premises Active Directory to the cloud by using **Microsoft Entra Connect**. This feature allows your employees to manage their Azure subscriptions by using their existing work identities. When you disable an on-premises Active Directory account, it automatically loses access to all Azure subscriptions connected with Microsoft Entra ID.

## What's Azure RBAC?

Azure RBAC is an authorization system built on Azure Resource Manager that provides fine-grained access management for resources in Azure. With Azure RBAC, you can grant the exact access that users need to do their jobs. For example, you can use Azure RBAC to let one employee manage virtual machines in a subscription, while another manages SQL databases within the same subscription.

The following video describes Azure RBAC in detail:

You can grant access by assigning the appropriate Azure role to users, groups, and applications at a certain scope. The scope of a role assignment can be a management group, subscription, a resource group, or a single resource. A role assigned at a parent scope also grants access to the child scopes contained within it. For example, a user with access to a resource group can manage all the resources it contains like websites, virtual machines, and subnets. The Azure role that you assign dictates what resources the user, group, or application can manage within that scope.

The following diagram depicts how the classic subscription administrator roles, Azure roles, and Microsoft Entra roles are related at a high level. Child scopes, such as service instances, inherit roles assigned at a higher scope, like an entire subscription.

![Diagram that depicts how the classic subscription administrator roles, Azure roles, and Microsoft Entra roles are related at a high level.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/2-azuread-and-azure-roles.png)

In the preceding diagram, a subscription is associated with only one Microsoft Entra tenant. Also note that a resource group can have multiple resources, but it's associated with only one subscription. Although it's not obvious from the diagram, a resource can be bound to only one resource group.

## What can I do with Azure RBAC?

Azure RBAC allows you to grant access to Azure resources that you control. Suppose you need to manage access to resources in Azure for the development, engineering, and marketing teams. Youâve started to receive access requests, and you need to quickly learn how access management works for Azure resources.

Here are some scenarios you can implement with Azure RBAC:

* Allow one user to manage virtual machines in a subscription and another user to manage virtual networks.
* Allow a database administrator group to manage SQL databases in a subscription.
* Allow a user to manage all resources in a resource group, such as virtual machines, websites, and subnets.
* Allow an application to access all resources in a resource group.

## Azure RBAC in the Azure portal

In several areas in the Azure portal, you'll see a pane named **Access control (IAM)**, also known as *identity and access management*. On this pane, you can see who has access to that area and their role. Using this same pane, you can grant or remove access.

The following shows an example of the Access control (IAM) pane for a resource group. In this example, Alain has been assigned the Backup Operator role for this resource group.

![Screenshot of the Azure portal showing the Access control Role assignment pane with the Backup operator section highlighted.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/2-resource-group-access-control.png)

## How does Azure RBAC work?

You can control access to resources using Azure RBAC by creating role assignments, which control how permissions are enforced. To create a role assignment, you need three elements: a security principal, a role definition, and a scope. You can think of these elements as *who*, *what*, and *where*.

### 1. Security principal (who)

A *security principal* is just a fancy name for a user, group, or application to which you want to grant access.

![An illustration showing security principal including user, group, and service principal.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/2-rbac-security-principal.png)

### 2. Role definition (what)

A *role definition* is a collection of permissions. It's sometimes just called a role. A role definition lists the permissions the role can perform such as read, write, and delete. Roles can be high-level, like Owner, or specific, like Virtual Machine Contributor.

![An illustration listing different built-in and custom roles with zoom-in on the definition for the contributor role.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/2-rbac-role-definition.png)

Azure includes several built-in roles that you can use. The following lists four fundamental built-in roles:

* **Owner**: Has full access to all resources, including the right to delegate access to others.
* **Contributor**: Can create and manage all types of Azure resources, but canât grant access to others.
* **Reader**: Can view existing Azure resources.
* **User Access Administrator**: Lets you manage user access to Azure resources.

If the built-in roles don't meet the specific needs of your organization, you can create your own custom roles.

### 3. Scope (where)

*Scope* is the level where the access applies. This is helpful if you want to make someone a Website Contributor but only for one resource group.

In Azure, you can specify a scope at multiple levels: management group, subscription, resource group, or resource. Scopes are structured in a parent-child relationship. When you grant access at a parent scope, the child scopes automatically inherit those permissions. For example, if a group is assigned the Contributor role at the subscription scope, it will inherit the role for all resource groups and resources within the subscription.

![An illustration showing a hierarchical representation of different Azure levels to apply scope. The hierarchy, starting with the highest level, is in this order: Management group, subscription, resource group, and resource.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/2-rbac-scope.png)

### Role assignment

Once you have determined the who, what, and where, you can combine those elements to grant access. A *role assignment* is the process of binding a role to a security principal at a particular scope for the purpose of granting access. To grant access, you'll create a role assignment. To revoke access, you'll remove a role assignment.

The following example shows how the Marketing group has been assigned the Contributor role at the sales resource group scope.

![An illustration showing a sample role assignment process for Marketing group, which is a combination of security principal, role definition, and scope. The Marketing group falls under the Group security principal and has a Contributor role assigned for the Resource group scope.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/2-rbac-overview.png)

## Azure RBAC is an allow model

Azure RBAC is an *allow* model. This means that when you're assigned a role, Azure RBAC allows you to perform certain actions such as read, write, or delete. If one role assignment grants you read permissions to a resource group, and a different role assignment grants you write permissions to the same resource group, then you'll have read and write permissions on that resource group.

Azure RBAC has something called `NotActions` permissions. You can use `NotActions` to create a set of not allowed permissions. The access a role grantsâthe *effective permissions*âis computed by subtracting the `NotActions` operations from the `Actions` operations. For example, the [Contributor](/en-us/azure/role-based-access-control/built-in-roles#contributor) role has both `Actions` and `NotActions`. The wildcard (\*) in `Actions` indicates that it can perform all operations on the control plane. You'd then subtract the following operations in `NotActions` to compute the effective permissions:

* Delete roles and role assignments
* Create roles and role assignments
* Grant the caller User Access Administrator access at the tenant scope
* Create or update any blueprint artifacts
* Delete any blueprint artifacts

---

> **Context**: Module (5/6): Secure your Azure resources with Azure role-based access control (Azure RBAC)

### Unit (3/8): Knowledge check - What is Azure RBAC?

[Read in English](#)

# Knowledge check - What is Azure RBAC?

## Check your knowledge

1.

What is a role definition in Azure?

A collection of permissions with a name that is assignable to a user, group, or application.

The collection of users, groups, or applications that have permissions to a role.

The binding of a role to a security principal at a specific scope to grant access.

2.

Suppose an administrator wants to assign a role to allow a user to create and manage Azure resources but not be able to grant access to others. Which of the following built-in roles would support this?

Owner

Contributor

Reader

User Access Administrator

3.

What is the inheritance order for scope in Azure?

Management group, Resource group, Subscription, Resource

Management group, Subscription, Resource group, Resource

Subscription, Management group, Resource group, Resource

Subscription, Resource group, Management group, Resource

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (5/6): Secure your Azure resources with Azure role-based access control (Azure RBAC)

### Unit (4/8): Exercise - List access using Azure RBAC and the Azure portal

[Read in English](#)

# Exercise - List access using Azure RBAC and the Azure portal

At First Up Consultants, you've been granted access to a resource group for the marketing team. You want to familiarize yourself with the Azure portal and see what roles are currently assigned.

You need an Azure subscription to complete the exercises. If you don't have an Azure subscription, create a [free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) and add a subscription before you begin. If you're a student, you can take advantage of the [Azure for students](https://azure.microsoft.com/free/students/?cid=msft_learn) offer.

## List role assignments for yourself

Follow these steps to see what roles are currently assigned to you.

1. Sign in to the [Azure portal](https://portal.azure.com?azure-portal=true).
2. On the **Profile** menu, select the ellipsis (**...**) to see more links.

   ![Screenshot of user menu with My permissions highlighted.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/4-my-permissions-menu.png)
3. Select **My permissions** to open the **My permissions** pane.

   ![Screenshot of the My permissions pane.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/4-my-permissions-pane.png)

   You'll find the roles that you've been assigned and the scope. Your list will look different.

## List role assignments for a resource group

Follow these steps to see what roles are assigned at the resource group scope.

1. In the Search box at the top, search for and select **Resource groups**.

   ![Screenshot of the Azure portal that shows how to search for resource groups.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/4-resource-groups.png)
2. In the list of resource groups, select a resource group.

   These steps use a resource group named **example-group**, but your resource group's name will be different.
3. On the left menu pane, select **Access control (IAM)**.

   ![Screenshot showing Access control (IAM) option on the resource group pane.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/4-resource-group-access-control.png)
4. Select the **Role assignments** tab.

   This tab shows who has access to the resource group. Notice that some roles are scoped to **This resource**, while others are **(Inherited)** from a parent scope.

   ![Screenshot showing Role assignments tab for the selected resource group.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/4-resource-group-role-assignment.png)

## List roles

As you learned in the previous unit, a role is a collection of permissions. Azure has more than 70 built-in roles that you can use in your role assignments. To list the roles:

* In the menu bar at the top of the pane, select the **Roles** tab to list of all the built-in and custom roles.

  Select a role's **View** link in the **Details** column, then select the **Assignments** tab to display the number of users and groups assigned to that role.

  ![Screenshot showing a list of Roles and users and groups assigned to each role.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/4-roles-list.png)

In this unit, you learned how to list the role assignments for yourself in the Azure portal. You also learned how to list the role assignments for a resource group.

---

> **Context**: Module (5/6): Secure your Azure resources with Azure role-based access control (Azure RBAC)

### Unit (5/8): Exercise - Grant access using Azure RBAC and the Azure portal

[Read in English](#)

# Exercise - Grant access using Azure RBAC and the Azure portal

A coworker named Alain at First Up Consultants needs permission to create and manage virtual machines for a project on which they're working. Your manager has asked that you handle this request. Using the best practice to grant users the least privileges to get their work done, you decide to assign Alain the Virtual Machine Contributor role for a resource group.

## Grant access

Follow this procedure to assign the Virtual Machine Contributor role to a user at the resource group scope.

1. Sign in to the [Azure portal](https://portal.azure.com?azure-portal=true) as an administrator that has permissions to assign roles, such as [User Access Administrator](/en-us/azure/role-based-access-control/built-in-roles#user-access-administrator) or [Owner](/en-us/azure/role-based-access-control/built-in-roles#owner).
2. In the Search box at the top, search for **Resource groups**.

   ![Screenshot of the Azure portal that shows how to search for resource groups.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/5-resource-groups.png)
3. In the list of resource groups, select a resource group.

   These steps use a resource group named **example-group**, but your resource group's name will be different.
4. On the left menu pane, select **Access control (IAM)**.
5. Select the **Role assignments** tab to display the current list of role assignments at this scope.

   ![Screenshot showing Role assignments tab for the selected resource group.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/5-resource-group-role-assignment.png)
6. Select **Add** > **Add role assignment**.

   If you don't have permissions to assign roles, the **Add role assignment** option will be disabled.

   ![Screenshot that shows Add role assignment menu.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/5-resource-group-add-role-assignment.png)

   The **Add role assignment** page opens.
7. On the **Role** tab, search for and select **Virtual Machine Contributor**.

   ![Screenshot that shows Add role assignment and list of roles.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/5-select-role.png)
8. Select **Next**.
9. On the **Members** tab, select **Select members**.
10. Search for and select a user.

    ![Screenshot of the add role assignment page that shows the select members option.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/5-select-members-option.png)
11. Select **Select** to add the user to the Members list.
12. Select **Next**.
13. On the **Review + assign** tab, review the role assignment settings.
14. Select **Review + assign** to assign the role.

    After a few moments, the user is assigned the Virtual Machine Contributor role at the resource group scope. The user can now create and manage virtual machines just within this resource group.

    ![Screenshot that shows the Virtual Machine Contributor role assigned to a user.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/5-vm-contributor-assignment.png)

## Remove access

In Azure RBAC, you can remove a role assignment to remove access.

1. In the list of role assignments, select **View Assignments**.
2. Search for and check the box for the user with the Virtual Machine Contributor role.
3. Select **Delete**.

   ![Screenshot that shows the Remove role assignment message.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/5-remove-role-assignment.png)
4. In the **Remove role assignments** message that appears, select **Yes**.

In this unit, you learned how to grant a user access to create and manage virtual machines in a resource group using the Azure portal.

---

> **Context**: Module (5/6): Secure your Azure resources with Azure role-based access control (Azure RBAC)

### Unit (6/8): Exercise - View activity logs for Azure RBAC changes

[Read in English](#)

# Exercise - View activity logs for Azure RBAC changes

First Up Consultants reviews Azure RBAC changes quarterly for auditing and troubleshooting purposes. You know that changes get logged in the [Azure Activity Log](/en-us/azure/azure-monitor/essentials/activity-log). Your manager has asked if you can generate a report of the role assignment and custom role changes for the last month.

## View activity logs

The easiest way to get started is to view the activity logs with the Azure portal.

1. Select **All services**, then search for **Activity log**.

   ![Screenshot of the Azure portal showing the location of Activity logs option.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/6-all-services-activity-log.png)
2. Select **Activity log** to open the activity log.

   ![Screenshot of the Azure portal showing the Activity logs.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/6-activity-log-portal.png)
3. Set the **Timespan** filter to **Last month**.
4. Add an **Operation** filter and type **role** to filter the list.
5. Select the following Azure RBAC operations:

   * Create role assignment (roleAssignments)
   * Delete role assignment (roleAssignments)
   * Create or update custom role definition (roleDefinitions)
   * Delete custom role definition (roleDefinitions)

   ![Screenshot showing a list of Operation filter with the four filters selected.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/6-operation-filter.png)

   After a moment, you'll get a list of all the role assignment and role definition operations for the last month. There's also a button at the top of the screen to download the activity log as a CSV file.
6. Select one of the operations to get the activity log details.

   ![Screenshot showing the details for an activity log.](https://learn.microsoft.com/en-us/training/modules/secure-azure-resources-with-rbac/media/6-activity-log-details.png)

In this unit, you learned how to use Azure Activity Log to list Azure RBAC changes in the portal and generate a simple report.

---

> **Context**: Module (5/6): Secure your Azure resources with Azure role-based access control (Azure RBAC)

### Unit (7/8): Module assessment

[Read in English](#)

# Module assessment

## Check your knowledge

1.

Suppose a team member can't view resources in a resource group. Where would the administrator go to check the team member's access?

Check the team member's permissions by going to their **Azure profile > My permissions**.

Go to the resource group and select **Access control (IAM)** > **Check Access**.

Go to one of the resources in the resource group and select **Role assignments**.

2.

Suppose an administrator in another department needs access to a virtual machine managed by your department. What's the best way to grant them access to just that resource?

At the resource scope, create a role for them with the appropriate access.

At the resource group scope, assign the role with the appropriate access.

At the resource scope, assign the role with the appropriate access.

3.

Suppose a developer needs full access to a resource group. If you are following least-privilege best practices, what scope should you specify?

Resource

Resource group

Subscription

4.

Suppose an administrator needs to generate a report of the role assignments for the last week. Where in the Azure portal would they generate that report?

Search for **Activity log** and filter on the **Create role assignment (roleAssignments)** operation.

At the appropriate scope, go to **Access control (IAM)** > **Download role assignments**.

At the appropriate scope, go to **Access control (IAM)** > **Role assignments**.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (5/6): Secure your Azure resources with Azure role-based access control (Azure RBAC)

### Unit (8/8): Summary

[Read in English](#)

# Summary

In this module, you learned about Azure RBAC, and how you can use it to secure your Azure resources. To grant access, you assign users a role at a particular scope. Using Azure RBAC, you can grant only the amount of access to users that they need to perform their jobs.

Azure RBAC has more than 200 built-in roles. However, if your organization needs specific permissions, you can create your own custom roles. Azure keeps track of your Azure RBAC changes in case you need to see what changes were made in the past.

## Further reading

To continue learning about Azure RBAC, check out [What is Azure role-based access control (Azure RBAC)?](/en-us/azure/role-based-access-control/overview).

---


## Module (6/6): Allow users to reset their password with Microsoft Entra self-service password reset

> **Context**: Module (6/6): Allow users to reset their password with Microsoft Entra self-service password reset

### Unit (1/6): Introduction

[Read in English](#)

# Introduction

Suppose you're an IT administrator for a large retail organization. Your organization starts using Microsoft Entra ID to allow employees to securely sign in and use software as a service (SaaS) apps. It also allows access to the organization's resources in Microsoft 365. You're overwhelmed with password-reset requests because you currently reset employees' passwords manually. To get these employees back to being productive quickly and reduce your workload, you decide to evaluate and set up self-service password reset in Microsoft Entra ID.

In this module, you learn how Azure supports this feature and how to set it up. Only paid subscriptions can leverage this, while free and pay-as-you-go can't.

By the end of this module, you'll be able to configure self-service password reset in Microsoft Entra ID.

## Learning objectives

In this module, you:

* Decide whether to implement self-service password reset.
* Implement self-service password reset to meet your requirements.
* Configure self-service password reset to customize the experience.

## Prerequisites

* Basic understanding of Microsoft Entra ID
* A working Microsoft Entra tenant with a subscription package that includes Microsoft Entra ID P1
* An account with at least the Authentication Policy Administrator role

---

> **Context**: Module (6/6): Allow users to reset their password with Microsoft Entra self-service password reset

### Unit (2/6): What is self-service password reset in Microsoft Entra ID?

[Read in English](#)

# What is self-service password reset in Microsoft Entra ID?

You've been asked to assess ways to reduce help-desk costs in your retail organization. You've noticed that the support staff spends a lot of their time resetting passwords for users. Users often complain about delays with this process, and these delays impact their productivity. You want to understand how you can configure Azure to allow users to manage their own passwords.

In this unit, you'll learn how self-service password reset (SSPR) works in Microsoft Entra ID.

## Why use SSPR?

In Microsoft Entra ID, any user can change their password if they're already signed in. But if they're not signed in, forgot their password, or it's expired, they'll need to reset their password. With SSPR, users can reset their passwords in a web browser or from a Windows sign-in screen to regain access to Azure, Microsoft 365, and any other application that uses Microsoft Entra ID for authentication.

SSPR reduces the load on administrators because users can fix password problems themselves without having to call the help desk. Also, it minimizes the productivity impact of a forgotten or expired password. Users don't have to wait until an administrator is available to reset their password.

## How SSPR works

The user initiates a password reset either by going directly to the password-reset portal, or by selecting the **Can't access your account** link on a sign-in page. The reset portal takes these steps:

1. **Localization**: The portal checks the browser's locale setting and renders the SSPR page in the appropriate language.
2. **Verification**: The user enters their username and passes a CAPTCHA to ensure that it's a user and not a bot.
3. **Authentication**: The user enters the required data to authenticate their identity. They might enter a code or answer security questions.
4. **Password reset**: If the user passes the authentication tests, they can enter a new password and confirm it.
5. **Notification**: A message is sent to the user to confirm the reset.

There are several ways you can customize the SSPR user experience. For example, you can add your company logo to the sign-in page so users know they're in the right place to reset their password.

## Authenticate a password reset

It's critical to verify a user's identity before you allow a password reset. Malicious users might exploit any weakness in the system to impersonate that user. Azure supports six different ways to authenticate reset requests.

As an administrator, you can choose the methods to use when you configure SSPR. Enable two or more of these methods so that users can choose the ones they can easily use. The methods are:

| Authentication method | How to register | How to authenticate for a password reset |
| --- | --- | --- |
| Mobile app notification | Install the Microsoft Authenticator app on your mobile device, then register it on the multifactor authentication setup page. | Azure sends a notification to the app, which you can either verify or deny. |
| Mobile app code | This method also uses the Authenticator app, and you install and register it in the same way. | Enter the code from the app. |
| Email | Provide an email address that's external to Azure and Microsoft 365. | Azure sends a code to the address, which you enter in the reset wizard. |
| Mobile phone | Provide a mobile phone number. | Azure sends a code to the phone in an SMS message, which you enter in the reset wizard. You can also choose to get an automated call. |
| Office phone | Provide a nonmobile phone number. | You receive an automated call to this number and press #. |
| Security questions | Select questions such as "In what city was your mother born?" and save their responses. | Answer the questions. |

In trial Microsoft Entra organizations, phone call options aren't supported.

### Require the minimum number of authentication methods

You can specify the minimum number of methods that the user must set up, either one or two. For example, you might enable the mobile app code, email, office phone, and security questions methods and specify a minimum of two methods. Users can then choose the two methods they prefer, like mobile app code and email.

For the security-question method, you can specify a minimum number of questions the user must set up to register for this method. You also can specify a minimum number of questions they must answer correctly to reset their password.

After your users register the required information for the minimum number of methods you've specified, they're considered registered for SSPR.

### Recommendations

* Enable two or more of the authentication reset request methods.
* Use the mobile app notification or code as the primary method. But also enable the email or office phone methods to support users without mobile devices.
* The mobile phone method isn't a recommended method, because it's possible to send fraudulent SMS messages.
* The security-question option is the least recommended method, because the answers to the security questions might be known to other people. Only use the security-question method in combination with at least one other method.

### Accounts associated with administrator roles

* A strong, two-method authentication policy is always applied to accounts with an administrator role, regardless of your configuration for other users.
* The security-question method isn't available to accounts associated with an administrator role.

## Configure notifications

Administrators can choose how users are notified of password changes. There are two options you can enable:

* **Notify users on password resets**: The user who resets their own password is notified to their primary and secondary email addresses. If the reset was done by a malicious user, this notification alerts the user, who can take mitigation steps.
* **Notify all admins when other admins reset their password**: All administrators are notified when another administrator resets their password.

## License requirements

There are two editions of Microsoft Entra ID, Premium P1 and Premium P2. The password-reset functionality you can use depends on your edition.

Any user who is signed in can change their password, regardless of the edition of Microsoft Entra ID.

What if you're not signed in, and you've forgotten your password or your password has expired? In this case, you can use SSPR in Microsoft Entra ID P1 or P2. It's also available with Microsoft 365 Apps for business or Microsoft 365.

In a hybrid situation, where you have Active Directory on-premises and Microsoft Entra ID in the cloud, any password change in the cloud must be written back to the on-premises directory. This writeback support is available in Microsoft Entra ID P1 or P2. It's also available with Microsoft 365 Apps for business.

## SSPR deployment options

You can deploy SSPR with password writeback by using [Microsoft Entra Connect](/en-us/entra/identity/authentication/tutorial-enable-sspr-writeback/) or [cloud sync](/en-us/entra/identity/authentication/tutorial-enable-cloud-sync-sspr-writeback/), depending on user needs. You can deploy each option side-by-side in different domains to target different sets of users. This helps existing users on-premises to write back password changes, while adding an option for users in disconnected domains because of a company merger or split. Users from an existing on-premises domain can use Microsoft Entra Connect, while new users from a merger can use cloud sync in another domain.

Cloud sync can also provide higher availability, because it doesn't rely on a single instance of Microsoft Entra Connect. For a feature comparison between the two deployment options, see [Comparison between Microsoft Entra Connect and cloud sync](/en-us/entra/identity/hybrid/cloud-sync/what-is-cloud-sync#how-is-azure-ad-connect-cloud-sync-different-from-azure-ad-connect-sync/).

## Check your knowledge

1.

When is a user considered registered for SSPR?

They registered at least one of the permitted authentication methods.

They registered at least the number of methods that you've required to reset a password.

They set up the minimum number of security questions.

2.

When you enable SSPR for your Microsoft Entra organization...

Users can only change their password when they're signed in.

Admins can reset their password by using one authentication method.

Users can reset their passwords when they can't sign in.

You must answer all questions before checking your work.




You must answer all questions before checking your work.

---

> **Context**: Module (6/6): Allow users to reset their password with Microsoft Entra self-service password reset

### Unit (3/6): Implement Microsoft Entra self-service password reset

[Read in English](#)

# Implement Microsoft Entra self-service password reset

You've decided to implement self-service password reset (SSPR) in Microsoft Entra ID for your organization. You want to start using SSPR for a group of 20 users in the marketing department as a trial deployment. If everything works well, you'll enable SSPR for your whole organization.

In this unit, you'll learn how to enable SSPR in Microsoft Entra ID.

## Prerequisites

Before you start to configure SSPR, you need a:

* **Microsoft Entra organization**: This organization must have at least a P1 or P2 trial license enabled.
* **Microsoft Entra account with Authentication Policy Administrator role**: You'll use this account to set up SSPR.
* **Non-administrative user account**: You'll use this account to test SSPR. It's important that this account isn't an administrator, because Microsoft Entra imposes extra requirements on administrative accounts for SSPR. This user, and all user accounts, must have a valid license to use SSPR.
* **Security group with which to test the configuration**: The non-administrative user account must be a member of this group. You'll use this security group to limit who you roll SSPR out to.

## Scope of SSPR rollout

There are three settings for the **Self-service password reset enabled** property:

* **None**: No users in the Microsoft Entra organization can use SSPR. This value is the default.
* **Selected**: Only the members of the specified security group can use SSPR. You can use this option to enable SSPR for a targeted group of users who can test it and verify that it works as expected. When you're ready to roll it out broadly, set the property to **Enabled** so that all users have access to SSPR.
* **All**: All users in the Microsoft Entra organization can use SSPR.

## Configure SSPR

Here are the high-level steps to configure SSPR:

1. Go to the [Azure portal](https://portal.azure.com?azure-portal=true), then to **Microsoft Entra ID** > **Manage** > **Password reset**.
2. **Properties**:

   * Enable SSPR.
   * You can enable it for all users in the Microsoft Entra organization or for selected users.
   * To enable for selected users, you must specify the security group. Members of this group can use SSPR.

   ![Screenshot of the Password Reset configuration panel. Properties option is selected allowing user to enable self service password resets.](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/media/3-enable-sspr.png)
3. **Authentication methods**:

   * Choose whether to require one or two authentication methods.
   * Choose the authentication methods that the users can use.

   ![Screenshot of the Password Reset panel's Authentication methods option selected displaying panel with authentication options.](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/media/3-auth-methods.png)
4. **Registration**:

   * Specify whether users are required to register for SSPR when they next sign in.
   * Specify how often users are asked to reconfirm their authentication information.

   ![Screenshot of the Password Reset panel's Registration option selected displaying panel with registration options.](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/media/3-registration-options.png)
5. **Notifications**: Choose whether to notify users and administrators of password resets.

   ![Screenshot of the Password Reset panel's Notification option selected displaying panel with notification options.](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/media/3-notification-settings.png)
6. **Customization**: Provide an email address or web page URL where your users can get help.

   ![Screenshot of the Password Reset panel's Customization option selected displaying panel with helpdesk options.](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/media/3-customization-settings.png)

---

> **Context**: Module (6/6): Allow users to reset their password with Microsoft Entra self-service password reset

### Unit (4/6): Exercise - Set up self-service password reset

[Read in English](#)

# Exercise - Set up self-service password reset

In this unit, you'll configure and test self-service password reset (SSPR) by using your email. You'll need to use your email to complete the password-reset process in this exercise.

## Create a group

You want to roll out SSPR to a limited set of users first to make sure your SSPR configuration works as expected. Let's begin by creating a security group for the limited rollout.

1. In the Microsoft Entra organization you created, under **Manage**, select **Groups**.
2. Select **New Group**.
3. Enter the following values:

   | Setting | Value |
   | --- | --- |
   | Group type | Security |
   | Group name | SSPRTesters |
   | Group description | Members are testing the rollout of SSPR |
   | Membership type | Assigned |
   |  |  |
4. Select **Create**.

   ![Screenshot that shows new group form filled out and the create button highlighted.](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/media/4-create-group.png)

## Create a user account

To test your configuration, create an account that's not associated with an administrator role. You'll also assign the account to the group you created.

1. In your Microsoft Entra organization, under **Manage**, select **Users**.
2. Select **+ New user**, select **Create new user** in the drop-down, and use the following values:

   | Setting | Value |
   | --- | --- |
   | User principal name | balas |
   | Display name | Bala Sandhu |
   | Password | Select the **Copy** icon next to the autogenerated password, then paste the password to a text editor like Notepad. |
3. Select the **Assignments** tab.
4. Select **Add group**, check the box for the **SSPRTesters** group, and then the **Select** button.
5. Select **Review + create** and then select **Create**.

## Enable SSPR

Now, you're ready to enable SSPR for the group.

1. In your Microsoft Entra organization, under **Manage**, select **Password reset**.
2. On the **Properties** page, select **Selected**. Select the link under **Select Group**, select the box next to the **SSPRTesters** group, and then the **Select** button.
3. Select **Save**.

   ![Screenshot of the Password Reset properties panel wwith SSPR enabled and selected group set to SSPRTesters.](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/media/4-choose-sspr-group.png)
4. Under **Manage**, select the **Authentication methods**, **Registration**, and **Notifications** pages to review the default values. Ensure **Authentication methods** has **Email** selected.
5. Select **Customization**.
6. Select **Yes**, and then in the **Custom helpdesk email or URL** text box, enter **admin@organization-domain-name.onmicrosoft.com**. Replace "organization-domain-name" with the domain name of the Microsoft Entra organization you created. If you've forgotten the domain name, hover over your profile in the Azure portal.
7. Select **Save**.

## Register for SSPR

Now that the SSPR configuration is complete, register an email for the user you created.

Note

If you get a message that says "The administrator has not enabled this feature," use private/incognito mode in your web browser.

1. In a new browser window, go to <https://aka.ms/ssprsetup>.
2. Sign in with the user name **balas@organization-domain-name.onmicrosoft.com** and the password that you noted earlier. Remember to replace "organization-domain-name" with the domain name of the Microsoft Entra organization you created.
3. If you're asked to update your password, enter a new password of your choice. Make sure you note the new password.
4. Select the **Security info** tab, and then select **+ Add sign-in method**.
5. In the **Add a method** box, select **Email**.
6. Enter your email details.

   ![Screenshot that shows mobile phone registration form for SSPR.](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/media/4-register-email.png)
7. When you receive the code in your email, enter the code in the text box and select **Next**.

## Test SSPR

Now, let's test whether the user can reset their password.

1. In a new browser window, go to <https://aka.ms/sspr>.
2. For **User ID**, type **balas@organization-domain-name.onmicrosoft.com**. Replace "organization-domain-name" with the domain you used for your Microsoft Entra organization.

   ![Screenshot that shows the password reset dialog.](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/media/4-start-password-reset.png)
3. Complete the CAPTCHA and select **Next**.
4. The **Email my alternate email** radio button is selected. Select **Email**.
5. When the email arrives, in the **Enter your verification code** text box, enter the code you were sent. Select **Next**.
6. Enter a new password, and then select **Finish**. Make sure you note the new password.
7. Close the browser window.

---

> **Context**: Module (6/6): Allow users to reset their password with Microsoft Entra self-service password reset

### Unit (5/6): Exercise - Customize directory branding

[Read in English](#)

# Exercise - Customize directory branding

Suppose you've been asked to display your retail organization's branding on the Azure sign-in page to reassure users that they're passing credentials to a legitimate system. Here, you'll learn how to configure this custom branding.

To complete this exercise, you must have two image files:

* A page background image. This must be a PNG or JPG file, 1920 x 1080 pixels, and smaller than 300 KB.
* A company logo image. This must be a PNG or JPG file, 32 x 32 pixels, and smaller than 5 KB.

## Customize Microsoft Entra organization branding

Let's use Microsoft Entra ID to set up the custom branding.

1. Sign in to the [Azure portal](https://portal.azure.com/).
2. Go to your Microsoft Entra organization by selecting **Microsoft Entra ID**. If you're not in the right Microsoft Entra organization, go to your Azure profile, and select **Switch directory** to find your organization.
3. Under **Manage**, select **Company branding**. Then select the **Customize** button in the center of the screen.
4. Next to **Favicon**, select **Browse**. Select your logo image.
5. Next to **Background image**, select **Browse**. Select your page background image.
6. Select a **Page background color** or accept the default.

   ![Screenshot that shows the configure company branding form.](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/media/5-customize-ui.png)
7. Select **Review + Create**, and then select **Create**.

## Test the organization's branding

Now, let's use the account that we created in the last exercise to test the branding.

1. In a new browser window, go to <https://login.microsoft.com>.
2. Select the account for **Bala Sandhu**. Your custom branding is displayed.

   ![Screenshot that shows the customized sign-in page.](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/media/5-custom-login-page.png)
3. Select **Forgot my password**.

   ![Screenshot that shows organization logo on password reset page.](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/media/5-forgot-password-branding.png)

---

> **Context**: Module (6/6): Allow users to reset their password with Microsoft Entra self-service password reset

### Unit (6/6): Summary

[Read in English](#)

# Summary

In this module, you've learned how you can use SSPR in Microsoft Entra ID to allow users to reset their forgotten or expired passwords. An administrator doesn't have to do the password reset. SSPR is secured by authentication methods of your choice. These methods can include a mobile authentication app, a code sent to you by an SMS text message, or security questions.

SSPR helps reduce the amount of work required from administrators. It also minimizes the productivity impact for users when they forget their password.

## Clean up

Remember to clean up after you've finished.

* **Delete the user you created in Microsoft Entra ID**: Go to **Microsoft Entra ID** > **Manage** > **Users**. Check the box next to the user and select **Delete**. Select **OK**.
* **Delete the group you created in Microsoft Entra ID**: Go to **Microsoft Entra ID** > **Manage** > **Groups**. Check the box next to the group and select **Delete**. Select **OK**.
* **Turn off self-service password reset**: Go to **Microsoft Entra ID** > **Manage** > **Password reset**. Under **Self service password reset enabled**, select **None**. Select **Save**.

If you created a Premium trial Microsoft Entra tenant for this module, you can delete the tenant 30 days after the trial has expired.

## Learn more

* [Tutorial: Enable users to unlock their account or reset passwords using Microsoft Entra self-service password reset](/en-us/entra/identity/authentication/tutorial-enable-sspr)
* [How it works: Microsoft Entra self-service password reset](/en-us/entra/identity/authentication/concept-sspr-howitworks)
* [Enable self-service password reset](/en-us/entra/external-id/customers/how-to-enable-password-reset-customers)

---

